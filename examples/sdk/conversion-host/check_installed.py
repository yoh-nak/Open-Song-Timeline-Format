"""Replay installed C++20 consumer for every v1 direction. Only run a trusted executable."""
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

from ostf_sdk import conversion_worker as worker


def check(client):
    root = Path(__file__).resolve().parent
    cases = json.loads((root / "cases.json").read_bytes())
    source = (root / cases["source"]).resolve()
    with TemporaryDirectory() as tmp:
        def run(args, expected=0):
            result = subprocess.run([sys.executable, "-m", "ostf_sdk.conversion_demo", client, *args],
                                    cwd=tmp, timeout=105)
            if result.returncode != expected:
                raise RuntimeError((args, result.returncode, expected))

        run([])
        from check_vocal_visits import fixture as visit_fixture
        visits = Path(tmp) / "visits.ostf"
        visits.write_bytes(visit_fixture())
        for target in worker.arrangement.TARGETS:
            run([visits, worker.CORE, target, "--parts", "lead", "--primary-track", "lead",
                 "--performance-plan", "encore", "--accept-loss"])
        from check_vocal_comps import fixture as comp_fixture
        comp_source = Path(tmp) / "comp.ostf"
        comp_source.write_bytes(comp_fixture())
        for target in worker.arrangement.TARGETS:
            run([comp_source, worker.CORE, target, "--parts", "lead", "--primary-track", "lead",
                 "--comp", "solo", "B", "--accept-loss"])
        from check_active_lyrics import fixture as inactive_fixture
        inactive = Path(tmp) / "inactive.ostf"
        inactive.write_bytes(inactive_fixture())
        for target in ("svp@113", "vsqx@4", "ustx@0.6"):
            run([inactive, worker.CORE, target, "--parts", "lead", "--active-lyrics", "--accept-loss"])
        incoming = Path(tmp) / "input.dawproject"
        _, payload = worker.prepare(cases["routes"][0], source.read_bytes())
        incoming.write_bytes(payload)
        for route in cases["routes"]:
            args = [source if route["source"] == worker.CORE else incoming, route["source"], route["target"]]
            for track in route.get("trackIds", []):
                args.extend(["--track", track])
            if "options" in route:
                args.extend(["--velocity", str(route["options"]["missingVelocity"])])
            run([*args, "--accept-loss"])
            print("PASS", route["source"], route["target"], flush=True)
        for target in ("svp@113", "vsqx@4", "ustx@0.6"):
            run([source, worker.CORE, target, "--voice", "v.lead", "--accept-loss"])
            for part in ("lead", "chorus"):
                run([source, worker.CORE, target, "--parts", part, "--accept-loss"])
            path = Path(tmp) / ("voice." + target.split("@")[0])
            path.write_bytes(worker.prepare(dict(source=worker.CORE, target=target,
                                                 options=dict(profile="voices-v1")), source.read_bytes())[1])
            run([path, target, worker.CORE, "--accept-loss"])
            print("PASS voices-v1", target, "both ways", flush=True)
        from check_midi_notes import fixture as note_selection
        selected_notes = Path(tmp) / "selection.json"
        selected_notes.write_bytes(note_selection())
        for path, target in ((selected_notes, "smf@1"), (root / "midi.json", "smf@1"),
                             (root / "arrangement.json", worker.DAW)):
            run([path, "auto-json", target, "--accept-loss"])
        model = root / "arrangement.json"
        run([model, "arrangement@1", worker.DAW, "--accept-loss"])
        incoming.write_bytes(worker.prepare(dict(source="arrangement@1", target=worker.DAW), model.read_bytes())[1])
        run([incoming, worker.DAW, "arrangement@1", "--accept-loss"])
        print("PASS arrangement-v1 both ways", flush=True)
        mixer = root / "mixer.json"
        run([mixer, "arrangement@1", worker.DAW, "--accept-loss"])
        incoming.write_bytes(worker.prepare(dict(source="arrangement@1", target=worker.DAW), mixer.read_bytes())[1])
        run([incoming, worker.DAW, "arrangement@1", "--accept-loss"])
        print("PASS mixer both ways", flush=True)
        from check_clip_tree import nested, lanes, direct, EXPORT, faded_audio, shared_seconds
        for example_data in (faded_audio(), shared_seconds()):
            incoming.write_bytes(worker.prepare(EXPORT, example_data)[1])
            for fmt in ("arrangement@1", "arrangement-zip@1"):
                flags = ["--large-media"] if fmt == "arrangement-zip@1" else []
                run([incoming, worker.DAW, fmt, "--resolve-clip-timing", "--normalize-audio",
                     "--accept-loss", *flags])
        for example_data in (nested(), lanes(), direct()):
            incoming.write_bytes(worker.prepare(EXPORT, example_data)[1])
            for fmt in ("arrangement@1", "arrangement-zip@1"):
                flags = ["--large-media"] if fmt == "arrangement-zip@1" else []
                run([incoming, worker.DAW, fmt, "--resolve-clip-timing", "--resolve-notes",
                     "--accept-loss", *flags])
        import check_production_daw as mixed
        from check_daw_routing import routed
        package_input = Path(tmp) / "mixed.ostfp"
        package_input.write_bytes(mixed.fixture(routed))
        run([package_input, "ostfp@2.0.0", worker.DAW, "--production-daw", "--accept-loss"])
        incoming.write_bytes(worker.prepare(mixed.EXPORT, package_input.read_bytes())[1])
        run([incoming, worker.DAW, "ostfp@2.0.0", "--ppq", "960", "--accept-loss"])
        run([incoming, worker.DAW, "ostfp@1.2.0", "--ppq", "960", "--accept-loss"])
        legacy = worker.prepare(dict(mixed.IMPORT, target="ostfp@1.2.0"), incoming.read_bytes())[1]
        package_input.write_bytes(legacy)
        run([package_input, "ostfp@1.2.0", worker.DAW, "--production-daw", "--accept-loss"])
        package_input.write_bytes(mixed.fixture(mixed.recordings, audio_only=True))
        run([package_input, "ostfp@2.0.0", worker.DAW, "--production-daw", "--accept-loss"])
        incoming.write_bytes(worker.prepare(mixed.EXPORT, package_input.read_bytes())[1])
        run([incoming, worker.DAW, "ostfp@1.2.0", "--ppq", "960", "--accept-loss"])
        package_input.write_bytes(worker.prepare(dict(mixed.IMPORT, target="ostfp@1.2.0"), incoming.read_bytes())[1])
        run([package_input, "ostfp@1.2.0", worker.DAW, "--accept-loss"])
        run([incoming, worker.DAW, "ostfp@2.0.0", "--ppq", "960", "--accept-loss"])
        package_input.write_bytes(mixed.note_mix())
        run([package_input, "ostfp@2.0.0", worker.DAW, "--production-daw", "--allow-note-only", "--accept-loss"])
        incoming.write_bytes(worker.prepare(mixed.with_notes(mixed.EXPORT), package_input.read_bytes())[1])
        for target in ("ostfp@1.2.0", "ostfp@2.0.0"):
            run([incoming, worker.DAW, target, "--ppq", "960", "--allow-note-only", "--accept-loss"])
        package_input.write_bytes(worker.prepare(mixed.with_notes(dict(mixed.IMPORT, target="ostfp@1.2.0")),
                                                 incoming.read_bytes())[1])
        run([package_input, "ostfp@1.2.0", worker.DAW, "--allow-note-only", "--accept-loss"])
        import check_production_timing as timing
        package_input.write_bytes(timing.gain(timing.source()))
        run([package_input, "ostfp@2.0.0", worker.DAW, "--production-daw", "--render-regions", "--accept-loss"])
        package_input.write_bytes(timing.gain(timing.source(), mute=True))
        run([package_input, "ostfp@2.0.0", worker.DAW, "--production-daw", "--render-regions",
             "--silence-muted-prints", "--accept-loss"])
        incoming.write_bytes(worker.prepare(mixed.EXPORT, timing.source())[1])
        run([incoming, worker.DAW, "ostfp@1.2.0", "--ppq", "960", "--render-regions", "--accept-loss"])
        from check_score_daw import fixture as score_fixture, EXPORT as score_export
        dynamic = Path(tmp) / "dynamic.ostf"
        dynamic.write_bytes(score_fixture())
        run([dynamic, worker.CORE, worker.DAW, "--score-daw", "--accept-loss"])
        incoming.write_bytes(worker.prepare(score_export, dynamic.read_bytes())[1])
        run([incoming, worker.DAW, worker.CORE, "--score-daw", "--ppq", "960", "--accept-loss"])
        from check_lane_pan import fixture as pan_fixture
        for mode in ("hold", "linear"):
            incoming.write_bytes(worker.prepare(EXPORT, pan_fixture(mode))[1])
            for fmt in ("arrangement@1", "arrangement-zip@1"):
                flags = ["--large-media"] if fmt == "arrangement-zip@1" else []
                run([incoming, worker.DAW, fmt, "--resolve-clip-timing", "--resolve-notes",
                     "--resolve-lane-automation", "--accept-loss", *flags])
        from check_lane_volume import fixture as volume_fixture, OPTIONS
        for unit, mode in (("linear", "hold"), ("decibel", "linear")):
            data, edit = volume_fixture(unit, mode)
            incoming.write_bytes(worker.prepare(EXPORT, data)[1])
            for fmt in ("arrangement@1", "arrangement-zip@1"):
                flags = ["--large-media"] if fmt == "arrangement-zip@1" else []
                run([incoming, worker.DAW, fmt, "--resolve-clip-timing", "--resolve-lane-automation",
                     "--accept-loss", *flags])
                _, flat = worker.prepare(dict(source=worker.DAW, target=fmt, options=OPTIONS),
                                         incoming.read_bytes(), large=bool(flags))
                request = Path(tmp) / "volume.input"
                request.write_bytes(flat)
                run([request, fmt, worker.DAW, *flags, "--render-clip", json.dumps(edit),
                     "--render-volume-automation", "--accept-loss"])
        from check_daw_timing import example
        data, edits = example()
        incoming.write_bytes(worker.prepare(dict(source="arrangement@1", target=worker.DAW), data)[1])
        for fmt in ("arrangement@1", "arrangement-zip@1"):
            flags = ["--large-media"] if fmt == "arrangement-zip@1" else []
            run([incoming, worker.DAW, fmt, "--normalize-audio", "--resolve-clip-timing",
                 "--resolve-notes", "--accept-loss", *flags])
            _, timed = worker.prepare(dict(source=worker.DAW, target=fmt,
                                           options=dict(resolveClipTiming=True, normalizeAudio=True)),
                                      incoming.read_bytes(), large=bool(flags))
            request = Path(tmp) / "timing.input"
            request.write_bytes(timed)
            run([request, fmt, worker.DAW, *flags, "--render-clip", json.dumps(edits[0]),
                 "--render-clip", json.dumps(edits[1]), "--accept-loss"])
        print("PASS shared warp and printed clips, JSON and ZIP", flush=True)
        from check_clip_render import fixture
        source_data, edit = fixture()
        request = Path(tmp) / "render.json"
        request.write_bytes(source_data)
        run([request, "arrangement@1", worker.DAW, "--render-clip",
             json.dumps(edit, separators=(",", ":")), "--accept-loss"])
        print("PASS PCM24 clip rendering", flush=True)
        xml = root.parent / "musicxml-playback/choir-input.musicxml"
        score = Path(tmp) / "notation.ostf"
        score.write_bytes(worker.prepare(dict(source="musicxml@4.0", target=worker.CORE), xml.read_bytes())[1])
        mxl = Path(tmp) / "score.mxl"
        mxl.write_bytes(worker.prepare(dict(source=worker.CORE, target="mxl@4.0"), score.read_bytes())[1])
        for file, fmt in ((xml, "musicxml@4.0"), (mxl, "mxl@4.0")):
            for target in ("ostfp@1.2.0", "ostfp@2.0.0"):
                run([file, fmt, target, "--project-id", "choir", "--accept-loss"])
                project = Path(tmp) / "notation.ostfp"
                project.write_bytes(worker.prepare(dict(source=fmt, target=target), file.read_bytes())[1])
                run([project, target, fmt, "--accept-loss"])
            run([file, fmt, worker.CORE, "--accept-loss"])
            run([score, worker.CORE, fmt, "--accept-loss"])
            print("PASS", fmt, "both ways", flush=True)
        pdf = root.parent / "score-pdf/meadow.ostf"
        installed = worker.notation.pdf_version() in ("4.4.9", "4.4.10")
        run([pdf, worker.CORE, "score-pdf@1", "--accept-loss"], expected=0 if installed else 2)
        print("PASS score-pdf@1", "export" if installed else "codec unavailable", flush=True)
        events = json.loads((root / "midi.json").read_bytes())
        for fmt in (1, 0):
            if fmt == 0:
                events["format"] = 0
                events["tracks"].pop(0)
            model = Path(tmp) / "events.json"
            model.write_bytes(json.dumps(events).encode())
            target = f"smf@{fmt}"
            run([model, "midi-events@1", target, "--accept-loss"])
            mid = Path(tmp) / "events.mid"
            mid.write_bytes(worker.prepare(dict(source="midi-events@1", target=target), model.read_bytes())[1])
            run([mid, target, "midi-events@1", "--accept-loss"])
            print("PASS", target, "both ways", flush=True)
        for target in ("smf@0", "smf@1"):
            run([source, worker.CORE, target, "--accept-loss"])
            incoming = Path(tmp) / "direct.mid"
            incoming.write_bytes(worker.prepare(dict(source=worker.CORE, target=target), source.read_bytes())[1])
            run([incoming, target, worker.CORE, "--overlap", "fifo", "--accept-loss"])
            print("PASS score-midi-v1", target, "both ways", flush=True)
        from check_midi_performance import fixture as performance
        performance_path = Path(tmp) / "performance.mid"
        performance_path.write_bytes(performance())
        for project_format in ("ostfp@1.2.0", "ostfp@2.0.0"):
            run([performance_path, "smf@0", project_format, "--project-id", "take-1", "--pad-to-bar",
                 "--project-title", "Band", "--overlap", "retrigger", "--drum-channel", "10",
                 "--omit-channel-mode", "--accept-loss"])
        run([performance_path, "smf@0", worker.CORE, "--overlap", "retrigger", "--drum-channel", "10",
             "--omit-channel-mode", "--max-parts", "2", "--max-notes", "3", "--max-controls", "5",
             "--accept-loss"])
        from check_midi_chords import fixture as chord_score
        harmony = Path(tmp) / "harmony.ostf"
        harmony.write_bytes(chord_score())
        run([harmony, worker.CORE, "smf@1", "--chord-marker-track", "Harmony", "--accept-loss"])
        markers = Path(tmp) / "markers.mid"
        markers.write_bytes(worker.prepare(dict(source=worker.CORE, target="smf@1",
                                                options=dict(chordMarkerTrack="Harmony")), harmony.read_bytes())[1])
        run([markers, "smf@1", worker.CORE, "--chord-marker-track", "Harmony", "--accept-loss"])
        from check_midi_tracks import fixture as midi_tracks
        selected = Path(tmp) / "part.ostf"
        selected.write_bytes(midi_tracks())
        run([selected, worker.CORE, "smf@1", "--track", "t1", "--track-only", "--channel", "t1", "7",
             "--accept-loss"])
        run([selected, worker.CORE, "smf@1", "--default-channel", "1", "--meter-bytes", "1", "96",
             "--keep-empty-tracks", "--accept-loss"])
        run([source, worker.CORE, "chordpro@1", "--accept-loss"])
        print("PASS chordpro@1", flush=True)
        if worker.pcm.codec() is not None:
            import wave
            wav = Path(tmp) / "test.wav"
            with wave.open(str(wav), "wb") as stream:
                stream.setparams((1, 2, 48000, 0, "NONE", ""))
                stream.writeframes(bytes(range(240)) * 20)
            audio = {"wav@1": wav}
            for fmt in ("aiff@1", "flac@1"):
                file = Path(tmp) / ("test." + fmt.split("@")[0])
                file.write_bytes(worker.prepare(dict(source="wav@1", target=fmt), wav.read_bytes())[1])
                audio[fmt] = file
            for src, dst in worker.pcm.PAIRS:
                run([audio[src], src, dst, "--accept-loss"])
                print("PASS", src, dst, flush=True)
        for core, package, file in ((worker.CORE, "ostfp@2.0.0", source),
                                    ("ostf@5.4.0", "ostfp@1.4.0", root.parents[1] / "5.4/02-expanded-song.ostf")):
            run([file, core, package, "--project-id", "demo", "--accept-loss"])
            project = Path(tmp) / "demo.ostfp"
            project.write_bytes(worker.prepare(dict(source=core, target=package, options=dict(projectId="demo")),
                                               file.read_bytes())[1])
            run([project, package, core, "--accept-loss"])
            if core == worker.CORE:
                run([project, package, "smf@1", "--accept-loss"])
            print("PASS", package, "both ways", flush=True)
        run([source, worker.CORE, worker.DAW])
        run([source, worker.CORE, "svp@999"], expected=2)
        print("PASS cancel and unsupported version")


if __name__ == "__main__":
    check(Path(sys.argv[1]).resolve(strict=True))
