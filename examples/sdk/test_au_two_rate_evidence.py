# SPDX-License-Identifier: MIT
"""Exercise strict AU evidence replay with synthetic receipts and PCM."""

from importlib import import_module
import json
from pathlib import Path
import plistlib
from shutil import copytree
import struct
from tempfile import TemporaryDirectory
from unittest import TestCase

replay = import_module("replay-direct-sidechain-auditions")
authoring = import_module("check_au_archive_receiver")
capture = import_module("check_au_sidechain_evidence")
states = import_module("native_plugin_state_package")
COMMIT = "a" * 40


def write_json(path, value):
    path.write_text(json.dumps(value), encoding="utf-8")


def setup_suite(root):
    component = {"type": 1635083896, "subtype": 1869837156, "manufacturer": 1330861126}
    values = {**component, "data": b"synthetic test state"}
    saved = plistlib.dumps(values, fmt=plistlib.FMT_BINARY, sort_keys=False)
    readback = plistlib.dumps(values, fmt=plistlib.FMT_BINARY)
    state = states.NativeState("au", "aufx/ossd/OSTF", saved)
    prior = root / "prior"
    prior.mkdir()
    archive = authoring.author(state, (0.5,) * 4, (0.25,) * 4)
    pcm = struct.pack("<4f", *([0.1875] * 4))
    port = replay.OstfpNativeSidechainPort("au-effect", "au", state.plugin_id, "au-input.1", 1)
    observation = capture.describe_capture(archive, pcm, "au-key", "vocal", port)
    (prior / "project.ostfp").write_bytes(archive)
    (prior / "capture.f32le").write_bytes(pcm)
    write_json(prior / "observation.json", observation)

    suite = root / "synthetic"
    authoring.check(prior, suite, source_commit=COMMIT)
    inventory = json.loads((suite / "cases.json").read_bytes())
    original_cases = inventory["cases"].copy()
    for name in original_cases:
        if name != "prior-crop":
            copytree(suite / name, suite / f"{name}-257")
            inventory["cases"].append(f"{name}-257")
    write_json(suite / "cases.json", inventory)
    for name in inventory["cases"]:
        case = suite / name
        receipt = json.loads((case / "receipt.json").read_bytes())
        rate, frames = (receipt["clock"][field] for field in ("sampleRateHz", "frames"))
        block = 257 if name.endswith("-257") else 512
        pcm = (case / "reference.f32le").read_bytes()
        (case / "reference.f32le").rename(case / "output.f32le")
        (case / "restored-state.plist").write_bytes(readback)
        receipt.update(status="auditioned", output=replay.identity(pcm),
                       blockFrames=[min(block, frames - start) for start in range(0, frames, block)],
                       environment={"os": "Darwin", "release": "synthetic-test", "architecture": "arm64"},
                       binaries={"host": replay.identity(b"synthetic test fixture")},
                       live={"stateRestoredSemantically": True, "stateRestoredExactly": False,
                             "restoredState": replay.identity(readback), "detectorPort": receipt["port"],
                             "programChannels": 1, "sampleRateHz": rate, "leadGainPercent": 50,
                             "requestedBlockFrames": block,
                             "busLayout": {**component, "status": "input-buses", "buses": [{"index": 0, "channels": 1},
                                                                   {"index": 1, "channels": 1}],
                                           "inputSampleRatesHz": [rate, rate],
                                           "outputs": [{"channels": 1, "sampleRateHz": rate}]}})
        write_json(case / "receipt.json", receipt)
    return suite


class AuTwoRateEvidenceTest(TestCase):
    def test_native_mode_rejects_missing_and_modified_evidence(self):
        with TemporaryDirectory() as directory:
            bundle = setup_suite(Path(directory))
            kwargs = {"require_au_two_rate_native": True, "source_commit": COMMIT}
            report, _ = replay.replay(bundle, **kwargs)
            rows = report["nativeAuTwoRate"]["partitions"]
            self.assertEqual(rows["edited-44100"]["blockPartitions"], [[512, 208], [257, 257, 206]])
            self.assertEqual(rows["original-48000"]["projectStartFrameExact"], "2625/16")
            with self.assertRaisesRegex(ValueError, "source commit"):
                replay.replay(bundle, require_au_two_rate_native=True, source_commit="b" * 40)
            case = bundle / "original-44100-257"
            path = case / "receipt.json"
            original = path.read_bytes()
            receipt = json.loads(original)
            receipt["live"]["requestedBlockFrames"] = 256
            receipt["blockFrames"] = [256, 256, 208]
            write_json(path, receipt)
            with self.assertRaisesRegex(ValueError, "two AU block partitions"):
                replay.replay(bundle, **kwargs)
            receipt = json.loads(original)
            receipt["live"]["busLayout"]["inputSampleRatesHz"][1] = 48000
            write_json(path, receipt)
            with self.assertRaisesRegex(ValueError, "retained AU bus layout"):
                replay.replay(bundle, **kwargs)
            receipt = json.loads(original)
            state_path = case / "restored-state.plist"
            readback = plistlib.loads(state_path.read_bytes()) | {"data": b"changed"}
            altered = plistlib.dumps(readback, fmt=plistlib.FMT_BINARY)
            state_path.write_bytes(altered)
            receipt["live"]["restoredState"] = replay.identity(altered)
            write_json(path, receipt)
            with self.assertRaisesRegex(ValueError, "state readback differs"):
                replay.replay(bundle, **kwargs)
            path.write_bytes(original)
            state_path.unlink()
            with self.assertRaisesRegex(ValueError, "nine native AU auditions"):
                replay.replay(bundle, **kwargs)
