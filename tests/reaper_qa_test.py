# SPDX-License-Identifier: MIT
import base64
import hashlib
import json
import struct
import subprocess
import sys
import tempfile
import unittest
import wave
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parents[1] / "scripts"
sys.path.insert(0, str(SCRIPTS))
import reaper_qa as qa
import reaper_fixtures as fixtures


def template():
    block = struct.pack("<8sIII", b"SAWSTAR", 1, 24, 8)
    state = base64.b64encode(block + struct.pack("<dId", 300., 32, 1.)).decode()
    events = "".join(f"        E 0 {status} {n:02x} {velocity}\n"
                     for status, velocity in (("90", "50"), ("80", "00"))
                     for n in range(48, 64))
    return "<REAPER_PROJECT\n" + "".join(
        f'  <TRACK {role}\n      BYPASS 0 0 0\n      <VST "VST3i: SAWSTAR Premium {role} (test)"\n'
        f'        {state}\n      >\n      <PARMENV 8:8 0 1\n        ACT 1 -1\n'
        f'        ARM 1\n        PT 0 0 0\n      >\n{events}  >\n'
        for role in ("Candidate", "Preview")) + ">\n"


class EvidenceTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.row = dict(id="sample", role="reference", readings=[[1, 2, 3, 4, 0, 0, 5]])

    def test_audio(self):
        files = []
        for i, (value, rate) in enumerate([(0, 48000), (-8388608, 48000), (1, 44100)]):
            path = self.root / f"{i}.wav"
            with wave.open(str(path), "wb") as stream:
                stream.setparams((1, 3, rate, 0, "NONE", ""))
                stream.writeframes(value.to_bytes(3, "little", signed=True))
            files.append(path)
        a, b, c = qa.analyze([files[0], files[1], files[0]])
        self.assertIsNone(a["rms_dbfs"])
        self.assertEqual(b["delta_rms_dbfs"], 0)
        self.assertEqual(b["fullscale_samples"], 1)
        self.assertTrue(c["identical_pcm"])
        with self.assertRaises(ValueError):
            qa.analyze(files)

    def test_append_non_destructive(self):
        log, row, dest = (self.root / name for name in ("log", "row", "new"))
        log.write_text("{}")
        row.write_text(json.dumps(self.row))
        args = [sys.executable, "-B", SCRIPTS / "reaper_qa.py", "append", log, row, dest]
        subprocess.run(args, check=True)
        self.assertEqual(log.read_text(), "{}")
        self.assertFalse(qa.load(dest)["native_host_acceptance"])
        before = dest.read_bytes()
        self.assertNotEqual(subprocess.run(args, capture_output=True).returncode, 0)
        self.assertEqual(dest.read_bytes(), before)

    def test_invalid_windows(self):
        for rows in ([self.row, self.row], [dict(self.row, readings=[])],
                     [dict(self.row, readings=[[float("nan")] * 7])],
                     [dict(self.row, readings=self.row["readings"] * 2)]):
            with self.assertRaises(ValueError):
                qa.report(dict(raw_windows=rows))

    def test_fixture_matrix(self):
        src, dest = self.root / "source.RPP", self.root / "fixtures"
        src.write_text(template())
        fixtures.generate(src, dest)
        manifest = qa.load(dest / "FIXTURES.json")
        self.assertEqual(len(set(r["file"] for r in manifest)), 40)
        for row in manifest:
            path = dest / row["file"]
            self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(), row["sha256"])
            text = path.read_text()
            self.assertEqual(text.count("BYPASS 0 0 0"), 1)
            self.assertEqual(text.count("E 0 90 "), 2 * row["voices_input"])
            self.assertEqual(text.count("E 0 80 "), 2 * row["voices_input"])
            self.assertFalse(row["native_acceptance"])
            first = text.split("  <TRACK ")[1]
            self.assertEqual("BYPASS 0 0 0" in first, row["role"] == "candidate")
            blob = base64.b64decode(first.split("<VST ")[1].splitlines()[1])
            self.assertEqual(struct.unpack_from("<d", blob, 32)[0], row["mode"])
            self.assertEqual(struct.unpack_from("<d", blob, 20)[0],
                             300 if row["cutoff"] == "AUTO" else 1500)
        self.assertEqual(src.read_text(), template())
        with self.assertRaises(FileExistsError):
            fixtures.generate(src, dest)

    def test_reject_wrong_template(self):
        src, dest = self.root / "wrong.RPP", self.root / "fixtures"
        src.write_text(template().replace("PARMENV 8:8", "PARMENV 9:9"))
        with self.assertRaises(ValueError):
            fixtures.generate(src, dest)
        self.assertFalse(dest.exists())


if __name__ == "__main__":
    unittest.main()
