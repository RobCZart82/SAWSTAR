# SPDX-License-Identifier: MIT
"""Offline REAPER evidence tools. No host control or automatic acceptance."""
import argparse
import hashlib
import json
import math
import struct
from pathlib import Path

COLUMNS = ["elapsed_s", "cpu_pct", "rt_cpu_pct", "held_rt_ms",
           "rt_xruns", "media_xruns", "total_fx_pct"]


def load(path):
    def invalid(value):
        raise ValueError(value)
    return json.loads(path.read_text(encoding="utf-8-sig"), parse_constant=invalid)


def validate(values):
    if any(type(x) not in (int, float) or not math.isfinite(x) or x < 0 for x in values):
        raise ValueError("Expected finite non-negative measurements")


def report(data):
    windows = []
    seen = set()
    for row in data.get("raw_windows", []):
        key = row["id"]
        if not isinstance(key, str) or not key.strip() or key in seen:
            raise ValueError("Missing or repeated window ID")
        seen.add(key)
        samples = row["readings"]
        if row.get("columns", COLUMNS) != COLUMNS or not samples:
            raise ValueError("Unexpected columns or empty window")
        previous = -1
        for sample in samples:
            if len(sample) != len(COLUMNS) or sample[0] <= previous:
                raise ValueError("Expected seven fields in increasing time order")
            validate(sample)
            previous = sample[0]
        windows.append(dict(id=key, role=row["role"], observations=len(samples),
                            observed_ranges={k: [min(v), max(v)]
                                             for k, v in zip(COLUMNS, zip(*samples))}))
    observations = []
    for row in data.get("measurements", []):
        keys = ("host_cpu_percent", "host_rt_cpu_percent", "displayed_rt_longest_block_ms",
                "block_budget_ms", "active_track_fx_cpu_percent", "rt_xruns", "media_xruns")
        validate([row[k] for k in keys])
        observations.append({k: row[k] for k in ("role", "observed_at_utc", *keys)})
    if not windows and not observations:
        raise ValueError("No observations")
    return dict(windows=windows, observations=observations, native_host_acceptance=False)


def pcm(path):
    data = path.read_bytes()
    if data[:4] != b"RIFF" or data[8:12] != b"WAVE" or len(data) != 8 + int.from_bytes(data[4:8], "little"):
        raise ValueError("Expected complete RIFF/WAVE")
    pos = 12
    chunks = {}
    while pos < len(data):
        tag, size = struct.unpack_from("<4sI", data, pos)
        pos += 8
        if pos + size > len(data) or (tag in chunks and tag in (b"fmt ", b"data")):
            raise ValueError("Truncated or duplicate WAV chunk")
        chunks[tag] = data[pos:pos + size]
        pos += size + size % 2
    fmt, raw = chunks[b"fmt "], chunks[b"data"]
    code, channels, rate, _, align, bits = struct.unpack_from("<HHIIHH", fmt)
    if code == 65534 and fmt[24:40] == bytes.fromhex("0100000000001000800000aa00389b71"):
        if int.from_bytes(fmt[18:20], "little") == 24:
            code = 1
    if (code != 1 or bits != 24 or not channels or not rate or align != channels * 3
            or not raw or len(raw) % align):
        raise ValueError("Expected non-empty packed 24-bit PCM")
    return (channels, rate, len(raw) // align), raw


def samples(raw):
    for i in range(0, len(raw), 3):
        yield int.from_bytes(raw[i:i + 3], "little", signed=True)


def db(amplitude):
    return 20 * math.log10(amplitude / 8388608) if amplitude else None


def analyze(paths):
    result = []
    reference = None
    for path in paths:
        shape, raw = pcm(path)
        peak = energy = full = 0
        for x in samples(raw):
            peak = max(peak, abs(x))
            energy += x * x
            full += x in (-8388608, 8388607)
        count = len(raw) // 3
        row = dict(channels=shape[0], sample_rate=shape[1], frames=shape[2],
                   pcm_sha256=hashlib.sha256(raw).hexdigest(), sample_peak_dbfs=db(peak),
                   rms_dbfs=db(math.sqrt(energy / count)), fullscale_samples=full)
        if reference is None:
            reference = shape, raw
        else:
            if shape != reference[0]:
                raise ValueError("Channel count, sample rate or frame count differs")
            delta = sum((x-y)**2 for x, y in zip(samples(reference[1]), samples(raw)))
            row.update(identical_pcm=raw == reference[1], delta_rms_dbfs=db(math.sqrt(delta/count)))
        result.append(row)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("audio").add_argument("files", nargs="+", type=Path)
    commands.add_parser("report").add_argument("log", type=Path)
    append = commands.add_parser("append")
    for arg in ("log", "window", "destination"):
        append.add_argument(arg, type=Path)
    args = parser.parse_args()
    if args.command == "audio":
        result = analyze(args.files)
    elif args.command == "report":
        result = report(load(args.log))
    else:
        data, window = load(args.log), load(args.window)
        window.setdefault("columns", COLUMNS)
        window["acceptance"] = "open"
        data.setdefault("raw_windows", []).append(window)
        data["native_host_acceptance"] = False
        report(data)
        encoded = json.dumps(data, indent=2, allow_nan=False)
        with args.destination.open("x", encoding="utf-8") as file:
            file.write(encoded + "\n")
        return
    print(json.dumps(result, indent=2, allow_nan=False))


if __name__ == "__main__":
    try:
        main()
    except (ValueError, KeyError, TypeError, OSError, struct.error) as error:
        raise SystemExit(str(error))
