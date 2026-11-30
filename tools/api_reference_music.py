"""Render the small set of musical illustrations used by the API reference."""
from html import escape
import json
from pathlib import Path
import struct
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "sdk/python/src"))
import ostf_sdk as sdk


def label(x, y, value, size=15, anchor="start"):
    return f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}">{escape(str(value))}</text>'


def bar(x, y, w, h, color):
    return f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" fill="{color}"/>'


def figure(title, description, shapes):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 740 236" role="img" '
            f'aria-labelledby="title desc" font-family="sans-serif" fill="#183346"><title id="title">{escape(title)}</title>'
            f'<desc id="desc">{escape(description)}</desc><rect width="740" height="236" rx="12" fill="#f4f8f7"/>'
            + label(22, 32, title, 22) + "\n" + "\n".join(shapes) + '\n</svg>\n')


def edited_notes():
    case = json.loads((ROOT / "sdk/fixtures/tool-velocity-core-cases.json").read_bytes())
    source = case["source"].encode()
    target = case["target"]
    original = sdk.ByteSequence.capture(source, len(source)).identify()
    proposal = [{"noteId": "n2", "strokes": [{"startTick": 800, "endTick": 900, "velocity": 70},
                                            {"startTick": 920, "endTick": 1040, "velocity": 80}]}]
    split = sdk.write_draft_core_note_splits(source, original, 100000, target["trackId"], target["clipId"],
                                           ["n2"], json.dumps(proposal).encode(), ["n2.split"])
    edited = sdk.write_draft_core_note_velocities(
        source, 100000, track_id=target["trackId"], clip_id=target["clipId"],
        selected_note_ids=case["selection"], changes=sdk.parse_draft_velocity_changes(json.dumps(case["changes"]).encode()))

    def notes(data):
        return json.loads(data)["tracks"][0]["clips"][0]["notes"]

    before, divided, changed = notes(source), notes(split.output.copy_bytes()), notes(edited.output.copy_bytes())
    gates = [n for n in divided if n["id"] in ("n2", "n2.split")]
    assert [(n["pitch"], n["start"], n["duration"]) for n in gates] == [(60, 800, 100), (60, 920, 120)]
    xpos = lambda tick: 156 + (tick - 800) * 2.24
    marks = [label(22, 60, "MIDI pitch 60   ·   C4 (middle C)")]
    for tick in (800, 900, 920, 1040):
        x = xpos(tick)
        marks += [bar(x, 70, 1, 111, "#acbcc1"), label(x, 201, tick, 14, "middle")]
    for y, text, lane, color in [(82, "Before", [before[1]], "#54799a"), (139, "After", gates, "#177b70")]:
        marks.append(label(22, y+19, text))
        for n in lane:
            marks += [bar(xpos(n["start"]), y, n["duration"] * 2.24, 26, color)]
    marks += [label(22, 224, "Score ticks   ·   The empty space from 900 to 920 is a rest.")]
    yield "note-split", figure("One held note becomes two attacks", "The pitch stays at 60. The new notes are separated by 20 ticks.", marks)

    def placement(n):
        return n["id"], n["pitch"], n["start"], n["duration"]

    assert list(map(placement, before)) == list(map(placement, changed))
    assert [n.get("velocity") for n in changed] == [70, 50, 55]
    marks = [label(22, 60, "Note-on velocity   ·   0–127"), bar(380, 48, 18, 12, "#54799a"), label(405, 60, "Before"),
             bar(500, 48, 18, 12, "#177b70"), label(525, 60, "After"), bar(56, 177, 642, 1, "#8c9fa3")]
    for x, old, new in zip((125, 358, 591), before, changed):
        for dx, note, color in [(-32, old, "#54799a"), (12, new, "#177b70")]:
            v = note.get("velocity")
            if v is not None:
                marks.append(bar(x+dx, 177-v, 26, v, color))
            marks.append(label(x+dx+13, 170-(v or 0), "unset" if v is None else int(v), 14, "middle"))
        marks.append(label(x+3, 204, f'{old["id"]} @ {old["start"]} ticks', 14, "middle"))
    marks.append(label(22, 225, "Pitch and gate length stay the same. The unselected note keeps velocity 55."))
    yield "velocity", figure("Change accents on selected notes", "n1 goes from 60 to 70, n2 from unspecified to 50. The third note is unchanged.", marks)


def dsp():
    raw = (ROOT / "examples/sdk/serial-delay.ostfp").read_bytes()
    project = sdk.inspect_ostfp(raw, sdk.OstfpLimits(max_archive_bytes=1000000, max_expanded_bytes=1000000, max_members=25))
    samples = (1., -0.5, 0.25, -1., 0., 0.)
    result = sdk.render_portable_dsp_serial(project, "delayed-inversion", struct.pack("<6d", *samples),
            dict(channels=2, sampleRateHz=48000, includeTail=True, maxFrames=5, maxNodeSamples=20, maxDelaySamples=4))
    assert result["status"] == "complete" and result["compensationFrames"] == 1
    out = struct.unpack("<10d", result["output"].copy_bytes())
    assert out == (0, 0, 0, 0, -2, 1, -0.5, 2, 0, 0)
    marks = [label(22, 58, "Left channel   ·   48 kHz   ·   signed sample amplitudes")]
    for y, name, values, color in [(97, "Input", samples[::2], "#54799a"), (151, "Raw output", out[::2], "#177b70")]:
        marks += [label(22, y+5, name), bar(145, y, 515, 1, "#8c9fa3")]
        for i, v in enumerate(values):
            x = 170 + i*114
            marks += [bar(x-2, y-max(0,v*16), 4, abs(v*16), color),
                      f'<circle cx="{x}" cy="{y-v*16}" r="4" fill="{color}"/>',
                      label(x+11, y-v*16+4, f"{v:g}", 13)]
    for i in range(5):
        marks.append(label(170+i*114, 202, i, 13, "middle"))
    marks.append(label(22, 226, "Frame index   ·   Gain −2 and delay 2 frames. Output includes the tail."))
    return figure("An impulse through gain and delay", "Two positive input samples appear two frames later with opposite sign and twice the amplitude.", marks)


def harmony():
    source = json.loads((ROOT / "examples/sdk/four-bars.ostfl.json").read_bytes())
    chords = sdk.expand_lite(source, 32)["harmony"]["chords"]
    assert [(c["label"], c["start"], c["duration"]) for c in chords] == [(s, i*3840, 3840) for i,s in enumerate(("Am","F","C","G"))]
    marks = [label(22, 65, "Four bars   ·   4/4   ·   960 ticks per quarter note")]
    for i,c in enumerate(chords):
        x = 30+c["start"]/24
        marks += [label(x, 100, f"Bar {i+1}"), bar(x, 110, c["duration"]/24-2, 48, ("#cee8e2","#d5e5f3")[i%2]),
                  label(x+12, 141, c["label"], 22), label(x, 182, c["start"], 14)]
    marks += [label(670,182,15360,14),label(22,220,"Score ticks   ·   Each chord label spans one bar.")]
    return figure("A chord chart on the score timeline", "The Lite example expands to Am, F, C and G, each lasting 3840 ticks.", marks)


def tempo():
    # Worked example from the native Score clock regression, beginning with its first two beats.
    marks = [label(22, 63, "480 ticks per quarter note   ·   Two equal beats on the score"),
             label(22, 105, "Score ticks"), label(22, 170, "Elapsed time")]
    for y, edges, labels in [(82, (155,425,695), ("120 BPM","60 BPM")), (147,(155,335,695),("0.5 s","1.0 s"))]:
        for i,txt in enumerate(labels):
            x,x2 = edges[i:i+2]
            marks += [bar(x,y,x2-x-2,36,("#cee8e2","#d5e5f3")[i]), label((x+x2)/2,y+24,txt,17,"middle")]
        for x,txt in zip(edges, ("0","480","960") if y==82 else ("0 s","0.5 s","1.5 s")):
            marks.append(label(x,y+53,txt,13,"middle"))
    return figure("A tempo change alters the duration of a beat", "The first 480 ticks take half a second and the next 480 take a full second.", marks)


def expression():
    source = (ROOT / "examples/5.4/03-musical-expression.ostfp").read_bytes()
    limits = sdk.OstfpLimits(max_archive_bytes=2000000, max_expanded_bytes=2000000, max_members=100)
    project = sdk.inspect_ostfp(source, limits)
    ticks = (0, 15360, 30720, 46080, 61440)
    values = [sdk.sample_expression_source_lane(project, "energy.main", tick, 3)["value"] for tick in ticks]
    assert values == [0.25, 0.5, 0.75, 0.825, None]
    saved = json.loads(project.score.original.copy_bytes())["tracks"][0]["clips"][0]["notes"][0]["velocity"]
    report = sdk.interpret_expression_velocity(project, "velocity.main", "demo", 3, lambda _: True)["report"]
    event, = report["evaluations"]
    assert saved == 80 and event["status"] == "proposed" and event["value"] == 60
    marks = [label(22, 60, "Melody expression lane   ·   normalized energy"),
             bar(70, 163, 616, 1, "#8c9fa3")]
    points = []
    for i, (tick, value) in enumerate(zip(ticks, values)):
        x = 70 + i * 154
        marks.append(label(x, 187, tick, 14, "middle"))
        if value is None:
            marks += [bar(x, 80, 1, 84, "#8c9fa3"), label(x, 77, "out of range", 13, "middle")]
        else:
            y = 172 - 102 * value
            points.append(f"{x},{y:g}")
            marks += [f'<circle cx="{x}" cy="{y:g}" r="4" fill="#177b70"/>', label(x, y-10, value, 14, "middle")]
    marks += [f'<polyline points="{" ".join(points)}" fill="none" stroke="#177b70" stroke-width="2"/>',
              label(22, 222, "At tick 0: energy 0.25 gives a proposed velocity of 60. The score still stores 80.")]
    return figure("From expression to a velocity proposal", "Sampled energy values rise along the melody. The range ends before tick 61440.", marks)


def visit_notes():
    score = (ROOT / "examples/sdk/visit-note-window/repeat.ostf").read_bytes()
    gates = sdk.read_core_visit_note_window(score, "repeat", 0, 1200, 65536, 2000)
    melody = [gate for gate in gates if gate.note.track_id == "melody"]
    assert [(g.note.pitch, g.performance_start_tick, g.performance_end_tick) for g in melody] == [(67, 240, 720), (60, 960, 1200)]
    x = lambda tick: 110 + tick * 0.48
    shapes = [label(22, 60, "Performance ticks   ·   Both melody notes start at source tick 240"),
              label(22, 109, "MIDI 67"), label(22, 157, "MIDI 60"),
              bar(x(720), 70, 2, 104, "#7892a0"), label(x(720)+6, 82, "Repeat")]
    for gate, y, colour in zip(melody, (89, 137), ("#cee8e2", "#d5e5f3")):
        shapes += [bar(x(gate.performance_start_tick), y, (gate.performance_end_tick-gate.performance_start_tick)*0.48, 30, colour),
                   label(x(gate.performance_start_tick)+6, y+20, gate.visit_id + " Visit", 14)]
    for tick in (0, 240, 480, 720, 960, 1200):
        shapes.append(label(x(tick), 195, tick, 13, "middle"))
    shapes.append(label(22, 224, "First Visit: hold across the section join at 480. Second Visit: cut at 1200."))
    return figure("The same phrase on two passes", "A saved G4 gives way to an alternate C4 on the second pass.", shapes)


def visit_parts():
    source = (ROOT / "examples/sdk/visit-note-window/rest-on-repeat.ostf").read_bytes()
    gates = sdk.read_core_visit_note_window(source, "repeat", 0, 1200, 65536, 2000)
    rows = [(g.note.track_id, g.performance_start_tick, g.performance_end_tick) for g in gates]
    assert rows == [("melody", 240, 720), ("rhythm", 360, 480), ("rhythm", 480, 600), ("melody", 960, 1200)]
    def x(tick):
        return 120 + tick * 0.48

    shapes = [label(22, 60, "Performance ticks"), label(x(200), 82, "First visit"),
              label(x(770), 82, "Second visit"), label(22, 114, "Melody"), label(22, 161, "Rhythm"),
              bar(x(720), 88, 2, 87, "#7892a0"), bar(x(720) + 2, 136, x(1200) - x(720) - 2, 33, "#e2e7eb"),
              label(x(795), 158, "silent Part: rest", 14)]
    for g in gates:
        y = 95 if g.note.track_id == "melody" else 141
        color = "#21766e" if g.note.track_id == "melody" else "#49679a"
        if g.note.probability < 1:
            color = "#9fafcb"
        shapes.append(bar(x(g.performance_start_tick), y, x(g.performance_end_tick) - x(g.performance_start_tick), 22, color))
    for tick in (0, 240, 480, 720, 960, 1200):
        shapes.append(label(x(tick), 193, tick, 13, "middle"))
    shapes.append(label(22, 221, "The rhythm rests on the repeat. The lighter first-pass hit has probability 0.5."))
    return figure("Rest one track on the repeat", "First pass: melody and two rhythm gates. Second pass: alternate melody alone.", shapes)


def lyric_window():
    source = (ROOT / "examples/sdk/lyric-window/chorus.ostf").read_bytes()
    full = sdk.read_core_lyric_window(source, "lead", 3840, 6720, 65536, 2000)
    part = sdk.read_core_lyric_window(source, "lead", 4800, 6720, 65536, 2000)
    group, = part.alignments
    assert group.note_ids == ("lead.d", "lead.f") and part.unit_text[group.unit_ids[0]] == "Ah"
    assert [n.id for n in part.notes] == ["lead.f", "lead.e"]
    left = 72
    scale = 0.21
    x = lambda tick: left + (tick - 3840) * scale
    marks = [bar(x(4800), 56, 1920 * scale, 122, "#deeee9"), label(x(4800)+8, 77, "Selected passage")]
    for note in full.notes:
        y = 141 - (note.pitch - 62) * 12
        marks += [bar(x(note.start_tick), y, (note.end_tick-note.start_tick)*scale-3, 21, "#c9d5db" if note.id == "lead.d" else "#accddc"),
                  label(x(note.start_tick)+8, y+16, {62:"D4", 65:"F4", 64:"E4"}[note.pitch], 14),
                  label(x(note.start_tick), 201, note.start_tick, 14)]
    marks += [label(x(6720), 201, 6720, 14), bar(x(3840), 164, 1920*scale-3, 2, "#234d59"),
              label(x(4800)-20, 159, "Ah"), label(x(5760)+8, 158, "No lyric"),
              label(22, 224, "Source ticks")]
    return figure("One syllable across two notes", "D4 and F4 share “Ah”. E4 is unassigned.", marks)


def phoneme_window():
    score = (ROOT / "examples/sdk/phoneme-window/phrase.ostf").read_bytes()
    events = sdk.read_core_phoneme_window(score, "voice.lead", "chorus", 3800, 3960, 65536, 2000)
    assert [(e.symbol, e.clip_offset_tick, e.start_tick, e.end_tick) for e in events] == [
        ("s", -120, 3720, 3880), ("a", 40, 3880, 4440)]
    def x(tick):
        return 62 + (tick - 3680) * 0.79
    marks = [bar(x(3800), 63, x(3960)-x(3800), 105, "#dfefe7"), label(x(3800), 57, "Selected passage"),
             bar(x(3840), 84, 2, 84, "#5c7480"), label(x(3840)+5, 98, "Clip start")]
    for event, colour in zip(events, ("#a5d5c8", "#a7c6df")):
        marks += [bar(x(event.start_tick), 113, x(event.end_tick)-x(event.start_tick)-2, 35, colour),
                  label(x(event.start_tick)+8, 137, event.symbol, 20)]
    for tick in (3720, 3840, 3880, 4440):
        marks.append(label(x(tick), 185 if tick != 3840 else 202, tick, 14, "middle"))
    marks.append(label(22, 225, "Source ticks"))
    return figure("Read the consonant before a note", "A consonant begins before the clip and continues into the vowel passage.", marks)


def midi_messages():
    source = (ROOT / "examples/sdk/score-expression/hold-the-d.ostf").read_bytes()
    events = sdk.read_core_midi_event_window(source, "lite.melody", "lite.clip.2", 3840, 6721, len(source), 2000)
    lanes = {"controlChange": ("CC11", 72), "channelPressure": ("Channel pressure", 105),
             "polyPressure": ("Key pressure · D4", 138), "pitchBend": ("Pitch bend", 171)}
    marks = []
    for title, y in lanes.values():
        marks.extend([label(22, y + 5, title), bar(198, y, 510, 1, "#adbdc1")])
    for event in events:
        y = lanes[event.type][1]
        x = 208 + (event.start_tick - 3840) / 6.4
        value = event.value14 if event.type == "pitchBend" else event.value
        marks.extend([f'<circle cx="{x:g}" cy="{y}" r="5" fill="#1b6e70"/>', label(x + 10, y - 5, value)])
    for tick in (3840, 4800, 5760, 6720):
        marks.append(label(208 + (tick - 3840) / 6.4, 209, tick, 13, "middle"))
    marks.append(label(22, 209, "Source ticks"))
    return figure("MIDI messages on a held D4", "Each dot marks a saved message. Bend uses its raw 14-bit value.", marks)


def figures():
    return {**dict(edited_notes()), "serial-delay": dsp(), "chord-chart": harmony(), "tempo": tempo(), "expression": expression(), "visit-notes": visit_notes(), "visit-parts": visit_parts(), "lyric-window": lyric_window(), "phoneme-window": phoneme_window(), "midi-messages": midi_messages()}
