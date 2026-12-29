# SPDX-License-Identifier: MIT
"""Generate the paired SAWSTAR Preview/Candidate fixtures from a local RPP."""
import argparse
import base64
import hashlib
import json
import re
import struct
from pathlib import Path

MODES = ("LP12", "LP24", "HP12", "BP12")


def cases():
    for buffer, voices, cutoff in [(128, 16, "STATIC"), (64, 16, "STATIC"),
                                   (64, 16, "AUTO"), (128, 1, "AUTO"), (128, 8, "AUTO")]:
        for mode, name in enumerate(MODES):
            case = f"C-{buffer}-{name}-{cutoff}" if voices == 16 else f"V-{buffer}-{voices}-{name}"
            yield case, buffer, voices, mode, cutoff


def patch(match, mode, auto):
    blob = bytearray(b"".join(base64.b64decode(line.strip(), validate=True)
                              for line in match[2].splitlines()))
    start = blob.index(b"SAWSTAR\0")
    version, size = struct.unpack_from("<II", blob, start + 8)
    start += 16
    if version != 1 or size % 12 or start + size > len(blob):
        raise ValueError("Unsupported or truncated SAWSTAR state")
    fields = {32: mode, 8: 300 if auto else 1500}
    seen = set()
    for pos in range(start, start + size, 12):
        key, = struct.unpack_from("<I", blob, pos)
        if key in seen:
            raise ValueError("Duplicate parameter")
        seen.add(key)
        if key in fields:
            struct.pack_into("<d", blob, pos + 4, fields[key])
    if not seen.issuperset(fields):
        raise ValueError("Missing filter parameters")
    data = base64.b64encode(blob).decode()
    return match[1] + "\n".join("        " + data[i:i+120]
                                for i in range(0, len(data), 120)) + match[3]


def track(text, index, online, voices, mode, auto):
    label = ("Candidate", "Preview")[index]
    if (text.count("<VST ") != 1 or f'<VST "VST3i: SAWSTAR Premium {label} ' not in text
            or text.count("<PARMENV") != 1 or "<PARMENV 8:8 " not in text
            or text.count("      BYPASS ") != 1):
        raise ValueError("Expected paired Preview template with cutoff envelopes")
    text, patches = re.subn(r"(<VST [^\n]+\n)(.*?)(\n\s*>)", lambda m: patch(m, mode, auto),
                  text, flags=re.S)
    if patches != 1:
        raise ValueError("Invalid VST block")
    text = re.sub(r"      BYPASS \d+ \d+ \d+", f"      BYPASS 0 {int(index != online)} 0", text)
    text = re.sub(r"      SHOW [-\d]+", "      SHOW -1", text)
    text = re.sub(r"      FLOATPOS [^\n]+", "      FLOATPOS 0 0 0 0", text)
    text = text.replace("      LOOP 1", "      LOOP 0")
    text = text.replace("P0-held-16-notes.mid", f"P0-held-{voices:02d}-notes.mid")
    # Keep timing markers and drop only zero-delta note pairs.
    pattern = r"^[ \t]*E 0 (90|80) ([0-9a-f]{2}) (50|00)\n"
    expected = [(status, f"{note:02x}", velocity)
                for status, velocity in (("90", "50"), ("80", "00"))
                for note in range(48, 64)]
    if re.findall(pattern, text, re.M) != expected:
        raise ValueError("Expected the 16-note MIDI control")
    text = re.sub(pattern, lambda m: m[0] if int(m[2], 16) < 48 + voices else "",
                  text, flags=re.M)
    points = ("        PT 0 0.39203 0\n        PT 69 0.899657 0\n        PT 70 0.39203 0\n"
              if auto else "        PT 0 0.62502044 0\n")

    def envelope(m):
        block = re.sub(r"        PT [^\n]+\n", "", m[0])
        if "        ACT 1 -1" not in block:
            raise ValueError("Expected active cutoff envelope")
        block = block.replace("        ACT 1 -1", f"        ACT {int(auto)} -1")
        return block.replace("        ARM 1", "        ARM 0")[:-7] + points + "      >"

    text, count = re.subn(r"      <PARMENV[^\n]+\n.*?      >", envelope, text, flags=re.S)
    if count != 1 or f"      BYPASS 0 {int(index != online)} 0" not in text:
        raise ValueError("Unexpected track format")
    return text


def generate(template, destination):
    header, candidate, preview = template.read_text(encoding="utf-8").split("  <TRACK ")
    projects = {}
    manifest = []
    for case, buffer, voices, mode, cutoff in cases():
        for role, online in (("reference", 1), ("candidate", 0)):
            content = header + "".join(track("  <TRACK " + t, i, online, voices, mode,
                                             cutoff == "AUTO")
                                       for i, t in enumerate((candidate, preview)))
            name = f"{case}-{role}.RPP"
            projects[name] = content.encode()
            manifest.append(dict(case=case, role=role, buffer_required=buffer,
                                 voices_input=voices, mode=mode, cutoff=cutoff, file=name,
                                 sha256=hashlib.sha256(projects[name]).hexdigest(),
                                 status="prepared_not_run", native_acceptance=False))
    destination.mkdir()
    for name, data in projects.items():
        (destination / name).write_bytes(data)
    (destination / "FIXTURES.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("template", type=Path)
    parser.add_argument("destination", type=Path)
    args = parser.parse_args()
    generate(args.template, args.destination)
