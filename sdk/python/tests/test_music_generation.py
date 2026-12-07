from dataclasses import replace
import json
import os
from pathlib import Path
import sys
import unittest

installed = os.environ.get("OSTF_TEST_INSTALLED_PYTHON")
sys.path.insert(0, str(Path(installed).resolve() if installed else Path(__file__).resolve().parents[1] / "src"))

from ostf_sdk import (ArtifactIdentity, BassGenerationRequest, BassProviderResult, HarmonyGenerationRequest, HarmonyProviderResult, MelodyGenerationRequest,
                      MelodyProviderResult, OstfpLimits, SdkError, describe_capabilities, generate_harmony,
                      generate_bass, generate_melody, inspect_implementation_profile, materialize_bass_candidate, materialize_harmony_candidate,
                      materialize_melody_candidate, materialize_ostfp_harmony_candidate,
                      materialize_ostfp_melody_candidate, materialize_ostfp_phrase_candidate, open_project,
                      RhythmGenerationRequest, RhythmHit, RhythmProviderResult, generate_rhythm, materialize_rhythm_candidate,
                      PhraseGenerationRequest, PhraseProviders, generate_phrase, materialize_phrase_candidate,
                      package_score, read_core_note_window)


ROOT = Path(__file__).resolve().parents[3]
FIXTURE = json.loads((ROOT / "sdk/fixtures/harmony-generation.json").read_bytes())
SOURCE = (ROOT / FIXTURE["score"]).read_bytes()
CAP = 65536
MELODY = json.loads((ROOT / "sdk/fixtures/melody-generation.json").read_bytes())
MELODY_SOURCE = (ROOT / MELODY["score"]).read_bytes()
BASS = json.loads((ROOT / "sdk/fixtures/bass-generation.json").read_bytes())
BASS_SOURCE = (ROOT / BASS["score"]).read_bytes()
RHYTHM = json.loads((ROOT / "sdk/fixtures/rhythm-generation.json").read_bytes())
RHYTHM_SOURCE = (ROOT / RHYTHM["score"]).read_bytes()
PHRASE = json.loads((ROOT / "sdk/fixtures/phrase-generation.json").read_bytes())
PHRASE_SOURCE = (ROOT / PHRASE["score"]).read_bytes()


class PhraseGenerationTests(unittest.TestCase):
    def setUp(self):
        value = PHRASE["request"]
        melody, bass, rhythm = (value[key] for key in ("melody", "bass", "rhythm"))
        self.request = PhraseGenerationRequest(
            value["id"],
            MelodyGenerationRequest(melody["id"], melody["trackId"], melody["clipId"], melody["startTick"], melody["rootPitch"]),
            BassGenerationRequest(bass["id"], bass["trackId"], bass["clipId"], bass["startTick"], bass["rootPitch"]),
            RhythmGenerationRequest(rhythm["id"], rhythm["trackId"], rhythm["clipId"], rhythm["startTick"], rhythm["kitId"],
                                    rhythm["kickSlotId"], rhythm["snareSlotId"], rhythm["hatSlotId"]),
        )

    def test_source_ticks_preserve_display_bar_numbering(self):
        harmony_core = json.loads(SOURCE)
        harmony_core["timeline"]["barOrigin"] = 1
        harmony_input = json.dumps(harmony_core).encode()
        request = FIXTURE["offline"]["request"]
        harmony_request = HarmonyGenerationRequest(id=request["id"], key=request["key"], start_tick=0)
        harmony = generate_harmony(harmony_input, harmony_request, CAP)
        self.assertEqual(harmony.chords[0].start, 0)
        harmony_result = materialize_harmony_candidate(harmony_input, harmony_request, harmony, CAP)
        self.assertEqual(json.loads(harmony_result.output.copy_bytes())["timeline"]["barOrigin"], 1)
        with self.assertRaisesRegex(SdkError, "Expected four complete bars"):
            generate_harmony(harmony_input, replace(harmony_request, start_tick=1), CAP)

        phrase_core = json.loads(PHRASE_SOURCE)
        phrase_core["timeline"]["barOrigin"] = 1
        phrase_input = json.dumps(phrase_core).encode()
        candidate = generate_phrase(phrase_input, self.request, CAP)
        result = materialize_phrase_candidate(phrase_input, self.request, candidate, CAP)
        output = result.output.copy_bytes()
        self.assertEqual(json.loads(output)["timeline"]["barOrigin"], 1)
        for part in (self.request.melody, self.request.bass, self.request.rhythm):
            notes = read_core_note_window(output, 1920, 3840, CAP, 100,
                                          track_id=part.track_id, clip_id=part.clip_id)
            self.assertEqual(notes[0].start_tick, 1920)
        shifted = replace(self.request, melody=replace(self.request.melody, start_tick=1921),
                          bass=replace(self.request.bass, start_tick=1921),
                          rhythm=replace(self.request.rhythm, start_tick=1921))
        with self.assertRaisesRegex(SdkError, "Expected one complete bar"):
            generate_phrase(phrase_input, shifted, CAP)

    def test_six_eight_phrase_saves_two_pitched_slots_per_part_and_eight_hits(self):
        self._check_compound_phrase(mixed_meter=False)

    def test_six_eight_phrase_after_four_four_intro(self):
        self._check_compound_phrase(mixed_meter=True)

    def _check_compound_phrase(self, *, mixed_meter):
        config = PHRASE["compound"]
        bar = 1920 if mixed_meter else config["startTick"]
        end = bar + config["startTick"]
        core = json.loads(PHRASE_SOURCE)
        compound = {"at": bar if mixed_meter else 0, "numerator": 6, "denominator": 8}
        meters = core["timeline"]["meterChanges"]
        core["timeline"]["meterChanges"] = (
            [meters[0], compound, {"at": end, "numerator": 3, "denominator": 4}] if mixed_meter else [compound]
        )
        core["harmony"]["chords"][0].update(start=bar, duration=config["startTick"])
        core["tracks"][0]["clips"][0]["start"] = bar - 240
        source = json.dumps(core, separators=(",", ":")).encode()
        request = replace(self.request, melody=replace(self.request.melody, start_tick=bar),
                          bass=replace(self.request.bass, start_tick=bar),
                          rhythm=replace(self.request.rhythm, start_tick=bar))
        profile = inspect_implementation_profile(describe_capabilities(), CAP)
        claim = next(value for value in profile["claims"] if value["id"] == "offline-phrase-6-8")
        self.assertEqual(claim["actions"], ("generate",))
        candidate = generate_phrase(source, request, CAP)
        self.assertEqual(candidate.melody.context.beat_ticks, config["beatTicks"])
        self.assertEqual(candidate.bass.context.beat_ticks, config["beatTicks"])
        self.assertEqual(candidate.rhythm.context.meter, "6/8")
        output = materialize_phrase_candidate(source, request, candidate, CAP).output.copy_bytes()
        self.assertEqual(json.loads(output)["timeline"], core["timeline"])
        parts = (request.melody, request.bass, request.rhythm)
        for index, (part, count) in enumerate(zip(parts, config["counts"], strict=True)):
            notes = read_core_note_window(output, bar, end, CAP, 100, track_id=part.track_id, clip_id=part.clip_id)
            self.assertEqual(len(notes), count)
            self.assertEqual(notes[0].start_tick, bar)
            if index < 2:
                midpoint = bar + config["beatTicks"]
                self.assertEqual([(note.start_tick, note.end_tick) for note in notes], [(bar, midpoint), (midpoint, end)])
            else:
                self.assertEqual([note.sound_slot_id for note in notes], RHYTHM["compound"]["slotIds"])
        if mixed_meter:
            core["timeline"]["meterChanges"][2]["at"] -= 240
            with self.assertRaises(SdkError) as crossing:
                generate_phrase(json.dumps(core).encode(), request, CAP)
            self.assertEqual(crossing.exception.diagnostic.code, "SDK.UNSUPPORTED_FORMAT")
            off_grid = replace(request, melody=replace(request.melody, start_tick=bar + 240),
                               bass=replace(request.bass, start_tick=bar + 240),
                               rhythm=replace(request.rhythm, start_tick=bar + 240))
            with self.assertRaises(SdkError) as partial_bar:
                generate_phrase(source, off_grid, CAP)
            self.assertEqual(partial_bar.exception.diagnostic.code, "SDK.INVALID_ARGUMENT")
        limits = OstfpLimits(max_archive_bytes=CAP, max_expanded_bytes=CAP, max_members=8)
        packed = package_score(source, limits, "phrase-6-8", "Phrase 6/8")
        project = materialize_ostfp_phrase_candidate(packed.original.copy_bytes(), packed.original.identify(),
                                                    limits, request, candidate)
        self.assertEqual(open_project(project.copy_bytes(), limits).score.original.copy_bytes(), output)

    def test_three_four_rhythm_and_phrase(self):
        profile = inspect_implementation_profile(describe_capabilities(), CAP)
        for name in ("offline-rhythm-3-4", "offline-phrase-3-4"):
            claim = next(value for value in profile["claims"] if value["id"] == name)
            self.assertEqual(claim["actions"], ("generate",))
        core = json.loads(PHRASE_SOURCE)
        core["timeline"]["meterChanges"][0]["numerator"] = 3
        core["harmony"]["chords"][0].update(start=1440, duration=1440)
        core["tracks"][0]["clips"][0]["start"] = 1200
        source = json.dumps(core).encode()
        request = replace(self.request, melody=replace(self.request.melody, start_tick=1440),
                          bass=replace(self.request.bass, start_tick=1440),
                          rhythm=replace(self.request.rhythm, start_tick=1440))
        candidate = generate_phrase(source, request, CAP)
        self.assertEqual([(hit.step, hit.slot_index) for hit in candidate.rhythm.provider.hits],
                         [(0, 0), (0, 2), (1, 2), (2, 1), (2, 2), (3, 2), (4, 0), (4, 2), (5, 2)])
        result = materialize_phrase_candidate(source, request, candidate, CAP)
        output = result.output.copy_bytes()
        for part, count in zip((request.melody, request.bass, request.rhythm), (3, 2, 9), strict=True):
            notes = read_core_note_window(output, 1440, 2880, CAP, 100, track_id=part.track_id, clip_id=part.clip_id)
            self.assertEqual(len(notes), count)
            self.assertEqual(notes[0].start_tick, 1440)
            self.assertTrue(all(note.end_tick <= 2880 for note in notes))
        limits = OstfpLimits(max_archive_bytes=CAP, max_expanded_bytes=CAP, max_members=8)
        project = package_score(source, limits, "phrase-waltz", "Phrase waltz")
        archive = materialize_ostfp_phrase_candidate(project.original.copy_bytes(), project.original.identify(),
                                                    limits, request, candidate)
        reopened = open_project(archive.copy_bytes(), limits)
        self.assertEqual(reopened.score.original.copy_bytes(), output)

        def beyond_bar(context):
            self.assertEqual(context.beats_per_bar, 3)
            return RhythmProviderResult("probe", "1", (RhythmHit(6, 1),))

        with self.assertRaises(SdkError) as invalid:
            generate_rhythm(source, request.rhythm, CAP, beyond_bar)
        self.assertEqual(invalid.exception.diagnostic.code, "SDK.INVALID_STRUCTURE")

    def test_three_four_phrase_preserves_existing_production(self):
        path = ROOT / PHRASE["waltzProject"]
        source = path.read_bytes()
        limits = OstfpLimits(max_archive_bytes=CAP, max_expanded_bytes=CAP, max_members=8)
        original = open_project(source, limits)
        score = original.score.original.copy_bytes()
        request = replace(self.request, melody=replace(self.request.melody, start_tick=1440),
                          bass=replace(self.request.bass, start_tick=1440),
                          rhythm=replace(self.request.rhythm, start_tick=1440))
        candidate = generate_phrase(score, request, CAP)
        result = materialize_ostfp_phrase_candidate(source, original.original.identify(), limits, request, candidate)
        identity = PHRASE["waltzMaterializedProject"]
        self.assertEqual(result.identify(), ArtifactIdentity(identity["sha256"], identity["byteLength"]))
        project = open_project(result.copy_bytes(), limits)
        expected = materialize_phrase_candidate(score, request, candidate, CAP)
        self.assertEqual(project.score.original.copy_bytes(), expected.output.copy_bytes())
        self.assertEqual(project.member_paths, original.member_paths)
        self.assertEqual(project.read_member("settings.txt").copy_bytes(), original.read_member("settings.txt").copy_bytes())
        production = json.loads(original.read_member("production.json").copy_bytes())
        manifest = json.loads(original.read_member("manifest.json").copy_bytes())
        digest = project.score.original.identify().sha256
        production["score"]["sha256"] = digest
        manifest["score"]["sha256"] = digest
        manifest["documents"][0]["sha256"] = project.read_member("production.json").identify().sha256
        self.assertEqual(json.loads(project.read_member("production.json").copy_bytes()), production)
        self.assertEqual(json.loads(project.read_member("manifest.json").copy_bytes()), manifest)
        self.assertEqual(source, path.read_bytes())

    def test_materialize_exact_phrase_from_one_original(self):
        profile = inspect_implementation_profile(describe_capabilities(), CAP)
        claim = next(value for value in profile["claims"] if value["id"] == "offline-phrase")
        self.assertEqual(claim["actions"], ("generate",))
        candidate = generate_phrase(PHRASE_SOURCE, self.request, CAP)
        for part, start in zip((candidate.melody, candidate.bass, candidate.rhythm), PHRASE["clipStarts"], strict=True):
            self.assertEqual(part.context.base_identity, candidate.base_identity)
            self.assertEqual(part.notes[0].start, start)
        result = materialize_phrase_candidate(PHRASE_SOURCE, self.request, candidate, CAP)
        expected = PHRASE["materializedCore"]
        self.assertEqual(result.output.identify(), ArtifactIdentity(expected["sha256"], expected["byteLength"]))
        self.assertEqual(result.original.copy_bytes(), PHRASE_SOURCE)
        for part, count in zip((self.request.melody, self.request.bass, self.request.rhythm), PHRASE["counts"], strict=True):
            notes = read_core_note_window(result.output.copy_bytes(), 1920, 3840, CAP, 100,
                                          track_id=part.track_id, clip_id=part.clip_id)
            self.assertEqual(len(notes), count)
            self.assertEqual(notes[0].start_tick, 1920)

    def test_materialize_ostfp_preserves_three_routes_and_attachment(self):
        archive = (ROOT / PHRASE["project"]).read_bytes()
        reviewed = (ROOT / PHRASE["companionReviewProject"]).read_bytes()
        limits = OstfpLimits(max_archive_bytes=CAP, max_expanded_bytes=CAP, max_members=8)
        project = open_project(archive, limits)
        identity = project.original.identify()
        score = project.score.original.copy_bytes()
        candidate = generate_phrase(score, self.request, CAP)
        output = materialize_ostfp_phrase_candidate(archive, identity, limits, self.request, candidate)
        expected = PHRASE["materializedProject"]
        self.assertEqual(output.identify(), ArtifactIdentity(expected["sha256"], expected["byteLength"]))
        reopened = open_project(output.copy_bytes(), limits)
        core = PHRASE["materializedCore"]
        self.assertEqual(reopened.score.original.identify(), ArtifactIdentity(core["sha256"], core["byteLength"]))
        self.assertEqual(reopened.member_paths, project.member_paths)
        self.assertEqual(reopened.read_member("settings.txt").copy_bytes(), project.read_member("settings.txt").copy_bytes())
        production = json.loads(project.read_member("production.json").copy_bytes())
        self.assertEqual([(row["trackId"], row["outputChannelId"]) for row in production["channels"][:3]],
                         [("lead", "master"), ("bass", "master"), ("drums", "master")])
        production["score"]["sha256"] = core["sha256"]
        self.assertEqual(json.loads(reopened.read_member("production.json").copy_bytes()), production)
        manifest = json.loads(project.read_member("manifest.json").copy_bytes())
        manifest["score"]["sha256"] = core["sha256"]
        manifest["documents"][0]["sha256"] = reopened.read_member("production.json").identify().sha256
        self.assertEqual(json.loads(reopened.read_member("manifest.json").copy_bytes()), manifest)
        stale = generate_phrase(score + b" ", self.request, CAP)
        invalid = replace(candidate, rhythm=replace(candidate.rhythm, notes=candidate.rhythm.notes[1:]))
        review_identity = open_project(reviewed, limits).original.identify()
        for source, pin, proposal, code in (
            (reviewed, identity, candidate, "SDK.STALE_ARTIFACT"),
            (archive, identity, stale, "SDK.STALE_ARTIFACT"),
            (archive, identity, invalid, "SDK.INVALID_STRUCTURE"),
            (reviewed, review_identity, candidate, "SDK.UNSUPPORTED_FORMAT"),
        ):
            with self.assertRaises(SdkError) as error:
                materialize_ostfp_phrase_candidate(source, pin, limits, self.request, proposal)
            self.assertEqual(error.exception.diagnostic.code, code)
        self.assertEqual(archive, (ROOT / PHRASE["project"]).read_bytes())
        self.assertEqual(reviewed, (ROOT / PHRASE["companionReviewProject"]).read_bytes())

    def test_provider_snapshot_and_atomic_rejection(self):
        mutable = bytearray(PHRASE_SOURCE)
        ranges = []
        changed_request = replace(self.request, rhythm=replace(self.request.rhythm, protected_ranges=ranges))

        def choose(_):
            mutable[:] = b"broken"
            ranges.append((1920, 3840))
            return MelodyProviderResult("org.example.phrase", "1", (0, 1, 2, 1))

        candidate = generate_phrase(mutable, changed_request, CAP, PhraseProviders(melody=choose))
        outcome = materialize_phrase_candidate(PHRASE_SOURCE, self.request, candidate, CAP)
        expected = PHRASE["materializedCore"]
        self.assertEqual(outcome.output.identify(), ArtifactIdentity(expected["sha256"], expected["byteLength"]))
        invalid = replace(candidate, rhythm=replace(candidate.rhythm, notes=candidate.rhythm.notes[1:]))
        for invoke, args, code in (
            (materialize_phrase_candidate, (PHRASE_SOURCE, self.request, invalid, CAP), "SDK.INVALID_STRUCTURE"),
            (materialize_phrase_candidate, (PHRASE_SOURCE+b" ", self.request, candidate, CAP), "SDK.STALE_ARTIFACT"),
            (materialize_phrase_candidate, (PHRASE_SOURCE, self.request, candidate, expected["byteLength"]-1), "SDK.RESOURCE_LIMIT"),
            (generate_phrase, (PHRASE_SOURCE, replace(self.request, bass=replace(self.request.bass, track_id="lead")), CAP),
             "SDK.INVALID_ARGUMENT"),
            (generate_phrase, (PHRASE_SOURCE, replace(self.request, bass=replace(self.request.bass, id=self.request.melody.id)), CAP),
             "SDK.INVALID_ARGUMENT"),
            (generate_phrase, (PHRASE_SOURCE, replace(self.request, rhythm=replace(self.request.rhythm, start_tick=0)), CAP),
             "SDK.INVALID_ARGUMENT"),
        ):
            with self.assertRaises(SdkError) as error:
                invoke(*args)
            self.assertEqual(error.exception.diagnostic.code, code)
        self.assertEqual(PHRASE_SOURCE, (ROOT / PHRASE["score"]).read_bytes())


class RhythmGenerationTests(unittest.TestCase):
    def setUp(self):
        value = RHYTHM["request"]
        self.request = RhythmGenerationRequest(
            value["id"], value["trackId"], value["clipId"], value["startTick"],
            value["kitId"], value["kickSlotId"], value["snareSlotId"], value["hatSlotId"],
        )

    def test_six_eight_rhythm_uses_two_groups_and_pins_the_meter(self):
        config = RHYTHM["compound"]
        core = json.loads(RHYTHM_SOURCE)
        core["timeline"]["meterChanges"] = [dict(at=0, numerator=6, denominator=8)]
        core["tracks"][0]["clips"][0]["start"] = 1200
        source = json.dumps(core).encode()
        request = replace(self.request, start_tick=1440)
        candidate = generate_rhythm(source, request, CAP)
        profile = inspect_implementation_profile(describe_capabilities(), CAP)
        claim = next(value for value in profile["claims"] if value["id"] == "offline-rhythm-6-8")
        self.assertEqual(claim["actions"], ("generate",))
        self.assertEqual(candidate.context.meter, "6/8")
        self.assertIsNone(candidate.context.beats_per_bar)
        self.assertEqual(candidate.provider.engine_id, "org.ostf.rhythm.compound")
        output = materialize_rhythm_candidate(source, request, candidate, CAP).output.copy_bytes()
        self.assertEqual(json.loads(output)["timeline"], core["timeline"])
        rows = read_core_note_window(output, 1440, 2880, CAP, 100, track_id="drums", clip_id="beat-clip")
        self.assertEqual([row.start_tick for row in rows], config["sourceStarts"])
        self.assertEqual([row.sound_slot_id for row in rows], config["slotIds"])

        def provider(context):
            self.assertEqual(context.meter, "6/8")
            recipe = config["provider"]
            return RhythmProviderResult(recipe["engineId"], recipe["engineVersion"],
                                        tuple(RhythmHit(hit["step"], hit["slotIndex"]) for hit in recipe["hits"]))

        supplied = generate_rhythm(source, request, CAP, provider)
        self.assertEqual([note.sound_slot_id for note in supplied.notes], ["bd", "sd"])
        with self.assertRaisesRegex(SdkError, "selected bar grid"):
            generate_rhythm(source, request, CAP,
                            lambda context: RhythmProviderResult("example", "1", (RhythmHit(6, 0),)))

    def test_exact_core_with_simultaneous_sound_slots(self):
        profile = inspect_implementation_profile(describe_capabilities(), CAP)
        claim = next(value for value in profile["claims"] if value["id"] == "offline-rhythm")
        self.assertEqual(claim["actions"], ("generate",))
        proposal = generate_rhythm(RHYTHM_SOURCE, self.request, CAP)
        self.assertEqual(proposal.context.slot_ids, ("bd", "sd", "hh"))
        self.assertEqual([note.sound_slot_id for note in proposal.notes], RHYTHM["slotIds"])
        output = materialize_rhythm_candidate(RHYTHM_SOURCE, self.request, proposal, CAP)
        expected = RHYTHM["materializedCore"]
        self.assertEqual(output.output.identify(), ArtifactIdentity(expected["sha256"], expected["byteLength"]))
        self.assertEqual(output.original.copy_bytes(), RHYTHM_SOURCE)
        rows = read_core_note_window(output.output.copy_bytes(), 1920, 3840, CAP, 100,
                                     track_id="drums", clip_id="beat-clip")
        self.assertEqual([row.start_tick for row in rows], RHYTHM["sourceStarts"])
        self.assertEqual([row.sound_slot_id for row in rows], RHYTHM["slotIds"])
        self.assertTrue(all(row.pitch is None and row.end_tick - row.start_tick == RHYTHM["duration"] for row in rows))

    def test_provider_validation_kit_membership_and_protection(self):
        value = RHYTHM["provider"]
        request = replace(self.request, velocity=77)
        supplied = RhythmProviderResult(value["engineId"], value["engineVersion"],
                                         tuple(RhythmHit(hit["step"], hit["slotIndex"]) for hit in value["hits"]))
        candidate = generate_rhythm(RHYTHM_SOURCE, request, CAP, lambda context: supplied)
        self.assertEqual([note.sound_slot_id for note in candidate.notes], RHYTHM["providerSlots"])
        self.assertTrue(all(note.velocity == 77 for note in candidate.notes))
        materialize_rhythm_candidate(RHYTHM_SOURCE, request, candidate, CAP)
        altered = replace(candidate, notes=(replace(candidate.notes[0], sound_slot_id="ride"), *candidate.notes[1:]))
        odd_grid = json.loads(RHYTHM_SOURCE)
        odd_grid["ppq"] = 479
        odd_grid["tracks"][0]["clips"][0]["start"] = 0
        duplicate_kit = json.loads(RHYTHM_SOURCE)
        duplicate_kit["drumKits"].append(duplicate_kit["drumKits"][0])
        for invoke, args, code in (
            (materialize_rhythm_candidate, (RHYTHM_SOURCE, request, altered, CAP), "SDK.INVALID_STRUCTURE"),
            (materialize_rhythm_candidate, (RHYTHM_SOURCE + b" ", request, candidate, CAP), "SDK.STALE_ARTIFACT"),
            (generate_rhythm, (RHYTHM_SOURCE, replace(request, hat_slot_id="ride"), CAP), "SDK.UNRESOLVED_RESOURCE"),
            (generate_rhythm, (RHYTHM_SOURCE, replace(request, kit_id="jazz-kit"), CAP), "SDK.UNRESOLVED_RESOURCE"),
            (generate_rhythm, (RHYTHM_SOURCE, replace(request, hat_slot_id="bd"), CAP), "SDK.INVALID_ARGUMENT"),
            (generate_rhythm, (json.dumps(odd_grid).encode(), replace(request, start_tick=0), CAP), "SDK.UNSUPPORTED_FORMAT"),
            (generate_rhythm, (json.dumps(duplicate_kit).encode(), request, CAP), "SDK.INVALID_STRUCTURE"),
            (generate_rhythm, (RHYTHM_SOURCE, replace(request, protected_ranges=((3839, 3840),)), CAP), "SDK.UNSUPPORTED_FORMAT"),
        ):
            with self.assertRaises(SdkError) as error:
                invoke(*args)
            self.assertEqual(error.exception.diagnostic.code, code)
        for hits in ((), (RhythmHit(8, 2),), (RhythmHit(0, 0), RhythmHit(0, 0))):
            with self.subTest(hits=hits), self.assertRaises(SdkError) as error:
                generate_rhythm(RHYTHM_SOURCE, request, CAP, lambda context: replace(supplied, hits=hits))
            self.assertEqual(error.exception.diagnostic.code, "SDK.INVALID_STRUCTURE")


class BassGenerationTests(unittest.TestCase):
    def test_six_eight_bass_retains_the_lead_and_pins_dotted_quarter_slots(self):
        config = BASS["compound"]
        core = json.loads(BASS_SOURCE)
        core["timeline"]["meterChanges"] = [{"at": 0, "numerator": 6, "denominator": 8}]
        core["harmony"]["chords"][0].update(start=config["startTick"], duration=config["startTick"])
        core["tracks"][1]["clips"][0]["start"] = config["startTick"] - 240
        source = json.dumps(core, separators=(",", ":")).encode()
        request = replace(self.request, start_tick=config["startTick"])
        profile = inspect_implementation_profile(describe_capabilities(), CAP)
        claim = next(value for value in profile["claims"] if value["id"] == "offline-bass-6-8")
        self.assertEqual(claim["actions"], ("generate",))
        candidate = generate_bass(source, request, CAP)
        self.assertEqual(candidate.provider.engine_id, "org.ostf.bass.compound")
        self.assertEqual([[note.start, note.duration, note.pitch] for note in candidate.notes], config["clipGates"])

        def provider(context):
            self.assertEqual((context.meter, context.beats_per_bar, context.beat_ticks), ("6/8", 2, config["beatTicks"]))
            return BassProviderResult("org.example.bass", "1", (1, 0))

        supplied = generate_bass(source, request, CAP, provider)
        output = materialize_bass_candidate(source, request, supplied, CAP).output.copy_bytes()
        reread = json.loads(output)
        self.assertEqual(reread["timeline"], core["timeline"])
        self.assertEqual(reread["tracks"][0], core["tracks"][0])
        notes = read_core_note_window(output, request.start_tick, 2 * request.start_tick, CAP, 100,
                                      track_id=request.track_id, clip_id=request.clip_id)
        self.assertEqual([[note.start_tick, note.end_tick, note.pitch] for note in notes], config["providerSourceGates"])
        with self.assertRaises(SdkError) as too_many:
            generate_bass(source, request, CAP, lambda _: BassProviderResult("probe", "1", (0, 1, 0)))
        self.assertEqual(too_many.exception.diagnostic.code, "SDK.INVALID_STRUCTURE")
        tampered = replace(supplied, context=replace(supplied.context, beat_ticks=480))
        with self.assertRaises(SdkError) as invalid:
            materialize_bass_candidate(source, request, tampered, CAP)
        self.assertEqual(invalid.exception.diagnostic.code, "SDK.INVALID_STRUCTURE")
        core["ppq"] = 481
        with self.assertRaises(SdkError) as odd_ppq:
            generate_bass(json.dumps(core).encode(), replace(request, start_tick=1443), CAP)
        self.assertEqual(odd_ppq.exception.diagnostic.code, "SDK.UNSUPPORTED_FORMAT")

    def test_three_four_bass_and_external_provider(self):
        profile = inspect_implementation_profile(describe_capabilities(), CAP)
        claim = next(value for value in profile["claims"] if value["id"] == "offline-bass-3-4")
        self.assertEqual(claim["actions"], ("generate",))
        core = json.loads(BASS_SOURCE)
        core["timeline"]["meterChanges"][0]["numerator"] = 3
        core["harmony"]["chords"][0].update(start=1440, duration=1440)
        core["tracks"][1]["clips"][0]["start"] = 1200
        source = json.dumps(core).encode()
        request = BassGenerationRequest("pulse", "bass", "bass-clip", 1440, 36)
        candidate = generate_bass(source, request, CAP)
        self.assertEqual(candidate.context.beats_per_bar, 3)
        self.assertEqual([(note.start, note.duration, note.pitch) for note in candidate.notes],
                         [(240, 960, 36), (1200, 480, 43)])

        def provider(context):
            self.assertEqual(context.beats_per_bar, 3)
            return BassProviderResult("probe", "1", (1, 0))

        changed = generate_bass(source, request, CAP, provider)
        result = materialize_bass_candidate(source, request, changed, CAP)
        output = result.output.copy_bytes()
        self.assertEqual(json.loads(output)["tracks"][0], core["tracks"][0])
        notes = read_core_note_window(output, 1440, 2880, CAP, 100, track_id="bass", clip_id="bass-clip")
        self.assertEqual([(note.start_tick, note.end_tick, note.pitch) for note in notes],
                         [(1440, 2400, 43), (2400, 2880, 36)])
        with self.assertRaises(SdkError) as invalid:
            generate_bass(source, request, CAP, lambda _: BassProviderResult("probe", "1", (1, 0, 1)))
        self.assertEqual(invalid.exception.diagnostic.code, "SDK.INVALID_STRUCTURE")

    def setUp(self):
        value = BASS["request"]
        self.request = BassGenerationRequest(value["id"], value["trackId"], value["clipId"],
                                             value["startTick"], value["rootPitch"])

    def test_materialize_exact_core_with_three_gates(self):
        profile = inspect_implementation_profile(describe_capabilities(), CAP)
        claim = next(value for value in profile["claims"] if value["id"] == "offline-bass")
        self.assertEqual(claim["actions"], ("generate",))
        proposal = generate_bass(BASS_SOURCE, self.request, CAP)
        self.assertEqual(proposal.context.bass_pitches, (36, 43))
        self.assertEqual([note.start for note in proposal.notes], BASS["clipStarts"])
        self.assertEqual([note.duration for note in proposal.notes], BASS["durations"])
        self.assertTrue(all(note.velocity is None for note in proposal.notes))
        result = materialize_bass_candidate(BASS_SOURCE, self.request, proposal, CAP)
        expected = BASS["materializedCore"]
        self.assertEqual(result.output.identify(), ArtifactIdentity(expected["sha256"], expected["byteLength"]))
        self.assertEqual(result.original.copy_bytes(), BASS_SOURCE)
        output = result.output.copy_bytes()
        notes = read_core_note_window(output, 1920, 3840, CAP, 100, track_id="bass", clip_id="bass-clip")
        self.assertEqual([[note.start_tick, note.end_tick, note.pitch] for note in notes], BASS["sourceGates"])
        self.assertEqual(json.loads(output)["tracks"][0], json.loads(BASS_SOURCE)["tracks"][0])

    def test_provider_scope_and_written_fifth(self):
        value = BASS["provider"]
        request = replace(self.request, velocity=82)
        supplied = BassProviderResult(value["engineId"], value["engineVersion"], tuple(value["pitchIndices"]))

        def choose(context):
            self.assertEqual(context.bass_pitches, (36, 43))
            return supplied

        candidate = generate_bass(BASS_SOURCE, request, CAP, choose)
        self.assertEqual([note.pitch for note in candidate.notes], BASS["providerPitches"])
        self.assertTrue(all(note.velocity == 82 for note in candidate.notes))
        materialize_bass_candidate(BASS_SOURCE, request, candidate, CAP)
        diminished = json.loads(BASS_SOURCE)
        diminished["harmony"]["chords"][0]["intervals"] = [0, 3, 6]
        alternate = generate_bass(json.dumps(diminished).encode(), request, CAP)
        self.assertEqual([note.pitch for note in alternate.notes], [36, 42, 36])
        occupied = json.loads(BASS_SOURCE)
        occupied["tracks"][1]["clips"].append({"id": "spill", "start": 1800, "duration": 300,
                                              "notes": [{"id": "spill-note", "start": 0, "duration": 300,
                                                         "pitch": 43, "enabled": False}]})
        for invoke, args, code in (
            (generate_bass, (BASS_SOURCE, request, CAP, lambda _: replace(supplied, pitch_indices=(0, 2, 1))),
             "SDK.INVALID_STRUCTURE"),
            (materialize_bass_candidate, (BASS_SOURCE + b" ", request, candidate, CAP), "SDK.STALE_ARTIFACT"),
            (materialize_bass_candidate, (BASS_SOURCE, request, replace(candidate, notes=candidate.notes[1:]), CAP),
             "SDK.INVALID_STRUCTURE"),
            (generate_bass, (BASS_SOURCE, replace(request, protected_ranges=((3839, 3840),)), CAP),
             "SDK.UNSUPPORTED_FORMAT"),
            (generate_bass, (json.dumps(occupied).encode(), request, CAP), "SDK.UNSUPPORTED_FORMAT"),
        ):
            with self.assertRaises(SdkError) as error:
                invoke(*args)
            self.assertEqual(error.exception.diagnostic.code, code)


def request_for(config):
    value = config["request"]
    options = {field: value[field] for field in ("ending", "mode") if field in value}
    return HarmonyGenerationRequest(value["id"], value["startTick"], value["key"], **options)


class HarmonyGenerationTests(unittest.TestCase):
    def test_four_bars_of_fixed_three_four(self):
        profile = inspect_implementation_profile(describe_capabilities(), CAP)
        claim = next(value for value in profile["claims"] if value["id"] == "offline-harmony-3-4")
        self.assertEqual(claim["actions"], ("generate",))
        for ppq in (480, 960):
            with self.subTest(ppq=ppq):
                core = json.loads(SOURCE)
                core["ppq"] = ppq
                core["timeline"]["barOrigin"] = 1
                core["timeline"]["meterChanges"][0]["numerator"] = 3
                bar = 3 * ppq
                request = HarmonyGenerationRequest(id="cadence", key="C", start_tick=bar)
                source = json.dumps(core).encode()
                candidate = generate_harmony(source, request, CAP)
                self.assertEqual(candidate.context.meter, "3/4")
                expected = [(label, (index + 1) * bar, bar)
                            for index, label in enumerate(FIXTURE["offline"]["labels"])]
                self.assertEqual([(chord.label, chord.start, chord.duration) for chord in candidate.chords], expected)
                result = materialize_harmony_candidate(source, request, candidate, CAP)
                reopened = json.loads(result.output.copy_bytes())
                self.assertEqual(reopened["timeline"], core["timeline"])
                self.assertEqual([(chord["label"], chord["start"], chord["duration"])
                                  for chord in reopened["harmony"]["chords"]], expected)
                self.assert_code("SDK.INVALID_ARGUMENT", generate_harmony, source,
                                 replace(request, start_tick=4 * ppq), CAP)
                core["timeline"]["meterChanges"].append({"at": 2 * bar, "numerator": 4, "denominator": 4})
                self.assert_code("SDK.UNSUPPORTED_FORMAT", generate_harmony, json.dumps(core).encode(), request, CAP)

    def test_harmony_preserves_six_eight_and_gives_provider_the_full_bar(self):
        profile = inspect_implementation_profile(describe_capabilities(), CAP)
        claim = next(value for value in profile["claims"] if value["id"] == "offline-harmony-6-8")
        self.assertEqual(claim["actions"], ("generate",))
        core = json.loads(SOURCE)
        core["ppq"] = 481
        core["timeline"]["meterChanges"] = [dict(at=0, numerator=6, denominator=8)]
        source = json.dumps(core).encode()
        request = replace(request_for(FIXTURE["offline"]), start_tick=1443)

        def provider(context):
            self.assertEqual(context.ticks_per_bar, 1443)
            self.assertEqual(context.meter, "6/8")
            recipe = FIXTURE["external"]["provider"]
            return HarmonyProviderResult(recipe["engineId"], recipe["engineVersion"], tuple(recipe["degrees"]))

        candidate = generate_harmony(source, request, CAP, provider)
        output = materialize_harmony_candidate(source, request, candidate, CAP).output.copy_bytes()
        legacy = replace(candidate, context=replace(candidate.context, meter=None))
        self.assertEqual(materialize_harmony_candidate(source, request, legacy, CAP).output.copy_bytes(), output)
        tampered = replace(candidate, context=replace(candidate.context, meter="3/4"))
        self.assert_code("SDK.INVALID_STRUCTURE", materialize_harmony_candidate, source, request, tampered, CAP)
        reopened = json.loads(output)
        self.assertEqual(reopened["timeline"], core["timeline"])
        self.assertEqual([(chord["start"], chord["duration"]) for chord in reopened["harmony"]["chords"]],
                         [(1443, 1443), (2886, 1443), (4329, 1443), (5772, 1443)])
        core["timeline"]["meterChanges"][0]["numerator"] = 9
        self.assert_code("SDK.UNSUPPORTED_FORMAT", generate_harmony, json.dumps(core).encode(), request, CAP)

    def test_harmony_uses_local_bar_origin_between_meter_changes(self):
        core = json.loads(SOURCE)
        core["ppq"] = 480
        core["timeline"]["meterChanges"] = [
            dict(at=0, numerator=4, denominator=4),
            dict(at=1920, numerator=6, denominator=8),
            dict(at=7680, numerator=3, denominator=4),
        ]
        intro = dict(id="intro", start=0, duration=1920, label="G")
        core["harmony"]["chords"].append(intro)
        source = json.dumps(core).encode()
        request = replace(request_for(FIXTURE["offline"]), start_tick=1920, protected_ranges=((0, 1920),))
        candidate = generate_harmony(source, request, CAP)
        self.assertEqual(candidate.context.meter, "6/8")
        self.assertEqual([(chord.label, chord.start, chord.duration) for chord in candidate.chords],
                         [("C", 1920, 1440), ("F", 3360, 1440), ("G", 4800, 1440), ("C", 6240, 1440)])
        output = materialize_harmony_candidate(source, request, candidate, CAP).output.copy_bytes()
        reopened = json.loads(output)
        self.assertEqual(reopened["timeline"], core["timeline"])
        self.assertEqual(reopened["harmony"]["chords"][0], intro)
        bounds = OstfpLimits(max_archive_bytes=CAP, max_expanded_bytes=CAP, max_members=8)
        archive = package_score(source, bounds, "meter-span", "Meter span")
        applied = materialize_ostfp_harmony_candidate(archive.original.copy_bytes(), archive.original.identify(),
                                                      bounds, request, candidate)
        self.assertEqual(open_project(applied.copy_bytes(), bounds).score.original.copy_bytes(), output)
        self.assert_code("SDK.INVALID_ARGUMENT", generate_harmony, source, replace(request, start_tick=2880), CAP)
        self.assert_code("SDK.UNSUPPORTED_FORMAT", generate_harmony, source, replace(request, start_tick=3360), CAP)
        core["timeline"]["meterChanges"][1]["at"] = 1919
        self.assert_code("SDK.UNSUPPORTED_FORMAT", generate_harmony, json.dumps(core).encode(), request, CAP)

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

    def test_plagal_ending_requires_degree_four_followed_by_the_tonic(self):
        config = FIXTURE["plagal"]
        request = request_for(config)
        lf_source = SOURCE.replace(b"\r\n", b"\n")
        for score, key in ((lf_source, "materializedCore"),
                           (lf_source.replace(b"\n", b"\r\n"), "materializedCoreCrlf")):
            with self.subTest(vector=key):
                major = generate_harmony(score, request, CAP)
                self.assertEqual(list(major.provider.degrees), config["degrees"])
                written = materialize_harmony_candidate(score, request, major, CAP)
                expected = config[key]
                self.assertEqual(written.output.identify(), ArtifactIdentity(expected["sha256"], expected["byteLength"]))
                self.assertEqual([chord["label"] for chord in json.loads(written.output.copy_bytes())["harmony"]["chords"]],
                                 config["labels"])
        minor = generate_harmony(SOURCE, replace(request, key="A", mode="minor"), CAP)
        self.assertEqual([chord.label for chord in minor.chords], config["minorLabels"])

        def provider(context):
            self.assertEqual(context.ending, "plagal")
            return HarmonyProviderResult("org.example.harmony", "3", (1, 2, 4, 1))

        external = generate_harmony(SOURCE, request, CAP, provider)
        materialize_harmony_candidate(SOURCE, request, external, CAP)
        for wrong in ((1, 6, 5, 1), (1, 6, 4, 5)):
            with self.subTest(degrees=wrong):
                result = replace(external.provider, degrees=wrong)
                self.assert_code("SDK.INVALID_STRUCTURE", generate_harmony, SOURCE, request, CAP, lambda _: result)
                self.assert_code("SDK.INVALID_STRUCTURE", materialize_harmony_candidate, SOURCE,
                                 request, replace(external, provider=result), CAP)

    def test_harmony_seed_selects_a_stable_recipe_and_binds_the_candidate(self):
        config = FIXTURE["seeded"]
        request = request_for(config)
        profile = inspect_implementation_profile(describe_capabilities(), CAP)
        claim = next(value for value in profile["claims"] if value["id"] == "offline-harmony-seed")
        self.assertEqual(claim["actions"], ("generate",))
        unseeded = generate_harmony(SOURCE, request, CAP)
        self.assertEqual(unseeded.provider.engine_version, "1")
        self.assertIsNone(unseeded.context.seed)
        for variant in config["variants"]:
            seeded = replace(request, seed=variant["seed"])
            with self.subTest(seed=seeded.seed):
                candidate = generate_harmony(SOURCE, seeded, CAP)
                self.assertEqual(candidate.provider.engine_version, "2")
                self.assertEqual(candidate.context.seed, seeded.seed)
                self.assertEqual(list(candidate.provider.degrees), variant["degrees"])
                self.assertEqual(generate_harmony(SOURCE, seeded, CAP), candidate)
                written = materialize_harmony_candidate(SOURCE, seeded, candidate, CAP)
                self.assertEqual([chord["label"] for chord in json.loads(written.output.copy_bytes())["harmony"]["chords"]],
                                 variant["labels"])
                self.assert_code("SDK.INVALID_STRUCTURE", materialize_harmony_candidate, SOURCE,
                                 replace(seeded, seed=0 if seeded.seed else 1), candidate, CAP)

        def provider(context):
            self.assertEqual(context.seed, 9)
            return HarmonyProviderResult("org.example.harmony", "3", (1, 2, 4, 1))

        seeded = replace(request, seed=9)
        custom = generate_harmony(SOURCE, seeded, CAP, provider)
        materialize_harmony_candidate(SOURCE, seeded, custom, CAP)
        for seed in (-1, 1.25, 1 << 32, True):
            self.assert_code("SDK.INVALID_ARGUMENT", generate_harmony, SOURCE, replace(request, seed=seed), CAP)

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

    def test_harmonic_minor_preserves_the_authored_key_and_raises_degree_seven(self):
        config = FIXTURE["harmonicMinor"]
        request = request_for(config)
        core = json.loads(SOURCE)
        tonic = {"step": "A", "alter": 0}
        core["song"]["key"] = {"state": "tonal", "tonic": tonic, "mode": "minor"}
        core["harmony"]["scales"].append(dict(id="raised-seventh-scale", start=0, duration=15360,
                                            tonic=tonic, intervals=config["scale"]))
        source = json.dumps(core).encode()
        profile = inspect_implementation_profile(describe_capabilities(), CAP)
        claim = next(value for value in profile["claims"] if value["id"] == "offline-harmony-harmonic-minor")
        self.assertEqual(claim["actions"], ("generate",))
        generated = generate_harmony(source, request, CAP)
        self.check_chords([chord.as_dict() for chord in generated.chords], config)
        written = json.loads(materialize_harmony_candidate(source, request, generated, CAP).output.copy_bytes())
        self.assertEqual(written["song"]["key"], core["song"]["key"])
        self.assertEqual(written["harmony"]["scales"], core["harmony"]["scales"])
        self.check_chords(written["harmony"]["chords"], config)

        def provider(context):
            self.assertEqual(context.mode, "harmonic-minor")
            recipe = config["provider"]
            return HarmonyProviderResult(recipe["engineId"], recipe["engineVersion"], tuple(recipe["degrees"]))

        supplied = generate_harmony(source, request, CAP, provider)
        self.assertEqual([chord.label for chord in supplied.chords], config["providerLabels"])
        self.assertEqual(supplied.chords[1].intervals, (0, 4, 8))
        self.assertEqual(supplied.chords[2].root, ("G", 1))
        materialize_harmony_candidate(source, request, supplied, CAP)
        core["harmony"]["scales"][0]["intervals"] = FIXTURE["minor"]["scale"]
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
        core["timeline"]["meterChanges"][0]["numerator"] = 5
        self.assert_code("SDK.UNSUPPORTED_FORMAT", generate_harmony, json.dumps(core).encode(), request, CAP)


class MelodyGenerationTests(unittest.TestCase):
    def test_six_eight_melody_and_provider_use_exact_dotted_quarter_slots(self):
        profile = inspect_implementation_profile(describe_capabilities(), CAP)
        claim = next(value for value in profile["claims"] if value["id"] == "offline-melody-6-8")
        self.assertEqual(claim["actions"], ("generate",))
        compound = MELODY["compound"]
        core = json.loads(MELODY_SOURCE)
        core["timeline"]["meterChanges"][0].update(numerator=6, denominator=8)
        core["harmony"]["chords"][0].update(start=compound["startTick"], duration=compound["startTick"])
        core["tracks"][0]["clips"][0]["start"] = compound["clipStartTick"]
        source = json.dumps(core, separators=(",", ":")).encode()
        request = replace(self.request, start_tick=compound["startTick"])
        candidate = generate_melody(source, request, CAP)
        self.assertEqual(candidate.provider.engine_id, "org.ostf.melody.compound")
        self.assertEqual([[note.start, note.duration, note.pitch] for note in candidate.notes], compound["notes"])

        def provider(context):
            self.assertEqual((context.meter, context.beats_per_bar, context.beat_ticks), ("6/8", 2, compound["beatTicks"]))
            return MelodyProviderResult("org.example.melody", "1", tuple(compound["providerIndices"]))

        custom = generate_melody(source, request, CAP, provider)
        result = materialize_melody_candidate(source, request, custom, CAP)
        self.assertEqual(result.output.identify().as_dict(), compound["providerCore"])
        edited = result.output.copy_bytes()
        reread = json.loads(edited)
        self.assertEqual(reread["timeline"], core["timeline"])
        self.assertEqual(reread["tracks"][1], core["tracks"][1])
        notes = read_core_note_window(edited, request.start_tick, 2 * request.start_tick, CAP, 100,
                                      track_id=request.track_id, clip_id=request.clip_id)
        self.assertEqual([[note.start_tick, note.end_tick, note.pitch] for note in notes], compound["providerNotes"])
        limits = OstfpLimits(max_archive_bytes=CAP, max_expanded_bytes=CAP, max_members=8)
        packed = package_score(source, limits, "melody-6-8", "Melody 6/8")
        updated = materialize_ostfp_melody_candidate(packed.original.copy_bytes(), packed.original.identify(),
                                                    limits, request, custom)
        self.assertEqual(open_project(updated.copy_bytes(), limits).score.original.copy_bytes(), edited)
        tampered = replace(custom, context=replace(custom.context, beat_ticks=compound["beatTicks"] - 1))
        with self.assertRaises(SdkError) as invalid:
            materialize_melody_candidate(source, request, tampered, CAP)
        self.assertEqual(invalid.exception.diagnostic.code, "SDK.INVALID_STRUCTURE")
        with self.assertRaises(SdkError) as invalid_provider:
            generate_melody(source, request, CAP, lambda _: MelodyProviderResult("probe", "1", (0, 1, 2)))
        self.assertEqual(invalid_provider.exception.diagnostic.code, "SDK.INVALID_STRUCTURE")
        protected_start = request.start_tick + compound["beatTicks"]
        with self.assertRaises(SdkError) as protected:
            generate_melody(source, replace(request, protected_ranges=((protected_start, protected_start + 1),)), CAP)
        self.assertEqual(protected.exception.diagnostic.code, "SDK.UNSUPPORTED_FORMAT")
        core["ppq"] = 961
        with self.assertRaises(SdkError) as odd_ppq:
            generate_melody(json.dumps(core).encode(), replace(request, start_tick=2883), CAP)
        self.assertEqual(odd_ppq.exception.diagnostic.code, "SDK.UNSUPPORTED_FORMAT")

    def test_three_four_melody_and_external_provider(self):
        profile = inspect_implementation_profile(describe_capabilities(), CAP)
        claim = next(value for value in profile["claims"] if value["id"] == "offline-melody-3-4")
        self.assertEqual(claim["actions"], ("generate",))
        core = json.loads(MELODY_SOURCE)
        core["timeline"]["meterChanges"][0]["numerator"] = 3
        core["harmony"]["chords"][0].update(start=2880, duration=2880)
        core["tracks"][0]["clips"][0]["start"] = 2400
        source = json.dumps(core).encode()
        request = MelodyGenerationRequest("motif", "lead", "lead-clip", 2880, 60)
        candidate = generate_melody(source, request, CAP)
        self.assertEqual(candidate.context.beats_per_bar, 3)
        self.assertEqual([(note.start, note.duration, note.pitch) for note in candidate.notes],
                         [(480, 960, 60), (1440, 960, 64), (2400, 960, 67)])

        def provider(context):
            self.assertEqual(context.beats_per_bar, 3)
            return MelodyProviderResult("probe", "1", (2, 1, 0))

        changed = generate_melody(source, request, CAP, provider)
        result = materialize_melody_candidate(source, request, changed, CAP)
        output = result.output.copy_bytes()
        self.assertEqual(json.loads(output)["tracks"][1], core["tracks"][1])
        notes = read_core_note_window(output, 2880, 5760, CAP, 100, track_id="lead", clip_id="lead-clip")
        self.assertEqual([(note.start_tick, note.end_tick, note.pitch) for note in notes],
                         [(2880, 3840, 67), (3840, 4800, 64), (4800, 5760, 60)])
        with self.assertRaises(SdkError) as invalid:
            generate_melody(source, request, CAP, lambda _: MelodyProviderResult("probe", "1", (0, 1, 2, 1)))
        self.assertEqual(invalid.exception.diagnostic.code, "SDK.INVALID_STRUCTURE")
        with self.assertRaises(SdkError) as off_grid:
            generate_melody(source, replace(request, start_tick=3840), CAP)
        self.assertEqual(off_grid.exception.diagnostic.code, "SDK.INVALID_ARGUMENT")

    def setUp(self):
        values = MELODY["request"]
        self.request = MelodyGenerationRequest(values["id"], values["trackId"], values["clipId"], values["startTick"],
                                               values["rootPitch"])

    def test_apply_melody_in_ostfp_preserves_mixer_and_bound_attachment(self):
        archive = (ROOT / MELODY["project"]).read_bytes()
        reviewed = (ROOT / MELODY["companionReviewProject"]).read_bytes()
        limits = OstfpLimits(max_archive_bytes=CAP, max_expanded_bytes=CAP, max_members=8)
        project = open_project(archive, limits)
        reviewed_project = open_project(reviewed, limits)
        identity = project.original.identify()
        score = project.score.original.copy_bytes()
        candidate = generate_melody(score, self.request, CAP)
        output = materialize_ostfp_melody_candidate(archive, identity, limits, self.request, candidate)
        expected = MELODY["materializedProject"]
        self.assertEqual(output.identify(), ArtifactIdentity(expected["sha256"], expected["byteLength"]))
        reopened = open_project(output.copy_bytes(), limits)
        standalone = materialize_melody_candidate(score, self.request, candidate, CAP).output.copy_bytes()
        self.assertEqual(reopened.score.original.copy_bytes(), standalone)
        self.assertEqual(reopened.member_paths, project.member_paths)
        self.assertEqual(reopened.read_member("settings.txt").copy_bytes(),
                         project.read_member("settings.txt").copy_bytes())
        score_sha = reopened.score.original.identify().sha256
        mix = json.loads(project.read_member("production.json").copy_bytes())
        self.assertEqual(mix["channels"][0]["trackId"], self.request.track_id)
        mix["score"]["sha256"] = score_sha
        self.assertEqual(json.loads(reopened.read_member("production.json").copy_bytes()), mix)
        manifest = json.loads(project.read_member("manifest.json").copy_bytes())
        manifest["score"]["sha256"] = score_sha
        manifest["documents"][0]["sha256"] = reopened.read_member("production.json").identify().sha256
        self.assertEqual(json.loads(reopened.read_member("manifest.json").copy_bytes()), manifest)
        stale = generate_melody(score + b" ", self.request, CAP)
        for source, pin, proposal, code in (
            (reviewed, identity, candidate, "SDK.STALE_ARTIFACT"),
            (archive, identity, stale, "SDK.STALE_ARTIFACT"),
            (reviewed, reviewed_project.original.identify(), candidate, "SDK.UNSUPPORTED_FORMAT"),
        ):
            with self.assertRaises(SdkError) as error:
                materialize_ostfp_melody_candidate(source, pin, limits, self.request, proposal)
            self.assertEqual(error.exception.diagnostic.code, code)
        self.assertEqual(archive, (ROOT / MELODY["project"]).read_bytes())
        self.assertEqual(reviewed, (ROOT / MELODY["companionReviewProject"]).read_bytes())

    def test_offline_melody_preserves_all_bytes_outside_the_notes(self):
        profile = inspect_implementation_profile(describe_capabilities(), CAP)
        claim = next(row for row in profile["claims"] if row["id"] == "offline-melody")
        self.assertEqual(claim["actions"], ("generate",))
        candidate = generate_melody(MELODY_SOURCE, self.request, CAP)
        self.assertEqual([note.start for note in candidate.notes], MELODY["clipStarts"])
        self.assertEqual([note.pitch for note in candidate.notes], MELODY["pitches"])
        fields = [note.as_dict() for note in candidate.notes]
        self.assertTrue(all("velocity" not in note and note["duration"] == 960 for note in fields))
        result = materialize_melody_candidate(MELODY_SOURCE, self.request, candidate, CAP)
        expected = MELODY_SOURCE.replace(b'"notes": []',
                                         b'"notes": ' + json.dumps(fields, separators=(",", ":")).encode())
        self.assertEqual(result.output.copy_bytes(), expected)
        self.assertEqual(result.original.copy_bytes(), MELODY_SOURCE)
        windows = read_core_note_window(expected, 3840, 7680, CAP, 100, track_id=self.request.track_id,
                                        clip_id=self.request.clip_id)
        self.assertEqual([note.start_tick for note in windows], MELODY["sourceStarts"])
        self.assertEqual([note.pitch for note in windows], MELODY["pitches"])
        with self.assertRaises(SdkError) as replay:
            materialize_melody_candidate(expected, self.request, candidate, CAP)
        self.assertEqual(replay.exception.diagnostic.code, "SDK.STALE_ARTIFACT")

        def provider(context):
            self.assertEqual(context.chord_pitches, (60, 64, 67))
            self.assertEqual(context.clip_start_tick, 3360)
            values = MELODY["provider"]
            return MelodyProviderResult(values["engineId"], values["engineVersion"], tuple(values["pitchIndices"]))

        request = replace(self.request, velocity=75)
        supplied = generate_melody(MELODY_SOURCE, request, CAP, provider)
        self.assertEqual([note.pitch for note in supplied.notes], MELODY["providerPitches"])
        self.assertTrue(all(note.velocity == 75 for note in supplied.notes))
        materialize_melody_candidate(MELODY_SOURCE, request, supplied, CAP)

    def test_checks_identities_and_scope_with_a_later_clip(self):
        candidate = generate_melody(MELODY_SOURCE, self.request, CAP)
        with self.assertRaises(SdkError) as stale:
            materialize_melody_candidate(MELODY_SOURCE + b" ", self.request, candidate, CAP)
        self.assertEqual(stale.exception.diagnostic.code, "SDK.STALE_ARTIFACT")
        altered = replace(candidate, notes=(replace(candidate.notes[0], pitch=62), *candidate.notes[1:]))
        with self.assertRaises(SdkError) as bad:
            materialize_melody_candidate(MELODY_SOURCE, self.request, altered, CAP)
        self.assertEqual(bad.exception.diagnostic.code, "SDK.INVALID_STRUCTURE")
        for request, code in (
            (replace(self.request, root_pitch=61), "SDK.INVALID_ARGUMENT"),
            (replace(self.request, protected_ranges=((7679, 7680),)), "SDK.UNSUPPORTED_FORMAT"),
        ):
            with self.subTest(request=request), self.assertRaises(SdkError) as error:
                generate_melody(MELODY_SOURCE, request, CAP)
            self.assertEqual(error.exception.diagnostic.code, code)
        generate_melody(MELODY_SOURCE, replace(self.request, protected_ranges=((7680, 7681),)), CAP)
        core = json.loads(MELODY_SOURCE)
        core["tracks"].reverse()
        clips = core["tracks"][1]["clips"]
        clips[0]["duration"] = 4320
        clips.insert(0, dict(id="earlier", start=0, duration=960, notes=[]))
        source = json.dumps(core).encode()
        candidate = generate_melody(source, self.request, CAP)
        out = materialize_melody_candidate(source, self.request, candidate, CAP)
        clips[1]["notes"] = [note.as_dict() for note in candidate.notes]
        self.assertEqual(json.loads(out.output.copy_bytes()), core)
        clips[1]["notes"] = []
        clips[0] = dict(id="overlap", start=3840, duration=960,
                        notes=[dict(id="overlap-note", start=0, duration=100, pitch=58)])
        with self.assertRaises(SdkError) as occupied:
            generate_melody(json.dumps(core).encode(), self.request, CAP)
        self.assertEqual(occupied.exception.diagnostic.code, "SDK.UNSUPPORTED_FORMAT")
        clips[0]["notes"][0]["enabled"] = False
        with self.assertRaises(SdkError) as disabled:
            generate_melody(json.dumps(core).encode(), self.request, CAP)
        self.assertEqual(disabled.exception.diagnostic.code, "SDK.UNSUPPORTED_FORMAT")


if __name__ == "__main__":
    unittest.main()
