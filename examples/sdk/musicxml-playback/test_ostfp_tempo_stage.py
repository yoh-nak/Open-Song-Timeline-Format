"""Verify OSTFP tempo candidate pins, unchanged member bytes and review boundaries."""

from hashlib import sha256
from io import BytesIO
import json
import unittest
from wave import open as open_wave
from zipfile import ZIP_DEFLATED, ZIP_STORED, ZipFile, ZipInfo

from ostf_sdk import OstfpLimits, SdkError, open_project, read_core_note_window

from read_initial_tempo import TempoError
from stage_ostfp_initial_tempo import LIMITS, preview_ostfp_initial_tempo, stage_ostfp_initial_tempo
from test_tempo_plan import MARK_ID, MEASURE, SCORE, XML


SCORE_PATH = "song/main.ostf"
PRODUCTION_PATH = "mix/routing.json"
ASSET_PATH = "audio/source.wav"
MIME = b"application/vnd.ostf-project+zip"


def digest(data):
    return sha256(data).hexdigest()


def encode(value):
    return json.dumps(value, indent=2).encode("utf-8")


def fixture(*, production=True, matching=False, modify_production=None, modify_score=None, modify_manifest=None,
            audio_bytes=None, extra_members=(), compression=ZIP_DEFLATED):
    if audio_bytes is None:
        output = BytesIO()
        with open_wave(output, "wb") as audio:
            audio.setparams((1, 2, 8000, 16, "NONE", "not compressed"))
            audio.writeframes(bytes(32))
        audio_bytes = output.getvalue()
    score = json.loads(SCORE)
    if not matching:
        score["timeline"]["tempoChanges"] = [{"at": 480, "bpm": 120}]
        del score["notation"]["marks"]
    score["resources"] = [{"id": "raw-audio", "kind": "audio", "uri": ASSET_PATH, "sha256": digest(audio_bytes)}]
    if modify_score is not None:
        modify_score(score)
    score_bytes = encode(score)
    score_digest = digest(score_bytes)
    manifest = {
        "packageFormat": "OSTFP", "packageVersion": "2.0.0", "projectId": "tempo-project",
        "title": "Tempo import", "score": {"path": SCORE_PATH, "format": "OSTF", "version": "6.0.0", "sha256": score_digest},
        "documents": [],
        "assets": [{"id": "wave", "path": ASSET_PATH, "purpose": "audioSource", "sha256": digest(audio_bytes),
                    "sizeBytes": len(audio_bytes), "mediaType": "audio/wav"}],
        "bindings": [{"assetId": "wave", "documentPath": SCORE_PATH, "resourceKind": "coreResource", "resourceId": "raw-audio"}],
    }
    companion = None
    if production:
        defaults = {"audioChannels": 2, "gainDb": 0, "pan": 0, "mute": False, "solo": False, "soloSafe": False, "deviceIds": []}
        companion = {
            "profile": "OSTF-Production-Session", "profileVersion": "0.8.0",
            "score": {"formatVersion": "6.0.0", "sha256": score_digest},
            "channels": [
                {**defaults, "id": "flute-channel", "kind": "track", "trackId": "flute", "outputChannelId": "master"},
                {**defaults, "id": "master", "kind": "master"},
            ],
        }
        if modify_production is not None:
            modify_production(companion)
        companion = encode(companion)
        manifest["documents"].append({
            "id": "routing", "role": "productionSession", "path": PRODUCTION_PATH, "family": "OSTF-Production-Session",
            "version": "0.8.0", "sha256": digest(companion), "required": True,
        })
    if modify_manifest is not None:
        modify_manifest(manifest)
    buffer = BytesIO()
    with ZipFile(buffer, "w") as archive:
        def write(path, content, method=compression):
            member = ZipInfo(path)
            member.create_system = 0
            archive.writestr(member, content, compress_type=method)

        write("mimetype", MIME, ZIP_STORED)
        write("manifest.json", encode(manifest))
        write(SCORE_PATH, score_bytes)
        if companion is not None:
            write(PRODUCTION_PATH, companion)
        write(ASSET_PATH, audio_bytes)
        for name, content in extra_members:
            write(name, content)
    return buffer.getvalue(), score_bytes, audio_bytes


def stage(package, score, **overrides):
    parameters = {
        "expected_package_sha256": digest(package), "expected_base_sha256": digest(score),
        "expected_source_sha256": digest(XML), "measure_id": MEASURE, "mark_id": MARK_ID,
    }
    return stage_ostfp_initial_tempo(XML, package, **(parameters | overrides))


class OstfpTempoStageTest(unittest.TestCase):
    def test_manifest_production_and_audio_bindings(self):
        package, score, audio = fixture()
        preview = preview_ostfp_initial_tempo(XML, package, measure_id=MEASURE, mark_id=MARK_ID)
        self.assertEqual(preview["packageSha256"], digest(package))
        self.assertEqual(preview["baseSha256"], digest(score))
        self.assertEqual(preview["sourceSha256"], digest(XML))
        self.assertEqual(preview["changedMembers"], ["manifest.json", SCORE_PATH, PRODUCTION_PATH])
        output = stage(package, score)
        with ZipFile(BytesIO(output)) as after, ZipFile(BytesIO(package)) as before:
            self.assertEqual(set(after.namelist()), set(before.namelist()))
            self.assertEqual(after.read("mimetype"), before.read("mimetype"))
            self.assertEqual(after.read(ASSET_PATH), audio)
            revised = after.read(SCORE_PATH)
            production = after.read(PRODUCTION_PATH)
            self.assertEqual(
                production, before.read(PRODUCTION_PATH).replace(digest(score).encode(), digest(revised).encode(), 1),
            )
            expected_manifest = before.read("manifest.json").replace(digest(score).encode(), digest(revised).encode(), 1)
            expected_manifest = expected_manifest.replace(digest(before.read(PRODUCTION_PATH)).encode(), digest(production).encode(), 1)
            self.assertEqual(after.read("manifest.json"), expected_manifest)
        reopened = open_project(output, LIMITS)
        self.assertEqual(reopened.score_path, SCORE_PATH)
        self.assertEqual(reopened.resolve_resource(SCORE_PATH, "coreResource", "raw-audio").copy_bytes(), audio)
        self.assertEqual([note.id for note in read_core_note_window(revised, 0, 960, 65536, 2000)], ["first-note"])
        self.assertEqual(json.loads(revised)["notation"]["marks"][0]["id"], MARK_ID)
        self.assertEqual(json.loads(revised)["timeline"]["tempoChanges"], [{"at": 0, "bpm": 108.125}, {"at": 480, "bpm": 120}])

    def test_score_and_asset_package_without_production(self):
        package, score, audio = fixture(production=False)
        reopened = open_project(stage(package, score), LIMITS)
        self.assertEqual(reopened.resolve_resource(SCORE_PATH, "coreResource", "raw-audio").copy_bytes(), audio)

    def test_unchanged_import_returns_the_original_compressed_archive(self):
        package, score, _ = fixture(matching=True)
        self.assertEqual(preview_ostfp_initial_tempo(XML, package, measure_id=MEASURE)["changedMembers"], [])
        self.assertEqual(stage(package, score), package)

    def test_the_three_input_digests_are_checked(self):
        package, score, _ = fixture()
        for field, code in [
            ("expected_package_sha256", "package-changed"), ("expected_base_sha256", "base-changed"),
            ("expected_source_sha256", "source-changed"),
        ]:
            with self.subTest(field=field), self.assertRaises(TempoError) as failure:
                stage(package, score, **{field: "0" * 64})
            self.assertEqual(failure.exception.code, code)

    def test_time_dependent_production_needs_review(self):
        def automate(production):
            production["automation"] = [{
                "id": "gain-change", "target": {"kind": "channel", "channelId": "flute-channel", "parameter": "gainDb"},
                "valueType": "number", "interpolation": "step", "points": [{"tick": 0, "value": -2}],
            }]

        package, score, _ = fixture(modify_production=automate)
        open_project(package, LIMITS)
        with self.assertRaises(TempoError) as failure:
            stage(package, score)
        self.assertEqual(failure.exception.code, "companion-review")

    def test_score_lineage_and_manifest_metadata_need_review(self):
        for label, changes in [
            ("score-review", {"modify_score": lambda score: score.update(document={"id": "song", "revisionId": "original"})}),
            ("package-review", {"modify_manifest": lambda manifest: manifest.update(metadata={"producer": "example"})}),
        ]:
            package, score, _ = fixture(**changes)
            with self.subTest(label=label), self.assertRaises(TempoError) as failure:
                stage(package, score)
            self.assertEqual(failure.exception.code, label)

    def test_a_stored_candidate_cannot_exceed_the_archive_limit(self):
        package, score, _ = fixture()
        limit = OstfpLimits(max_archive_bytes=len(package), max_expanded_bytes=65536, max_members=16)
        with self.assertRaises(SdkError) as failure:
            stage(package, score, limits=limit)
        self.assertEqual(failure.exception.diagnostic.code, "SDK.RESOURCE_LIMIT")


if __name__ == "__main__":
    unittest.main()
