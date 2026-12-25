from fractions import Fraction
from io import BytesIO
import json
import struct
import unittest
from unittest.mock import patch
import wave
from zipfile import ZipFile

import check_route_selective as check
from check_route_selective import deps


def project(index):
    path, edition, _ = deps.CASES[index]
    return (deps.cr.ROOT / path).read_bytes(), edition


class Selective(unittest.TestCase):
    def test_matrix(self):
        report = check.audit()
        self.assertTrue(report["passed"])
        self.assertEqual((len(report["results"]), report["reused"], report["measured"]), (9, 24, 14))

    def test_gain_energy_against_sample_by_sample_calculation(self):
        for index in (1, 2):
            source, edition = project(index)
            baseline, _ = check.analyze(source, edition)
            for change in ("gain", "audio"):
                trial = deps.variant(source, change)
                result, _ = check.analyze(trial, edition, baseline)
                with ZipFile(BytesIO(trial)) as archive:
                    path, = [p for p in archive.namelist() if p.endswith(".wav")]
                    gain = json.loads(archive.read("dsp.json"))["graphs"][0]["nodes"][0]["gain"]
                    with wave.open(BytesIO(archive.read(path))) as stream:
                        pcm = stream.readframes(stream.getnframes())
                # All fixture gains are exact binary fractions with denominator <= 8.
                scaled = [sample * gain for sample, in struct.iter_unpack("<h", pcm)]
                self.assertEqual(Fraction(*result[check.GAIN].value), sum(x*x for x in scaled))

    def test_gain_then_coefficients_do_not_decode_audio(self):
        source, edition = project(1)
        first, _ = check.analyze(source, edition)
        gain = deps.variant(source, "gain")
        changed = deps.variant(gain, "coefficients")
        with patch.object(deps, "pcm_stats", side_effect=AssertionError):
            second, _ = check.analyze(gain, edition, first)
            third, _ = check.analyze(changed, edition, second)
        self.assertIs(first[check.PCM], third[check.PCM])
        self.assertIs(second[check.GAIN], third[check.GAIN])
        self.assertNotEqual(first[check.FIR].value, third[check.FIR].value)
        self.assertEqual(third, check.analyze(changed, edition)[0])

    def test_project_change_blocks_reuse_even_with_same_audio(self):
        source, edition = project(2)
        first, _ = check.analyze(source, edition)
        with ZipFile(BytesIO(source)) as archive:
            members = {p: archive.read(p) for p in archive.namelist()}
        manifest = json.loads(members["manifest.json"])
        manifest["projectId"] = "another-project"
        members["manifest.json"] = check.encode(manifest)
        second, decisions = check.analyze(deps.pack(members), edition, first)
        self.assertEqual(first[check.PCM].value, second[check.PCM].value)
        self.assertEqual(set(decisions.values()), {"measure"})

    def test_invalid_dependency_rejected_before_reuse(self):
        source, edition = project(1)
        first, _ = check.analyze(source, edition)
        with ZipFile(BytesIO(source)) as archive:
            members = {p: archive.read(p) for p in archive.namelist()}
        members["resources/two-tap.f64le"] = bytes(16)
        with self.assertRaises(deps.cr.sdk.SdkError):
            check.analyze(deps.pack(members), edition, first)

    def test_same_range_after_point_change_still_remeasured(self):
        source, edition = project(0)
        first, _ = check.analyze(source, edition)
        with ZipFile(BytesIO(source)) as archive:
            members = {p: archive.read(p) for p in archive.namelist()}
        doc = json.loads(members["expression.json"])
        doc["lanes"][0]["points"][1]["value"] = 0.625
        members["expression.json"] = check.encode(doc)
        manifest = json.loads(members["manifest.json"])
        manifest["documents"][0]["sha256"] = deps.cr.digest(members["expression.json"])
        members["manifest.json"] = check.encode(manifest)
        second, actions = check.analyze(deps.pack(members), edition, first)
        self.assertEqual(first[check.EXPRESSION].value, second[check.EXPRESSION].value)
        self.assertEqual(actions[check.EXPRESSION], "measure")
        self.assertEqual(actions[check.TEMPO], "reuse")
