# SPDX-License-Identifier: MIT
"""Check the two-bar composition example with both SDKs."""

from hashlib import sha256
from io import BytesIO
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from zipfile import ZipFile


def prepare_composition_project(fixture, path, score):
    with ZipFile(fixture) as original, ZipFile(path, "w") as prepared:
        manifest = json.loads(original.read("manifest.json"))
        production = json.loads(original.read("production.json"))
        digest = sha256(score).hexdigest()
        production["score"]["sha256"] = digest
        production_bytes = json.dumps(production).encode()
        manifest["score"]["sha256"] = digest
        manifest["documents"][0]["sha256"] = sha256(production_bytes).hexdigest()
        changes = {"manifest.json": json.dumps(manifest).encode(), "production.json": production_bytes,
                   manifest["score"]["path"]: score}
        for entry in original.infolist():
            prepared.writestr(entry, changes[entry.filename] if entry.filename in changes else original.read(entry))


class PhraseSequenceTests(unittest.TestCase):
    directory = Path(__file__).resolve().parent
    source = directory / "phrase-two-bars.ostf"
    def setUp(self):
        self.environment = os.environ.copy()
        self.commands = self.commands_for("offline-phrase-sequence")

    def commands_for(self, example):
        installed = self.environment.get("OSTF_TEST_INSTALLED_PYTHON")
        javascript = [self.environment.get("OSTF_TEST_NODE", "node"), self.directory / f"{example}.mjs"]
        script = self.directory / f"{example}.py"
        if installed:
            self.environment.pop("NODE_OPTIONS", None)
            bootstrap = (
                "import runpy, sys; script, target = sys.argv[1:3]; "
                "sys.argv = [script, *sys.argv[3:]]; sys.path.insert(0, target); "
                "runpy.run_path(script, run_name='__main__')"
            )
            python = [sys.executable, "-I", "-c", bootstrap, script, installed]
        else:
            python = [sys.executable, script]
        return javascript, python

    def test_both_sdks_write_the_same_two_bars(self):
        waltz = self.directory / "phrase-two-bars-waltz.ostf"
        six_eight = self.directory / "phrase-two-bars-six-eight.ostf"
        for score, arguments, ticks, counts in (
            (self.source, [], 1920, (4, 3, 12)),
            (waltz, [waltz], 1440, (3, 2, 9)),
            (six_eight, [six_eight], 1440, (2, 2, 8)),
        ):
            with self.subTest(score=score.name):
                outputs = [subprocess.check_output([*command, *arguments], env=self.environment, timeout=12)
                           for command in self.commands]
                self.assertEqual(*outputs)
                source = json.loads(score.read_bytes())
                result = json.loads(outputs[0])
                for track, count, offset in zip(result["tracks"], counts, (240, 480, 0), strict=True):
                    for clip, bar_start, local in zip(track["clips"], (0, ticks), (0, offset), strict=True):
                        self.assertEqual(len(clip["notes"]), count)
                        self.assertEqual(clip["notes"][0]["start"], local)
                        for note in clip["notes"]:
                            start = clip["start"] + note["start"]
                            self.assertGreaterEqual(start, bar_start)
                            self.assertLessEqual(start + note["duration"], bar_start + ticks)
                        clip["notes"] = []
                self.assertEqual(result, source)

    def test_unavailable_second_bar_emits_no_intermediate_score(self):
        source = json.loads(self.source.read_bytes())
        source["tracks"][2]["clips"][1]["enabled"] = False
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "disabled.ostf"
            original = json.dumps(source).encode()
            path.write_bytes(original)
            for command in self.commands:
                with self.subTest(executable=command[0]):
                    result = subprocess.run([*command, path], env=self.environment, capture_output=True, timeout=12)
                    self.assertNotEqual(result.returncode, 0)
                    self.assertEqual(result.stdout, b"")
                    self.assertIn(b"enabled empty Clip", result.stderr)
                    self.assertEqual(path.read_bytes(), original)

    def test_both_sdks_save_the_same_phrase_project_with_routing(self):
        fixture = self.directory / "phrase-routing-waltz.ostfp"
        original = fixture.read_bytes()
        with ZipFile(fixture) as archive:
            settings = archive.read("settings.txt")
            original_production = json.loads(archive.read("production.json"))
        commands = self.commands_for("offline-phrase")
        with tempfile.TemporaryDirectory() as directory:
            outputs = [Path(directory) / name for name in ("javascript.ostfp", "python.ostfp")]
            for command, output in zip(commands, outputs, strict=True):
                args = [*command, "--waltz", "--existing-project", "--output-project", output]
                subprocess.run(args, env=self.environment, capture_output=True, check=True, timeout=12)
                published = output.read_bytes()
                duplicate = subprocess.run(args, env=self.environment, capture_output=True, timeout=12)
                self.assertNotEqual(duplicate.returncode, 0)
                self.assertEqual(output.read_bytes(), published)
            self.assertEqual(outputs[0].read_bytes(), outputs[1].read_bytes())
            with ZipFile(outputs[0]) as archive:
                manifest = json.loads(archive.read("manifest.json"))
                score = archive.read(manifest["score"]["path"])
                digest = sha256(score).hexdigest()
                self.assertEqual(manifest["score"]["sha256"], digest)
                production = json.loads(archive.read("production.json"))
                original_production["score"]["sha256"] = digest
                self.assertEqual(production, original_production)
                self.assertEqual(archive.read("settings.txt"), settings)
            self.assertEqual(fixture.read_bytes(), original)

    def test_four_bar_composition_reopens_ostfp_and_preserves_routing(self):
        fixture = self.directory / "phrase-routing-waltz.ostfp"
        core = (self.directory / "composition-four-bars.ostf").read_bytes()
        fixture_bytes = fixture.read_bytes()
        options = ["--seed", "4", "--ending", "plagal"]
        commands = self.commands_for("compose-offline")
        standalone = subprocess.check_output([*commands[0], *options], env=self.environment, timeout=30)

        with tempfile.TemporaryDirectory() as folder:
            directory = Path(folder)
            source = directory / "composition.OSTFP"
            prepare_composition_project(fixture, source, core)
            original_bytes = source.read_bytes()
            outputs = [subprocess.check_output([*command, source, *options], env=self.environment, timeout=30)
                       for command in commands]
            self.assertEqual(*outputs)
            output = directory / "generated.ostfp"
            for command, expected, destination in zip(commands, outputs,
                                                       (output, directory / "python.ostfp"), strict=True):
                saved = subprocess.run([*command, source, *options, "--output", destination],
                                       env=self.environment, capture_output=True, check=True, timeout=30)
                self.assertEqual(saved.stdout, b"")
                self.assertEqual(destination.read_bytes(), expected)
                refused = subprocess.run([*command, source, *options, "--output", destination],
                                         env=self.environment, capture_output=True, timeout=30)
                self.assertNotEqual(refused.returncode, 0)
                self.assertEqual(destination.read_bytes(), expected)
            with ZipFile(source) as original, ZipFile(output) as generated:
                manifest = json.loads(generated.read("manifest.json"))
                original_manifest = json.loads(original.read("manifest.json"))
                score = generated.read(manifest["score"]["path"])
                self.assertEqual(score, standalone)
                digest = sha256(score).hexdigest()
                self.assertEqual(manifest["score"]["sha256"], digest)
                production = json.loads(original.read("production.json"))
                production["score"]["sha256"] = digest
                production_bytes = generated.read("production.json")
                self.assertEqual(json.loads(production_bytes), production)
                self.assertEqual(manifest["documents"][0]["sha256"], sha256(production_bytes).hexdigest())
                for field in ("assets", "bindings", "projectId"):
                    self.assertEqual(manifest[field], original_manifest[field])
                self.assertEqual(generated.read("settings.txt"), original.read("settings.txt"))
            self.assertEqual(source.read_bytes(), original_bytes)

            disabled = json.loads(core)
            disabled["tracks"][2]["clips"][-1]["enabled"] = False
            rejected = directory / "disabled.ostfp"
            prepare_composition_project(fixture, rejected, json.dumps(disabled).encode())
            rejected_bytes = rejected.read_bytes()
            missing = directory / "failed.ostfp"
            for command in commands:
                result = subprocess.run([*command, rejected, "--output", missing], env=self.environment,
                                        timeout=30, capture_output=True)
                self.assertNotEqual(result.returncode, 0)
                self.assertEqual(result.stdout, b"")
                self.assertFalse(missing.exists())
                self.assertEqual(rejected.read_bytes(), rejected_bytes)
        self.assertEqual(fixture.read_bytes(), fixture_bytes)

    def test_both_sdks_arrange_four_generated_chords(self):
        for arguments, labels, roots in (
            ([], ["C", "F", "G", "C"], [60, 65, 67, 60]),
            (["--seed", "4", "--ending", "plagal"], ["C", "Dm", "F", "C"], [60, 62, 65, 60]),
            (["--key", "Db", "--ending", "plagal"], ["Db", "Bbm", "Gb", "Db"], [61, 70, 66, 61]),
            (["--key", "E", "--mode", "minor", "--ending", "plagal"], ["Em", "C", "Am", "Em"], [64, 60, 69, 64]),
            (["--mode", "minor", "--ending", "plagal"], ["Am", "F", "Dm", "Am"], [69, 65, 62, 69]),
        ):
            with self.subTest(arguments=arguments):
                outputs = [subprocess.check_output([*command, *arguments], env=self.environment, timeout=12)
                           for command in self.commands_for("compose-offline")]
                self.assertEqual(*outputs)
                score = json.loads(outputs[0])
                self.assertEqual(score["timeline"]["barOrigin"], 1)
                self.assertEqual([chord["label"] for chord in score["harmony"]["chords"]], labels)
                self.assertEqual([chord["start"] for chord in score["harmony"]["chords"]], [0, 1440, 2880, 4320])
                tracks = {track["id"]: track["clips"] for track in score["tracks"]}
                self.assertEqual([clip["notes"][0]["pitch"] for clip in tracks["lead"]], roots)
                self.assertEqual([clip["notes"][0]["pitch"] for clip in tracks["bass"]], [root - 24 for root in roots])
                self.assertEqual([[len(clip["notes"]) for clip in track] for track in tracks.values()],
                                 [[3] * 4, [2] * 4, [9] * 4])

    def test_harmonic_minor_changes_the_lead_pitch_on_the_dominant(self):
        scores = {}
        for mode in ("minor", "harmonic-minor"):
            outputs = [subprocess.check_output([*command, "--mode", mode], env=self.environment, timeout=12)
                       for command in self.commands_for("compose-offline")]
            self.assertEqual(*outputs)
            scores[mode] = json.loads(outputs[0])
        natural, harmonic = scores["minor"], scores["harmonic-minor"]
        self.assertEqual([chord["label"] for chord in natural["harmony"]["chords"]], ["Am", "Dm", "Em", "Am"])
        self.assertEqual([chord["label"] for chord in harmonic["harmony"]["chords"]], ["Am", "Dm", "E", "Am"])
        self.assertEqual(natural["timeline"], harmonic["timeline"])
        natural_lead, *other_tracks = natural["tracks"]
        harmonic_lead = harmonic["tracks"][0]
        self.assertEqual(other_tracks, harmonic["tracks"][1:])
        self.assertEqual(natural_lead["clips"][2]["notes"][1]["pitch"], 67)
        self.assertEqual(harmonic_lead["clips"][2]["notes"][1]["pitch"], 68)
        natural_lead["clips"][2]["notes"][1]["pitch"] = 68
        self.assertEqual(natural_lead, harmonic_lead)

    def test_both_sdks_compose_four_six_eight_bars(self):
        source = self.directory / "composition-four-bars-six-eight.ostf"
        outputs = [subprocess.check_output([*command, source, "--seed", "4", "--ending", "plagal"],
                                           env=self.environment, timeout=12)
                   for command in self.commands_for("compose-offline")]
        self.assertEqual(*outputs)
        score = json.loads(outputs[0])
        self.assertEqual(score["timeline"], json.loads(source.read_bytes())["timeline"])
        chords = score["harmony"]["chords"]
        self.assertEqual([(chord["label"], chord["start"], chord["duration"]) for chord in chords],
                         [(label, index * 1440, 1440) for index, label in enumerate(("C", "Dm", "F", "C"))])
        lead, bass, drums = (track["clips"] for track in score["tracks"])
        for part, pitches in ((lead, (60, 62, 65, 60)), (bass, (36, 38, 41, 36))):
            for clip, root in zip(part, pitches, strict=True):
                self.assertEqual([(note["start"], note["duration"], note["pitch"]) for note in clip["notes"]],
                                 [(0, 720, root), (720, 720, root + 7)])
        for clip in drums:
            self.assertEqual([(note["start"], note["soundSlotId"]) for note in clip["notes"]],
                             [(0, "bd"), (0, "hh"), (240, "hh"), (480, "hh"),
                              (720, "sd"), (720, "hh"), (960, "hh"), (1200, "hh")])

    def test_compose_six_eight_after_four_four_in_core_and_ostfp(self):
        fixture = self.directory / "composition-mixed-meter.ostf"
        routing = self.directory / "phrase-routing-waltz.ostfp"
        original = fixture.read_bytes()
        commands = self.commands_for("compose-offline")
        arguments = ["--start-tick", "1920", "--seed", "4", "--ending", "plagal"]
        starts = (1920, 3360, 4800, 6240)
        with tempfile.TemporaryDirectory() as folder:
            project = Path(folder) / "mixed-meter.ostfp"
            prepare_composition_project(routing, project, original)
            original_project = project.read_bytes()
            results = [
                [subprocess.check_output([*command, path, *arguments], env=self.environment, timeout=30)
                 for command in commands]
                for path in (fixture, project)
            ]
            standalone, packaged = results
            self.assertEqual(*standalone)
            self.assertEqual(*packaged)
            lists = [json.loads(subprocess.check_output([*command, fixture, *arguments, "--list-clips"],
                                                         env=self.environment, timeout=30))
                     for command in commands]
            self.assertEqual(*lists)
            self.assertEqual([(bar["startTick"], bar["endTick"]) for bar in lists[0]["bars"]],
                             [(start, start + 1440) for start in starts])

            with ZipFile(project) as before, ZipFile(BytesIO(packaged[0])) as after:
                self.assertEqual(after.read("score.ostf"), standalone[0])
                self.assertEqual(after.read("settings.txt"), before.read("settings.txt"))
                manifest = json.loads(after.read("manifest.json"))
                production = json.loads(after.read("production.json"))
                self.assertEqual(manifest["score"]["sha256"], sha256(standalone[0]).hexdigest())
                self.assertEqual(production.pop("score")["sha256"], manifest["score"]["sha256"])
                self.assertEqual(manifest["documents"][0]["sha256"], sha256(after.read("production.json")).hexdigest())
                original_production = json.loads(before.read("production.json"))
                del original_production["score"]
                self.assertEqual(production, original_production)

            score = json.loads(standalone[0])
            chords = score["harmony"]["chords"]
            self.assertEqual([(chord["label"], chord["start"], chord["duration"]) for chord in chords[1:]],
                             [(label, start, 1440) for label, start in zip(("C", "Dm", "F", "C"), starts, strict=True)])
            del chords[1:]
            for track, count in zip(score["tracks"], (2, 2, 8), strict=True):
                for clip, start in zip(track["clips"][-4:], starts, strict=True):
                    self.assertEqual(clip["start"], start)
                    self.assertEqual(len(clip["notes"]), count)
                    self.assertEqual(clip["notes"][0]["start"], 0)
                    clip["notes"] = []
            self.assertEqual(score, json.loads(original))
            self.assertEqual(fixture.read_bytes(), original)
            self.assertEqual(project.read_bytes(), original_project)

    def test_failed_last_composed_bar_emits_no_intermediate_score(self):
        source = json.loads((self.directory / "composition-four-bars.ostf").read_bytes())
        source["tracks"][2]["clips"][-1]["enabled"] = False
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "disabled.ostf"
            original = json.dumps(source).encode()
            path.write_bytes(original)
            for command in self.commands_for("compose-offline"):
                with self.subTest(executable=command[0]):
                    result = subprocess.run([*command, path], env=self.environment, capture_output=True, timeout=12)
                    self.assertNotEqual(result.returncode, 0)
                    self.assertEqual(result.stdout, b"")
                    self.assertIn(b"enabled empty Clip", result.stderr)
                    self.assertEqual(path.read_bytes(), original)

    def test_compose_after_the_existing_intro(self):
        source = self.directory / "composition-with-intro.ostf"
        original = source.read_bytes()
        before = json.loads(original)
        commands = self.commands_for("compose-offline")
        outputs = [subprocess.check_output([*command, source, "--start-tick", "1440"],
                                           env=self.environment, timeout=12)
                   for command in commands]
        self.assertEqual(*outputs)
        after = json.loads(outputs[0])
        chords = after["harmony"]["chords"]
        self.assertEqual([(chord["label"], chord["start"]) for chord in chords[1:]],
                         [("C", 1440), ("F", 2880), ("G", 4320), ("C", 5760)])
        del chords[1:]
        for track, expected in zip(after["tracks"], (3, 2, 9), strict=True):
            for clip in track["clips"][-4:]:
                self.assertEqual(len(clip["notes"]), expected)
                clip["notes"] = []
        self.assertEqual(after, before)

        for command in commands:
            for start, diagnostic in (("0", b"already contains Harmony Chords"), ("1441", b"four complete bars")):
                with self.subTest(executable=command[0], start=start):
                    result = subprocess.run([*command, source, "--start-tick", start], env=self.environment,
                                            capture_output=True, timeout=12)
                    self.assertNotEqual(result.returncode, 0)
                    self.assertEqual(result.stdout, b"")
                    self.assertIn(diagnostic, result.stderr)
        self.assertEqual(source.read_bytes(), original)

    def test_compose_resolves_custom_clip_ids_and_refuses_ambiguous_targets(self):
        template = json.loads((self.directory / "composition-with-intro.ostf").read_bytes())
        for track in template["tracks"]:
            for clip in track["clips"][-4:]:
                clip["id"] = "custom-" + clip["id"]
        template["tracks"][0]["clips"][0]["id"] = "lead-1"
        first = template["tracks"][0]["clips"][1]
        first["start"] -= 120
        first["duration"] += 120
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "custom.ostf"
            original = json.dumps(template).encode()
            path.write_bytes(original)
            commands = [[*command, path, "--start-tick", "1440"] for command in self.commands_for("compose-offline")]
            outputs = [subprocess.check_output(command, env=self.environment, timeout=12) for command in commands]
            self.assertEqual(*outputs)
            result = json.loads(outputs[0])
            self.assertEqual(result["tracks"][0]["clips"][1]["notes"][0]["start"], 120)
            result["harmony"] = template["harmony"]
            for track in result["tracks"]:
                for clip in track["clips"][-4:]:
                    self.assertTrue(clip["notes"])
                    clip["notes"] = []
            self.assertEqual(result, template)
            self.assertEqual(path.read_bytes(), original)

            drums = template["tracks"][2]["clips"]
            drums.append({**drums[-1], "id": "second-drums-candidate"})
            ambiguous = json.dumps(template).encode()
            path.write_bytes(ambiguous)
            for command in commands:
                result = subprocess.run(command, env=self.environment, capture_output=True, timeout=12)
                self.assertNotEqual(result.returncode, 0)
                self.assertEqual(result.stdout, b"")
                self.assertIn(b"Expected exactly one enabled empty Clip", result.stderr)
                self.assertEqual(path.read_bytes(), ambiguous)

    def test_compose_uses_an_eligible_alternative_to_an_unavailable_preferred_clip(self):
        fixture = self.directory / "composition-with-intro.ostf"
        note = {"id": "saved-note", "start": 0, "duration": 120, "pitch": 67, "velocity": 80}
        commands = [[*command, "--start-tick", "1440"] for command in self.commands_for("compose-offline")]
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "alternative.ostf"
            output = Path(folder) / "refused.ostf"
            for changes in ({"enabled": False}, {"start": 0, "duration": 2880, "notes": [note]}):
                template = json.loads(fixture.read_bytes())
                clips = template["tracks"][0]["clips"]
                preferred = clips[1]
                alternate = preferred | {"id": "prepared-lead"}
                clips.append(alternate)
                preferred.update(changes)
                original = json.dumps(template).encode()
                path.write_bytes(original)
                result = [subprocess.check_output([*command, path], env=self.environment, timeout=30)
                          for command in commands]
                self.assertEqual(*result)
                composed = {clip["id"]: clip for clip in json.loads(result[0])["tracks"][0]["clips"]}
                self.assertEqual(composed["lead-1"], preferred)
                self.assertTrue(composed["prepared-lead"]["notes"])
                self.assertEqual(path.read_bytes(), original)

                clips.append(alternate | {"id": "another-prepared-lead"})
                ambiguous = json.dumps(template).encode()
                path.write_bytes(ambiguous)
                for command in commands:
                    refused = subprocess.run([*command, path, "--output", output], env=self.environment,
                                             capture_output=True, timeout=30)
                    self.assertNotEqual(refused.returncode, 0)
                    self.assertIn(b"Expected exactly one enabled empty Clip", refused.stderr)
                    self.assertEqual(refused.stdout, b"")
                    self.assertFalse(output.exists())
                    self.assertEqual(path.read_bytes(), ambiguous)

            template = json.loads(fixture.read_bytes())
            clips = template["tracks"][0]["clips"]
            clips.append(clips[1] | {"id": "prepared-lead"})
            clips[1]["notes"] = [note]
            original = json.dumps(template).encode()
            path.write_bytes(original)
            for command in commands:
                refused = subprocess.run([*command, path, "--output", output], env=self.environment,
                                         capture_output=True, timeout=30)
                self.assertNotEqual(refused.returncode, 0)
                self.assertIn(b"The target Track has a Note", refused.stderr)
                self.assertFalse(output.exists())
                self.assertEqual(path.read_bytes(), original)

    def test_compose_clip_map_resolves_ambiguity_and_applies_only_to_selected_clips(self):
        fixture = self.directory / "composition-four-bars.ostf"
        routing = self.directory / "phrase-routing-waltz.ostfp"
        core = json.loads(fixture.read_bytes())
        lead, bass, _ = (track["clips"] for track in core["tracks"])
        lead[0]["id"] = "lead-alternative-a"
        lead.append(lead[0] | {"id": "lead-alternative-b"})
        lead.append(lead[0] | {"id": "lead-disabled", "enabled": False})
        lead[0]["duration"] = 2880
        bass.append(bass[0] | {"id": "bass-alternative"})
        source = json.dumps(core).encode()
        commands = self.commands_for("compose-offline")
        with tempfile.TemporaryDirectory() as folder:
            directory = Path(folder)
            path = directory / "ambiguous.ostf"
            project = directory / "ambiguous.ostfp"
            clip_map = directory / "clips.json"
            path.write_bytes(source)
            prepare_composition_project(routing, project, source)
            original_project = project.read_bytes()
            listings = [json.loads(subprocess.check_output([*command, input_path, "--list-clips"],
                        env=self.environment, timeout=30)) for command in commands for input_path in (path, project)]
            for listing in listings:
                self.assertEqual(listing, listings[0])
            bars = listings[0]["bars"]
            self.assertEqual([(bar["bar"], bar["startTick"], bar["endTick"]) for bar in bars],
                             [(number, (number - 1) * 1440, number * 1440) for number in range(1, 5)])
            self.assertEqual(bars[0]["parts"]["lead"], {
                "trackId": "lead", "eligibleClipIds": ["lead-alternative-a", "lead-alternative-b"], "preferredClipId": None,
            })
            self.assertEqual(bars[1]["parts"]["lead"]["eligibleClipIds"], ["lead-alternative-a", "lead-2"])
            self.assertEqual(bars[0]["parts"]["bass"], {
                "trackId": "bass", "eligibleClipIds": ["bass-1", "bass-alternative"], "preferredClipId": "bass-1",
            })
            for command in commands:
                destination = directory / "unexpected.ostfp"
                refused = subprocess.run([*command, project, "--list-clips", "--output", destination],
                                         env=self.environment, capture_output=True, timeout=30)
                self.assertNotEqual(refused.returncode, 0)
                self.assertIn(b"--list-clips cannot be combined", refused.stderr)
                self.assertFalse(destination.exists())
            clip_map.write_text(json.dumps({"lead": ["lead-alternative-b", None, None, None],
                                            "bass": ["bass-alternative", None, None, None]}), encoding="utf-8")
            results = [subprocess.check_output([*command, path, "--clip-map", clip_map],
                                               env=self.environment, timeout=30) for command in commands]
            self.assertEqual(*results)
            generated = {clip["id"]: clip["notes"] for track in json.loads(results[0])["tracks"] for clip in track["clips"]}
            for id_ in ("lead-alternative-b", "bass-alternative", "lead-2", "drums-1"):
                self.assertTrue(generated[id_], id_)
            for id_ in ("lead-alternative-a", "bass-1"):
                self.assertEqual(generated[id_], [], id_)
            archives = [subprocess.check_output([*command, project, "--clip-map", clip_map],
                                                env=self.environment, timeout=30) for command in commands]
            self.assertEqual(*archives)
            published = directory / "arranged.ostfp"
            published.write_bytes(archives[0])
            with ZipFile(published) as archive, ZipFile(project) as original:
                self.assertEqual(archive.read("score.ostf"), results[0])
                self.assertEqual(archive.read("settings.txt"), original.read("settings.txt"))

            for bad_map, diagnostic in (
                ({"lead": ["lead-alternative-a", "lead-alternative-a", None, None]},
                 b"Clip map for lead repeats Clip lead-alternative-a in bars 1 and 2."),
                ({"lead": ["lead-2", None, None, None]}, b"must be enabled, empty and span"),
                ({"lead": ["lead-alternative-b", None]}, b"four nonempty Clip IDs or nulls"),
            ):
                clip_map.write_text(json.dumps(bad_map), encoding="utf-8")
                output = directory / "refused.ostfp"
                checks = ((command, input_path) for command in commands for input_path in (path, project))
                for command, input_path in checks:
                    refused = subprocess.run([*command, input_path, "--clip-map", clip_map, "--output", output],
                                             env=self.environment, capture_output=True, timeout=30)
                    self.assertNotEqual(refused.returncode, 0)
                    self.assertIn(diagnostic, refused.stderr)
                    self.assertFalse(output.exists())
                    self.assertEqual(refused.stdout, b"")
            self.assertEqual(path.read_bytes(), source)
            self.assertEqual(project.read_bytes(), original_project)

    def test_automatic_clip_selection_respects_later_explicit_assignment(self):
        core = json.loads((self.directory / "composition-four-bars.ostf").read_bytes())
        lead = core["tracks"][0]["clips"]
        opening_clip = lead[0] | {"id": "lead-opening"}
        lead[0]["duration"] = 2880
        commands = self.commands_for("compose-offline")
        with tempfile.TemporaryDirectory() as folder:
            directory = Path(folder)
            clip_map = directory / "clips.json"
            clip_map.write_text(json.dumps({"lead": [None, "lead-1", None, None]}), encoding="utf-8")
            path = directory / "shared.ostf"
            project = directory / "shared.ostfp"
            routing = self.directory / "phrase-routing-waltz.ostfp"
            lead.append(opening_clip)
            source = json.dumps(core).encode()
            path.write_bytes(source)
            prepare_composition_project(routing, project, source)
            archive_bytes = project.read_bytes()
            standalone, packaged = (
                [subprocess.check_output([*command, template, "--clip-map", clip_map],
                                         env=self.environment, timeout=30) for command in commands]
                for template in (path, project)
            )
            self.assertEqual(*standalone)
            self.assertEqual(*packaged)
            with ZipFile(project) as original, ZipFile(BytesIO(packaged[0])) as generated:
                self.assertEqual(generated.read("score.ostf"), standalone[0])
                self.assertEqual(generated.read("settings.txt"), original.read("settings.txt"))
            clips = {clip["id"]: clip["notes"] for clip in json.loads(standalone[0])["tracks"][0]["clips"]}
            self.assertEqual(clips["lead-opening"][0]["start"], 0)
            self.assertEqual(clips["lead-1"][0]["start"], 1440)
            self.assertEqual(clips["lead-2"], [])
            self.assertEqual(path.read_bytes(), source)
            self.assertEqual(project.read_bytes(), archive_bytes)

            lead.remove(opening_clip)
            source = json.dumps(core).encode()
            path.write_bytes(source)
            destination = directory / "refused.ostf"
            for command in commands:
                refused = subprocess.run([*command, path, "--clip-map", clip_map, "--output", destination],
                                         env=self.environment, capture_output=True, timeout=30)
                self.assertNotEqual(refused.returncode, 0)
                self.assertIn(b"All eligible Clips on lead for bar 1 are reserved for later bars.", refused.stderr)
                self.assertEqual(refused.stdout, b"")
                self.assertFalse(destination.exists())
            self.assertEqual(path.read_bytes(), source)

    def test_requested_tonic_does_not_override_the_existing_key(self):
        source = json.loads((self.directory / "composition-four-bars.ostf").read_bytes())
        source["song"]["key"] = {"state": "tonal", "tonic": {"step": "G", "alter": 0}, "mode": "major"}
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "key.ostf"
            original = json.dumps(source).encode()
            path.write_bytes(original)
            for command in self.commands_for("compose-offline"):
                with self.subTest(executable=command[0]):
                    result = subprocess.run([*command, path, "--key", "Db"], env=self.environment,
                                            capture_output=True, timeout=12)
                    self.assertNotEqual(result.returncode, 0)
                    self.assertEqual(result.stdout, b"")
                    self.assertIn(b"conflicts with the Score key", result.stderr)
                    self.assertEqual(path.read_bytes(), original)

    def test_compose_targets_custom_tracks_and_drum_slots(self):
        source = json.loads((self.directory / "composition-with-intro.ostf").read_bytes())
        source["song"]["primaryMelodyTrackId"] = "voice"
        for track, track_id in zip(source["tracks"], ("voice", "upright", "percussion"), strict=True):
            track["id"] = track_id
        source["tracks"][2]["drumKitId"] = "room-kit"
        kit, = source["drumKits"]
        kit["id"] = "room-kit"
        kit["soundSlotIds"] = ["room-kick", "room-snare", "room-hat"]
        for slot, name in zip(source["soundSlots"], kit["soundSlotIds"], strict=True):
            slot["id"] = name

        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "mapped.ostf"
            original = json.dumps(source).encode()
            path.write_bytes(original)
            arguments = [
                path, "--start-tick", "1440", "--lead-track", "voice", "--bass-track", "upright",
                "--drum-track", "percussion", "--kick-slot", "room-kick",
                "--snare-slot", "room-snare", "--hat-slot",
            ]
            commands = self.commands_for("compose-offline")
            outputs = [subprocess.check_output([*command, *arguments, "room-hat"], env=self.environment, timeout=12)
                       for command in commands]
            self.assertEqual(*outputs)
            score = json.loads(outputs[0])
            self.assertEqual(score["drumKits"], source["drumKits"])
            self.assertEqual(score["tracks"][0]["clips"][0], source["tracks"][0]["clips"][0])
            self.assertEqual([track["id"] for track in score["tracks"]], ["voice", "upright", "percussion"])
            for clip in score["tracks"][2]["clips"]:
                self.assertEqual({note["soundSlotId"] for note in clip["notes"]}, set(kit["soundSlotIds"]))
            for command in commands:
                for extra, error in (
                    (["missing-slot"], b"must belong to the selected Drum Kit"),
                    (["room-hat", "--bass-track", "voice"], b"Select three distinct Track IDs"),
                ):
                    result = subprocess.run([*command, *arguments, *extra], env=self.environment,
                                            capture_output=True, timeout=12)
                    self.assertNotEqual(result.returncode, 0)
                    self.assertEqual(result.stdout, b"")
                    self.assertIn(error, result.stderr)
            self.assertEqual(path.read_bytes(), original)


if __name__ == "__main__":
    unittest.main()
