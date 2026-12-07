# SPDX-License-Identifier: MIT
"""Check source-clock projection of the two-bar Phrase audition."""

from io import BytesIO
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from zipfile import ZipFile

from ostf_sdk import OstfpLimits, package_score


class PhraseAuditionTests(unittest.TestCase):
    directory = Path(__file__).resolve().parent
    preview = directory / "preview-generated-phrase.py"

    def test_project_both_pitched_parts_to_48_khz(self):
        completed = subprocess.check_output([sys.executable, self.directory / "offline-phrase-sequence.py"], timeout=12)
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / "phrase.ostf"
            source.write_bytes(completed)
            program = Path(directory) / "phrase.json"
            result = subprocess.check_output([sys.executable, self.preview, source, program], timeout=12)
            self.assertEqual(json.loads(result), {"tracks": {"lead": 8, "bass": 6}, "frames": 205714, "eventCount": 28})
            payload = json.loads(program.read_bytes())
            self.assertEqual(payload["sampleRateHz"], 48000)
            self.assertEqual(payload["frames"], 205714)
            events = payload["events"]
            self.assertEqual([event["frame"] for event in events if event.get("linearGain") == .25],
                             [0, 25714, 51429, 77143, 102857, 128571, 154286, 180000])
            self.assertEqual([event["frame"] for event in events if event.get("linearGain") == .2],
                             [0, 51429, 77143, 102857, 154286, 180000])
            self.assertEqual(events[-1]["frame"], 205714 - 2400)

    def test_an_empty_score_does_not_write_a_program(self):
        with tempfile.TemporaryDirectory() as directory:
            program = Path(directory) / "phrase.json"
            source = self.directory / "phrase-two-bars.ostf"
            result = subprocess.run([sys.executable, self.preview, source, program], capture_output=True, timeout=12)
            self.assertEqual(result.returncode, 1)
            self.assertIn(b"Expected notes on the lead track", result.stderr)
            self.assertFalse(program.exists())

    def test_ostfp_audition_uses_the_manifest_score_and_checks_its_digest(self):
        score = subprocess.check_output([sys.executable, self.directory / "offline-phrase-sequence.py"], timeout=12)
        limits = OstfpLimits(max_archive_bytes=65536, max_expanded_bytes=65536, max_members=8)
        package = package_score(score, limits, "audition-test", "Audition")
        score_path = "scores/reviewed.ostf"
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            source = root / "phrase.ostf"
            project = root / "phrase.ostfp"
            source.write_bytes(score)
            with ZipFile(BytesIO(package.original.copy_bytes())) as old, ZipFile(project, "w") as new:
                for member in old.namelist():
                    content = old.read(member)
                    if member == "manifest.json":
                        manifest = json.loads(content)
                        manifest["score"]["path"] = score_path
                        content = json.dumps(manifest).encode("utf-8")
                    new.writestr(score_path if member == package.score_path else member, content)
            original = project.read_bytes()
            standalone = root / "standalone.json"
            from_project = root / "project.json"
            flags = ("--start-bar", "2", "--bars", "1", "--part", "bass")
            result = subprocess.check_output([sys.executable, self.preview, source, standalone, *flags], timeout=12)
            project_result = subprocess.check_output([sys.executable, self.preview, project, from_project, *flags], timeout=12)
            self.assertEqual(project_result, result)
            self.assertEqual(from_project.read_bytes(), standalone.read_bytes())
            self.assertEqual(project.read_bytes(), original)

            damaged = root / "damaged.ostfp"
            with ZipFile(project) as old, ZipFile(damaged, "w") as new:
                for member in old.infolist():
                    content = old.read(member)
                    new.writestr(member, content + b" " if member.filename == score_path else content)
            absent = root / "damaged.json"
            refused = subprocess.run([sys.executable, self.preview, damaged, absent, *flags], capture_output=True, timeout=12)
            self.assertEqual(refused.returncode, 1)
            self.assertIn(b"SHA", refused.stderr)
            self.assertFalse(absent.exists())

    def test_saved_note_velocity_scales_gain_without_changing_events(self):
        core = json.loads(subprocess.check_output([sys.executable, self.directory / "offline-phrase-sequence.py"], timeout=12))
        tracks = {track["id"]: track for track in core["tracks"]}
        lead = tracks["lead"]["clips"][0]["notes"]
        lead[0]["velocity"], lead[1]["velocity"] = 64, 127
        lead[2].pop("velocity", None)
        tracks["drums"]["clips"][0]["notes"][0]["velocity"] = 1
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / "phrase.ostf"
            source.write_text(json.dumps(core), encoding="utf-8")
            baseline, scaled = (Path(directory) / name for name in ("baseline.json", "scaled.json"))
            command = [sys.executable, self.preview, source]
            default_receipt = json.loads(subprocess.check_output([*command, baseline, "--drum-cues"], timeout=12))
            receipt = json.loads(subprocess.check_output([*command, scaled, "--drum-cues", "--note-velocity"], timeout=12))
            self.assertEqual(receipt, {**default_receipt, "noteVelocity": True})
            original, actual = (json.loads(path.read_bytes()) for path in (baseline, scaled))
            first_drum = default_receipt["tracks"]["lead"] + default_receipt["tracks"]["bass"] + 1
            expected_gains = {1: .25 * (64 / 127), first_drum: .12 * (1 / 127)}
            for event in original["events"]:
                if event["kind"] == "note-on" and event["noteId"] in expected_gains:
                    event["linearGain"] = expected_gains[event["noteId"]]
            self.assertEqual(actual, original)

    def test_selected_parts_ignore_absent_unselected_tracks(self):
        core = json.loads(subprocess.check_output([sys.executable, self.directory / "offline-phrase-sequence.py"], timeout=12))
        core["tracks"] = [track for track in core["tracks"] if track["id"] != "lead"]
        del core["song"]["primaryMelodyTrackId"]
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / "phrase.ostf"
            source.write_text(json.dumps(core), encoding="utf-8")
            program = Path(directory) / "parts.json"
            command = [sys.executable, self.preview, source, program]
            receipt = json.loads(subprocess.check_output([*command, "--part", "drums", "--part", "bass"], timeout=12))
            self.assertEqual(set(receipt["tracks"]), {"bass", "drums"})
            self.assertEqual(receipt["eventCount"], sum(receipt["tracks"].values()) * 2)
            gains = {event["linearGain"] for event in json.loads(program.read_bytes())["events"] if event["kind"] == "note-on"}
            self.assertEqual(gains, {.2, .12, .08, .04})
            missing_program = Path(directory) / "missing.json"
            missing = subprocess.run([sys.executable, self.preview, source, missing_program, "--part", "lead"],
                                     capture_output=True, timeout=12)
            self.assertEqual(missing.returncode, 1)
            self.assertIn(b"Track or Clip does not resolve", missing.stderr)
            self.assertFalse(missing_program.exists())

    def test_custom_track_and_slot_ids_keep_the_audition_program(self):
        original = subprocess.check_output([sys.executable, self.directory / "offline-phrase-sequence.py"], timeout=12)
        core = json.loads(original)
        track_ids = {"lead": "voice", "bass": "upright", "drums": "percussion"}
        slot_ids = {"bd": "room-kick", "sd": "room-snare", "hh": "room-hat"}
        core["song"]["primaryMelodyTrackId"] = "voice"
        for track in core["tracks"]:
            track["id"] = track_ids[track["id"]]
            for clip in track["clips"]:
                for note in clip["notes"]:
                    if "soundSlotId" in note:
                        note["soundSlotId"] = slot_ids[note["soundSlotId"]]
        for slot in core["soundSlots"]:
            slot["id"] = slot_ids[slot["id"]]
        for kit in core["drumKits"]:
            kit["soundSlotIds"] = [slot_ids[slot] for slot in kit["soundSlotIds"]]

        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            baseline, mapped = root / "baseline.ostf", root / "mapped.ostf"
            baseline.write_bytes(original)
            mapped.write_text(json.dumps(core), encoding="utf-8")
            voice_program, mapped_program = root / "baseline.json", root / "mapped.json"
            preview = [sys.executable, self.preview]
            flags = ["--drum-cues", "--lead-track", "voice", "--bass-track", "upright", "--drum-track", "percussion",
                     "--kick-slot", "room-kick", "--snare-slot", "room-snare", "--hat-slot", "room-hat"]
            before = json.loads(subprocess.check_output([*preview, baseline, voice_program, "--drum-cues"], timeout=12))
            after = json.loads(subprocess.check_output([*preview, mapped, mapped_program, *flags], timeout=12))
            self.assertEqual(after, {**before, "tracks": {track_ids[key]: value for key, value in before["tracks"].items()}})
            self.assertEqual(mapped_program.read_bytes(), voice_program.read_bytes())
            invalid = root / "invalid.json"
            for override, error in (
                (["--hat-slot", "missing"], b"using room-kick, room-snare or missing"),
                (["--bass-track", "voice"], b"distinct Track IDs"),
            ):
                result = subprocess.run([*preview, mapped, invalid, *flags, *override], capture_output=True, timeout=12)
                self.assertEqual(result.returncode, 1)
                self.assertIn(error, result.stderr)
                self.assertFalse(invalid.exists())

    def test_short_note_fits_the_shared_envelope_inside_its_frames(self):
        core = json.loads(subprocess.check_output([sys.executable, self.directory / "offline-phrase-sequence.py"], timeout=12))
        lead = next(track for track in core["tracks"] if track["id"] == "lead")
        lead["clips"][0]["notes"][0]["duration"] = 1
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / "phrase.ostf"
            source.write_text(json.dumps(core), encoding="utf-8")
            program = Path(directory) / "short.json"
            result = subprocess.check_output([sys.executable, self.preview, source, program, "--part", "lead"], timeout=12)
            rendered = json.loads(program.read_bytes())
            self.assertEqual((rendered["attackFrames"], rendered["releaseFrames"]), (27, 27))
            self.assertEqual((json.loads(result)["attackFrames"], json.loads(result)["releaseFrames"]), (27, 27))
            self.assertEqual([(event["kind"], event["frame"]) for event in rendered["events"][:2]],
                             [("note-on", 0), ("note-off", 27)])

            core["ppq"] = 960000
            source.write_text(json.dumps(core), encoding="utf-8")
            too_short = Path(directory) / "too-short.json"
            rejected = subprocess.run([sys.executable, self.preview, source, too_short, "--part", "lead"],
                                      capture_output=True, timeout=12)
            self.assertEqual(rejected.returncode, 1)
            self.assertIn(b"occupies fewer than three audition frames", rejected.stderr)
            self.assertFalse(too_short.exists())

    def test_fixed_three_four_keeps_display_numbers_out_of_the_sample_clock(self):
        completed = subprocess.check_output([
            sys.executable, self.directory / "offline-phrase-sequence.py", self.directory / "phrase-two-bars-waltz.ostf",
        ], timeout=12)
        self.assertEqual(json.loads(completed)["timeline"]["barOrigin"], 1)
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / "waltz.ostf"
            source.write_bytes(completed)
            program = Path(directory) / "waltz.json"
            result = subprocess.check_output([sys.executable, self.preview, source, program], timeout=12)
            self.assertEqual(json.loads(result), {"tracks": {"lead": 6, "bass": 4}, "frames": 154286, "eventCount": 20})
            events = json.loads(program.read_bytes())["events"]
            self.assertEqual([event["frame"] for event in events if event.get("linearGain") == .25],
                             [0, 25714, 51429, 77143, 102857, 128571])
            self.assertEqual([event["frame"] for event in events if event.get("linearGain") == .2],
                             [0, 51429, 77143, 128571])
            self.assertEqual(events[-1]["frame"], 154286 - 2400)

            cues = Path(directory) / "waltz-cues.json"
            result = subprocess.check_output([sys.executable, self.preview, source, cues, "--drum-cues"], timeout=12)
            self.assertEqual(json.loads(result), {
                "tracks": {"lead": 6, "bass": 4, "drums": 18}, "frames": 154286, "eventCount": 56,
            })
            cue_events = json.loads(cues.read_bytes())["events"]
            self.assertEqual([event for event in cue_events if event["noteId"] <= 10], events)
            for frequency, expected in (
                (55, [0, 51429, 77143, 128571]),
                (180, [25714, 102857]),
                (1600, [0, 12857, 25714, 38571, 51429, 64286, 77143, 90000, 102857, 115714, 128571, 141429]),
            ):
                self.assertEqual([event["frame"] for event in cue_events if event.get("frequencyHz") == frequency],
                                 expected)

            unrecognized = json.loads(completed)
            unrecognized["soundSlots"].append({"id": "ride", "name": "Ride", "role": "ride"})
            unrecognized["drumKits"][0]["soundSlotIds"].append("ride")
            unrecognized["tracks"][2]["clips"][0]["notes"][0]["soundSlotId"] = "ride"
            source.write_text(json.dumps(unrecognized), encoding="utf-8")
            invalid = Path(directory) / "unrecognized.json"
            result = subprocess.run([sys.executable, self.preview, source, invalid, "--drum-cues"],
                                    capture_output=True, timeout=12)
            self.assertEqual(result.returncode, 1)
            self.assertIn(b"using bd, sd or hh", result.stderr)
            self.assertFalse(invalid.exists())

    def test_fixed_six_eight_uses_two_dotted_quarter_beats_per_bar(self):
        completed = subprocess.check_output([
            sys.executable, self.directory / "offline-phrase-sequence.py", self.directory / "phrase-two-bars-six-eight.ostf",
        ], timeout=12)
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / "six-eight.ostf"
            source.write_bytes(completed)
            program = Path(directory) / "six-eight.json"
            result = subprocess.check_output([sys.executable, self.preview, source, program, "--drum-cues"], timeout=12)
            self.assertEqual(json.loads(result), {
                "tracks": {"lead": 4, "bass": 4, "drums": 16}, "frames": 144000, "eventCount": 48,
            })
            events = json.loads(program.read_bytes())["events"]
            for gain in (.25, .2):
                self.assertEqual([event["frame"] for event in events if event.get("linearGain") == gain],
                                 [0, 36000, 72000, 108000])
            for frequency, expected in ((55, [0, 72000]), (180, [36000, 108000]), (1600, list(range(0, 144000, 12000)))):
                self.assertEqual([event["frame"] for event in events if event.get("frequencyHz") == frequency], expected)

    def test_audition_four_composed_bars(self):
        composition = subprocess.check_output([
            sys.executable, self.directory / "compose-offline.py", "--seed", "4", "--ending", "plagal",
        ], timeout=12)
        with tempfile.TemporaryDirectory() as directory:
            score = Path(directory) / "composed.ostf"
            score.write_bytes(composition)
            program = Path(directory) / "composed.json"
            result = subprocess.check_output([
                sys.executable, self.preview, score, program, "--bars", "4", "--drum-cues",
            ], timeout=12)
            self.assertEqual(json.loads(result), {
                "tracks": {"lead": 12, "bass": 8, "drums": 36}, "frames": 308571, "eventCount": 112,
            })
            events = json.loads(program.read_bytes())["events"]
            lead = [event for event in events if event.get("linearGain") == .25]
            self.assertEqual([event["frame"] for event in lead[::3]], [0, 77143, 154286, 231429])
            invalid = Path(directory) / "invalid.json"
            result = subprocess.run([sys.executable, self.preview, score, invalid, "--bars", "0"],
                                    capture_output=True, timeout=12)
            self.assertEqual(result.returncode, 1)
            self.assertIn(b"bar count must be positive", result.stderr)
            self.assertFalse(invalid.exists())
            result = subprocess.run([sys.executable, self.preview, score, invalid, "--start-bar", "0"],
                                    capture_output=True, timeout=12)
            self.assertEqual(result.returncode, 1)
            self.assertIn(b"start bar must be positive", result.stderr)
            self.assertFalse(invalid.exists())

    def test_audition_four_composed_six_eight_bars(self):
        composition = subprocess.check_output([
            sys.executable, self.directory / "compose-offline.py", self.directory / "composition-four-bars-six-eight.ostf",
            "--seed", "4", "--ending", "plagal",
        ], timeout=12)
        with tempfile.TemporaryDirectory() as directory:
            score = Path(directory) / "composed.ostf"
            score.write_bytes(composition)
            program = Path(directory) / "composed.json"
            result = subprocess.check_output([
                sys.executable, self.preview, score, program, "--bars", "4", "--drum-cues",
            ], timeout=12)
            self.assertEqual(json.loads(result), {
                "tracks": {"lead": 8, "bass": 8, "drums": 32}, "frames": 288000, "eventCount": 96,
            })
            events = json.loads(program.read_bytes())["events"]
            self.assertEqual([event["frame"] for event in events if event.get("linearGain") == .25],
                             list(range(0, 288000, 36000)))
            self.assertEqual([event["frame"] for event in events if event.get("frequencyHz") == 55],
                             [0, 72000, 144000, 216000])

    def test_second_bar_rebases_the_fractional_frame_clock_and_rejects_crossing_notes(self):
        composition = subprocess.check_output([sys.executable, self.directory / "compose-offline.py"], timeout=12)
        with tempfile.TemporaryDirectory() as directory:
            score = Path(directory) / "source.ostf"
            score.write_bytes(composition)
            program = Path(directory) / "second-bar.json"
            args = [sys.executable, self.preview, score, program, "--start-bar", "2", "--bars", "1", "--drum-cues"]
            result = subprocess.check_output(args, timeout=12)
            self.assertEqual(json.loads(result), {
                "tracks": {"lead": 3, "bass": 2, "drums": 9}, "frames": 77143, "eventCount": 28,
            })
            events = json.loads(program.read_bytes())["events"]
            self.assertEqual([event["frame"] for event in events if event.get("linearGain") == .25], [0, 25714, 51429])
            self.assertEqual(score.read_bytes(), composition)

            crossing = json.loads(composition)
            lead = next(track for track in crossing["tracks"] if track["id"] == "lead")
            clip = lead["clips"][0]
            last = clip["notes"][-1]
            last["duration"] = clip["duration"] - last["start"] + 1
            score.write_text(json.dumps(crossing), encoding="utf-8")
            target = Path(directory) / "rejected.json"
            args[3] = target
            result = subprocess.run(args, capture_output=True, timeout=12)
            self.assertEqual(result.returncode, 1)
            self.assertIn(b"crosses an audition boundary", result.stderr)
            self.assertFalse(target.exists())

    def test_excerpt_integrates_a_tempo_change_after_its_start(self):
        composition = subprocess.check_output([
            sys.executable, self.directory / "compose-offline.py", self.directory / "composition-four-bars-six-eight.ostf",
        ], timeout=12)
        source = json.loads(composition)
        source["timeline"]["tempoChanges"].append({"at": 1800, "bpm": 90})
        with tempfile.TemporaryDirectory() as directory:
            score = Path(directory) / "changing.ostf"
            score.write_text(json.dumps(source), encoding="utf-8")
            program = Path(directory) / "changing.json"
            result = subprocess.check_output([
                sys.executable, self.preview, score, program, "--start-bar", "2", "--bars", "1",
            ], timeout=12)
            self.assertEqual(json.loads(result), {"tracks": {"lead": 2, "bass": 2}, "frames": 90000, "eventCount": 8})
            events = json.loads(program.read_bytes())["events"]
            self.assertEqual([event["frame"] for event in events if event.get("linearGain") == .25], [0, 42000])
            clock_program = Path(directory) / "changing-clock.json"
            summary = json.loads(subprocess.check_output([
                sys.executable, self.preview, score, clock_program, "--start-bar", "2", "--bars", "1",
                "--include-score-clock",
            ], timeout=12))
            self.assertEqual(clock_program.read_bytes(), program.read_bytes())
            self.assertEqual(summary["scoreClock"], {
                "ppq": 480, "ticksPerBar": 1440, "sampleRateHz": 48000, "boundaries": [
                    {"sourceTick": 1440, "frameNumerator": "0", "frameDenominator": "1", "sampleFrame": 0},
                    {"sourceTick": 1800, "frameNumerator": "18000", "frameDenominator": "1", "sampleFrame": 18000},
                    {"sourceTick": 2880, "frameNumerator": "90000", "frameDenominator": "1", "sampleFrame": 90000},
                ],
            })
            source["timeline"]["tempoChanges"].append({"at": 1801, "bpm": 120})
            score.write_text(json.dumps(source), encoding="utf-8")
            fractional_program = Path(directory) / "fractional.json"
            fractional = json.loads(subprocess.check_output([
                sys.executable, self.preview, score, fractional_program, "--start-bar", "2", "--bars", "1",
                "--include-score-clock",
            ], timeout=12))
            self.assertEqual(fractional["scoreClock"]["boundaries"][2:], [
                {"sourceTick": 1801, "frameNumerator": "54200", "frameDenominator": "3", "sampleFrame": 18067},
                {"sourceTick": 2880, "frameNumerator": "216050", "frameDenominator": "3", "sampleFrame": 72017},
            ])
            self.assertEqual(fractional["frames"], 72017)

    def test_numbered_bars_follow_meter_changes_on_bar_boundaries(self):
        source = json.loads(subprocess.check_output([
            sys.executable, self.directory / "compose-offline.py", self.directory / "composition-four-bars-six-eight.ostf",
        ], timeout=30))
        timeline = source["timeline"]
        timeline["barOrigin"] = 12
        timeline["meterChanges"].append({"at": 1440, "numerator": 4, "denominator": 4})
        for track in source["tracks"]:
            del track["clips"][2:]
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            score = root / "mixed.ostf"
            score.write_text(json.dumps(source), encoding="utf-8")
            for name, flags, ticks in (
                ("crossing", ("--start-bar", "1", "--bars", "2"), (0, 3360)),
                ("displayed", ("--display-bar", "13", "--bars", "1"), (1440, 3360)),
            ):
                program = root / f"{name}.json"
                explicit = root / f"{name}-ticks.json"
                result = json.loads(subprocess.check_output([
                    sys.executable, self.preview, score, program, *flags, "--include-score-clock",
                ], timeout=30))
                clock = result["scoreClock"]
                self.assertNotIn("ticksPerBar", clock)
                self.assertEqual([point["sourceTick"] for point in clock["boundaries"]], list(ticks))
                meter_frame = 72000 if name == "crossing" else 0
                self.assertEqual(clock["meterChanges"], [{
                    "sourceTick": 1440, "sampleFrame": meter_frame, "frameNumerator": str(meter_frame),
                    "frameDenominator": "1", "numerator": 4, "denominator": 4,
                }])
                subprocess.check_call([sys.executable, self.preview, score, explicit, "--source-ticks", *map(str, ticks)],
                                      stdout=subprocess.DEVNULL, timeout=30)
                self.assertEqual(program.read_bytes(), explicit.read_bytes())
            timeline["meterChanges"][1]["at"] = 1439
            score.write_text(json.dumps(source), encoding="utf-8")
            refused = root / "ambiguous.json"
            result = subprocess.run([sys.executable, self.preview, score, refused, "--start-bar", "2", "--bars", "1"],
                                    capture_output=True, timeout=30)
            self.assertEqual(result.returncode, 1)
            self.assertIn(b"meter changes must fall on increasing bar boundaries", result.stderr.lower())
            self.assertFalse(refused.exists())

    def test_display_bar_resolves_against_the_saved_origin(self):
        source = json.loads(subprocess.check_output([
            sys.executable, self.directory / "compose-offline.py", self.directory / "composition-four-bars-six-eight.ostf",
        ], timeout=12))
        with tempfile.TemporaryDirectory() as directory:
            score = Path(directory) / "numbered.ostf"
            display = Path(directory) / "display.json"
            ordinal = Path(directory) / "ordinal.json"
            for origin, label, start in ((0, 0, 1), (10.0, 11, 2)):
                with self.subTest(origin=origin):
                    source["timeline"]["barOrigin"] = origin
                    score.write_text(json.dumps(source), encoding="utf-8")
                    result = subprocess.check_output([sys.executable, self.preview, score, display,
                                                      "--display-bar", str(label), "--bars", "1"], timeout=12)
                    summary = json.loads(result)
                    self.assertEqual((summary["displayBar"], summary["startBar"]), (label, start))
                    subprocess.run([sys.executable, self.preview, score, ordinal, "--start-bar", str(start), "--bars", "1"],
                                   check=True, capture_output=True, timeout=12)
                    self.assertEqual(display.read_bytes(), ordinal.read_bytes())
                    display.unlink()
                    ordinal.unlink()

            result = subprocess.run([sys.executable, self.preview, score, display, "--display-bar", "9", "--bars", "1"],
                                    capture_output=True, timeout=12)
            self.assertEqual(result.returncode, 1)
            self.assertIn(b"at or after timeline.barOrigin", result.stderr)
            self.assertFalse(display.exists())
            del source["timeline"]["barOrigin"]
            score.write_text(json.dumps(source), encoding="utf-8")
            result = subprocess.run([sys.executable, self.preview, score, display, "--display-bar", "11", "--bars", "1"],
                                    capture_output=True, timeout=12)
            self.assertEqual(result.returncode, 1)
            self.assertIn(b"requires an explicit nonnegative timeline.barOrigin", result.stderr)
            self.assertFalse(display.exists())


if __name__ == "__main__":
    unittest.main()
