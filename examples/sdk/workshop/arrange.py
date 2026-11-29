"""Turn the authored Daybreak Lite chart into a Score and a scoped bass variation."""
import argparse
from copy import deepcopy
import json
import math
from pathlib import Path

from ostf_sdk import (OstfpLimits, convert_lite_to_core, migrate_core_to_native_draft,
                      migrate_draft_core_to_candidate, open_project, package_score)
from pcm import RATE, frequency, taper, write_wav


LIMIT = 65536
LIMITS = OstfpLimits(max_archive_bytes=LIMIT, max_expanded_bytes=LIMIT, max_members=10)
ROOT_PITCH = {"Am": 45, "F": 41, "C": 48, "G": 43}


def encode(score):
    return (json.dumps(score, ensure_ascii=False, indent=2) + "\n").encode()


def bass_note(identifier, start, duration, pitch):
    return {"id": identifier, "start": start, "duration": duration, "pitch": pitch}


def make_arrangement(chart):
    expanded = convert_lite_to_core(chart, LIMIT, LIMIT, 128)
    draft = migrate_core_to_native_draft(expanded.output.copy_bytes(), LIMIT)
    edition = migrate_draft_core_to_candidate(draft.output.copy_bytes(), LIMIT)
    score = json.loads(edition.output.copy_bytes())
    # One clip per chord makes the allowed edit window visible in the project.
    clips = []
    for bar, chord in enumerate(score["harmony"]["chords"], 1):
        note = bass_note(f"bass-{bar}-root", 0, chord["duration"], ROOT_PITCH[chord["label"]])
        clips.append({"id": f"bass-bar-{bar}", "start": chord["start"],
                      "duration": chord["duration"], "notes": [note]})
    score["tracks"].append({"id": "bass", "name": "Bass", "trackType": "melodic", "clips": clips})
    return score


def preview(score):
    # Only the constant tempo and melodic clips used by this fixture are rendered.
    tempo, = score["timeline"]["tempoChanges"]
    if tempo["at"] != 0:
        raise ValueError("Expected tempo at tick zero")
    frames_per_tick = RATE * 60 / (score["ppq"] * tempo["bpm"])
    mix = [0.0] * round(score["timeline"]["duration"] * frames_per_tick)
    for track in score["tracks"]:
        bass = track["id"] == "bass"
        for clip in track["clips"]:
            for note in clip["notes"]:
                tick = clip["start"] + note["start"]
                first = round(tick * frames_per_tick)
                end = round((tick + note["duration"]) * frames_per_tick)
                for i in range(end - first):
                    time = i / RATE
                    phase = 2 * math.pi * frequency(note["pitch"]) * time
                    tone = math.sin(phase) + (0.16 if bass else 0.36) * math.sin(2 * phase)
                    gain = (4600 if bass else 6300) * math.exp(-time * (0.8 if bass else 2.8))
                    mix[first + i] += tone * gain * taper(i, end - first, 90)
    return mix


def main(destination):
    chart = Path(__file__).with_name("daybreak.ostfl.json").read_bytes()
    base = make_arrangement(chart)
    variation = deepcopy(base)
    chord = base["harmony"]["chords"][3]
    clip = next(c for c in variation["tracks"][-1]["clips"] if c["id"] == "bass-bar-4")
    if chord["label"] != "G" or clip["duration"] != 3 * base["ppq"]:
        raise ValueError("This example expects one 6/8 bar of G in bar four")
    eighth = base["ppq"] // 2
    clip["notes"] = [bass_note(f"fill-{i+1}", start * eighth, length * eighth, pitch)
                     for i, (start, length, pitch) in enumerate(
                         [(0, 2, 43), (2, 1, 47), (3, 2, 50), (5, 1, 47)])]
    base_bytes, result = encode(base), encode(variation)
    open_project(base_bytes, LIMITS)
    package = package_score(result, LIMITS, "daybreak", base["song"]["title"])
    archive = package.original.copy_bytes()
    if open_project(archive, LIMITS).score.original.copy_bytes() != result:
        raise ValueError("The reopened Score differs from the chosen variation")
    destination.mkdir()
    (destination / "base.ostf").write_bytes(base_bytes)
    (destination / "variation.ostfp").write_bytes(archive)
    write_wav(destination / "base.wav", preview(base))
    write_wav(destination / "variation.wav", preview(variation))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path, help="new output directory")
    main(parser.parse_args().directory)
