from dataclasses import replace
import json
import os
from pathlib import Path
import sys
import unittest

installed = os.environ.get("OSTF_TEST_INSTALLED_PYTHON")
sys.path.insert(0, str(Path(installed).resolve() if installed else Path(__file__).resolve().parents[1] / "src"))

from ostf_sdk import (ArtifactIdentity, HarmonyGenerationRequest, HarmonyProviderResult, OstfpLimits, SdkError,
                      describe_capabilities, generate_harmony, inspect_implementation_profile,
                      materialize_harmony_candidate, materialize_ostfp_harmony_candidate, open_project, package_score)


ROOT = Path(__file__).resolve().parents[3]
FIXTURE = json.loads((ROOT / "sdk/fixtures/harmony-generation.json").read_bytes())
SOURCE = (ROOT / FIXTURE["score"]).read_bytes()
CAP = 65536


def request_for(config):
    value = config["request"]
    options = {field: value[field] for field in ("ending", "mode") if field in value}
    return HarmonyGenerationRequest(value["id"], value["startTick"], value["key"], **options)


class HarmonyGenerationTests(unittest.TestCase):
    def check_chords(self, chords, config):
        self.assertEqual([chord["id"] for chord in chords],
                         [f"{config['request']['id']}.chord.{i + 1}" for i in range(4)])
        self.assertEqual([chord["label"] for chord in chords], config["labels"])
        self.assertEqual([chord["root"] for chord in chords], config["roots"])
        self.assertEqual([list(chord["intervals"]) for chord in chords], config["intervals"])
        self.assertEqual([chord["start"] for chord in chords], config["starts"])
        self.assertEqual([chord["duration"] for chord in chords], [config["duration"]] * 4)

    def assert_code(self, code, function, *args):
        with self.assertRaises(SdkError) as error:
            function(*args)
        self.assertEqual(error.exception.diagnostic.code, code)

    def test_offline_proposal_materializes_and_reopens(self):
        config = FIXTURE["offline"]
        request = request_for(config)
        candidate = generate_harmony(SOURCE, request, CAP)
        profile = inspect_implementation_profile(describe_capabilities(), CAP)
        claim = next(value for value in profile["claims"] if value["id"] == "offline-harmony")
        self.assertEqual(claim["actions"], ("generate",))
        self.assertEqual(claim["families"], (dict(family="OSTF", versions=("6.0.0",)),))
        chords = [chord.as_dict() for chord in candidate.chords]
        self.check_chords(chords, config)
        applied = materialize_harmony_candidate(SOURCE, request, candidate, CAP)
        expected = SOURCE.replace(b'"chords": []',
                                  b'"chords": ' + json.dumps(chords, separators=(",", ":")).encode())
        self.assertEqual(applied.output.copy_bytes(), expected)
        self.assertEqual(applied.original.copy_bytes(), SOURCE)
        bounds = OstfpLimits(max_archive_bytes=CAP, max_expanded_bytes=CAP, max_members=8)
        project = package_score(expected, bounds, "harmony-review", "Harmony review")
        reopened = open_project(project.original.copy_bytes(), bounds)
        self.assertEqual(reopened.score.original.copy_bytes(), expected)
        self.assert_code("SDK.RESOURCE_LIMIT", materialize_harmony_candidate, SOURCE, request, candidate, len(SOURCE))

    def test_same_verification_for_injected_provider(self):
        config = FIXTURE["external"]
        core = json.loads(SOURCE)
        core["ppq"] = config["ppq"]
        source = bytearray(json.dumps(core).encode())
        snapshot = bytes(source)
        request = request_for(config)
        values = config["provider"]
        provider_result = HarmonyProviderResult(values["engineId"], values["engineVersion"], tuple(values["degrees"]))

        def provider(context):
            self.assertEqual(context.key, request.key)
            self.assertEqual(context.start_tick, request.start_tick)
            self.assertEqual(context.ticks_per_bar, config["duration"])
            source[0] = 0
            return provider_result

        candidate = generate_harmony(source, request, CAP, provider)
        self.assertEqual(candidate.provider, provider_result)
        applied = materialize_harmony_candidate(snapshot, request, candidate, CAP)
        self.check_chords(json.loads(applied.output.copy_bytes())["harmony"]["chords"], config)

    def test_adopt_in_an_existing_project_with_two_pinned_inputs(self):
        project_path = ROOT / FIXTURE["project"]
        review_path = ROOT / FIXTURE["companionReviewProject"]
        source = bytearray(project_path.read_bytes())
        reviewed = bytearray(review_path.read_bytes())
        bounds = OstfpLimits(max_archive_bytes=CAP, max_expanded_bytes=CAP, max_members=8)
        project = open_project(source, bounds)
        review_project = open_project(reviewed, bounds)
        identity = project.original.identify()
        request = request_for(FIXTURE["offline"])
        base_score = project.score.original.copy_bytes()
        candidate = generate_harmony(base_score, request, CAP)
        prepared = materialize_ostfp_harmony_candidate(source, identity, bounds, request, candidate)
        expected = FIXTURE["materializedProject"]
        self.assertEqual(prepared.identify(), ArtifactIdentity(expected["sha256"], expected["byteLength"]))
        reopened = open_project(prepared.copy_bytes(), bounds)
        self.assertEqual(reopened.score.original.copy_bytes(),
                         materialize_harmony_candidate(base_score, request, candidate, CAP).output.copy_bytes())
        self.assertEqual(reopened.member_paths, project.member_paths)
        for path in ("mimetype", "settings.txt"):
            self.assertEqual(reopened.read_member(path).copy_bytes(), project.read_member(path).copy_bytes())

        def read_json(package, path):
            return json.loads(package.read_member(path).copy_bytes())

        score_sha = reopened.score.original.identify().sha256
        mix_path = "production.json"
        expected_mix = read_json(project, mix_path)
        expected_mix["score"]["sha256"] = score_sha
        self.assertEqual(read_json(reopened, mix_path), expected_mix)
        expected_manifest = read_json(project, "manifest.json")
        expected_manifest["score"]["sha256"] = score_sha
        expected_manifest["documents"][0]["sha256"] = reopened.read_member(mix_path).identify().sha256
        self.assertEqual(read_json(reopened, "manifest.json"), expected_manifest)
        self.assert_code("SDK.STALE_ARTIFACT", materialize_ostfp_harmony_candidate, reviewed, identity,
                         bounds, request, candidate)
        stale_candidate = generate_harmony(base_score + b" ", request, CAP)
        self.assert_code("SDK.STALE_ARTIFACT", materialize_ostfp_harmony_candidate, source, identity,
                         bounds, request, stale_candidate)
        self.assert_code("SDK.UNSUPPORTED_FORMAT", materialize_ostfp_harmony_candidate, reviewed,
                         review_project.original.identify(), bounds, request, candidate)
        self.assertEqual(source, project_path.read_bytes())
        self.assertEqual(reviewed, review_path.read_bytes())

    def test_ending_is_checked_for_offline_and_injected_providers(self):
        config = FIXTURE["dominant"]
        request = request_for(config)
        profile = inspect_implementation_profile(describe_capabilities(), CAP)
        claim = next(value for value in profile["claims"] if value["id"] == "offline-harmony-ending")
        self.assertEqual(claim["actions"], ("generate",))
        built_in = generate_harmony(SOURCE, request, CAP)
        self.assertEqual(built_in.provider.degrees, (1, 6, 2, 5))
        self.assertEqual(built_in.context.ending, "dominant")
        self.check_chords([chord.as_dict() for chord in built_in.chords], config)
        output = materialize_harmony_candidate(SOURCE, request, built_in, CAP)
        self.check_chords(json.loads(output.output.copy_bytes())["harmony"]["chords"], config)

        def provider(context):
            self.assertEqual(context.ending, "dominant")
            return HarmonyProviderResult("org.example.harmony", "3", (1, 6, 7, 5))

        accepted = generate_harmony(SOURCE, request, CAP, provider)
        self.assertEqual(accepted.chords[-1].label, "G")
        materialize_harmony_candidate(SOURCE, request, accepted, CAP)
        bad = replace(accepted.provider, degrees=(1, 4, 5, 1))
        self.assert_code("SDK.INVALID_STRUCTURE", generate_harmony, SOURCE, request, CAP, lambda _: bad)
        tonic = replace(request, ending="tonic")
        closed = generate_harmony(SOURCE, tonic, CAP)
        self.assertEqual(closed.provider.degrees, (1, 4, 5, 1))
        self.assert_code("SDK.INVALID_STRUCTURE", materialize_harmony_candidate, SOURCE, tonic, accepted, CAP)
        self.assert_code("SDK.INVALID_STRUCTURE", materialize_harmony_candidate,
                         SOURCE, replace(request, ending=None), closed, CAP)
        self.assert_code("SDK.INVALID_ARGUMENT", generate_harmony, SOURCE, replace(request, ending="subdominant"), CAP)

    def test_natural_minor_follows_the_authored_key_and_scale(self):
        config = FIXTURE["minor"]
        request = request_for(config)
        core = json.loads(SOURCE)
        tonic = {"step": "A", "alter": 0}
        core["song"]["key"] = {"state": "tonal", "tonic": tonic, "mode": "minor"}
        core["harmony"]["scales"].append({"id": "minor-song", "start": 0, "duration": 15360,
                                          "tonic": tonic, "intervals": config["scale"]})
        source = json.dumps(core).encode()
        generated = generate_harmony(source, request, CAP)
        profile = inspect_implementation_profile(describe_capabilities(), CAP)
        claim = next(value for value in profile["claims"] if value["id"] == "offline-harmony-minor")
        self.assertEqual(claim["actions"], ("generate",))
        self.check_chords([chord.as_dict() for chord in generated.chords], config)
        written = json.loads(materialize_harmony_candidate(source, request, generated, CAP).output.copy_bytes())
        self.assertEqual(written["song"]["key"], core["song"]["key"])
        self.assertEqual(written["harmony"]["scales"], core["harmony"]["scales"])
        self.check_chords(written["harmony"]["chords"], config)

        def provider(context):
            self.assertEqual(context.mode, "minor")
            return HarmonyProviderResult("org.example.harmony", "3", (1, 6, 7, 5))

        supplied = generate_harmony(source, request, CAP, provider)
        self.assertEqual([chord.label for chord in supplied.chords], ["Am", "F", "G", "Em"])
        self.assert_code("SDK.UNSUPPORTED_FORMAT", generate_harmony, source, replace(request, mode="major"), CAP)
        invalid = replace(generated, context=replace(generated.context, mode="major"))
        self.assert_code("SDK.INVALID_STRUCTURE", materialize_harmony_candidate, source, request, invalid, CAP)
        core["harmony"]["scales"][0]["intervals"] = [0, 2, 3, 5, 7, 8, 11]
        self.assert_code("SDK.UNSUPPORTED_FORMAT", generate_harmony, json.dumps(core).encode(), request, CAP)

    def test_rejects_stale_conflicting_and_out_of_scope_edits(self):
        request = request_for(FIXTURE["offline"])
        candidate = generate_harmony(SOURCE, request, CAP)
        self.assert_code("SDK.STALE_ARTIFACT", materialize_harmony_candidate, SOURCE + b" ", request, candidate, CAP)
        altered = replace(candidate, chords=(replace(candidate.chords[0], label="X"), *candidate.chords[1:]))
        self.assert_code("SDK.INVALID_STRUCTURE", materialize_harmony_candidate, SOURCE, request, altered, CAP)
        self.assert_code("SDK.INVALID_STRUCTURE", materialize_harmony_candidate, SOURCE,
                         replace(request, start_tick=3840), candidate, CAP)
        self.assert_code("SDK.INVALID_ARGUMENT", generate_harmony, SOURCE, replace(request, start_tick=1), CAP)
        with self.assertRaises(TypeError):
            HarmonyGenerationRequest(request.id, request.start_tick, request.key, constraints=[{"priority": "required"}])
        self.assert_code("SDK.INVALID_STRUCTURE", generate_harmony, SOURCE, request, CAP,
                         lambda _: HarmonyProviderResult("org.example.bad", "1", (1, 2, 3, 8)))
        self.assert_code("SDK.UNSUPPORTED_FORMAT", generate_harmony, SOURCE,
                         replace(request, protected_ranges=((1, 2),)), CAP)
        generate_harmony(SOURCE, replace(request, protected_ranges=((15360, 15361),)), CAP)
        self.assert_code("SDK.NUMBER_RANGE", generate_harmony,
                         SOURCE.replace(b'"ppq": 960', b'"ppq": 960.00000000000001'), request, CAP)

        core = json.loads(SOURCE)
        existing = dict(id="existing", start=0, duration=1, label="C")
        core["harmony"]["chords"].append(existing)
        self.assert_code("SDK.UNSUPPORTED_FORMAT", generate_harmony, json.dumps(core).encode(), request, CAP)
        existing["start"] = 15360
        adjacent = json.dumps(core).encode()
        generated = generate_harmony(adjacent, request, CAP)
        output = materialize_harmony_candidate(adjacent, request, generated, CAP)
        self.assertEqual(json.loads(output.output.copy_bytes())["harmony"]["chords"][0], existing)
        existing["id"] = candidate.chords[0].id
        self.assert_code("SDK.INVALID_ARGUMENT", generate_harmony, json.dumps(core).encode(), request, CAP)
        core["harmony"]["chords"] = []
        core["song"]["key"] = dict(state="tonal", tonic=dict(step="G", alter=0), mode="major")
        self.assert_code("SDK.UNSUPPORTED_FORMAT", generate_harmony, json.dumps(core).encode(), request, CAP)
        del core["song"]["key"]
        core["timeline"]["meterChanges"][0]["numerator"] = 3
        self.assert_code("SDK.UNSUPPORTED_FORMAT", generate_harmony, json.dumps(core).encode(), request, CAP)


if __name__ == "__main__":
    unittest.main()
