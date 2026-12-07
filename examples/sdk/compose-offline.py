# SPDX-License-Identifier: MIT
"""Generate Harmony and arrange four prepared bars in Core or OSTFP."""

from argparse import ArgumentParser
import json
from pathlib import Path
import sys

from ostf_sdk import (BassGenerationRequest, HarmonyGenerationRequest, MelodyGenerationRequest, OstfpLimits,
                      PhraseGenerationRequest, RhythmGenerationRequest, generate_harmony, generate_phrase,
                      materialize_harmony_candidate, materialize_ostfp_harmony_candidate,
                      materialize_ostfp_phrase_candidate, materialize_phrase_candidate, open_project)


MIDI_ROOTS = {"C": 60, "D": 62, "E": 64, "F": 65, "G": 67, "A": 69, "B": 71}
LIMIT = 65536
PROJECT_LIMITS = OstfpLimits(max_archive_bytes=LIMIT, max_expanded_bytes=LIMIT, max_members=32)


def find_clip_id(tracks, track_id, preferred_id, start, end):
    clips = next((track["clips"] for track in tracks if track["id"] == track_id), [])
    spanning = [clip for clip in clips if clip["start"] <= start and clip["start"] + clip["duration"] >= end]
    if any(clip["id"] == preferred_id for clip in spanning):
        return preferred_id
    matches = [clip["id"] for clip in spanning if clip.get("enabled", True) and not clip["notes"]]
    if len(matches) != 1:
        raise ValueError(f"Expected exactly one enabled empty Clip spanning Source Ticks {start}–{end} on {track_id}.")
    return matches[0]


def compose(source, *, project_archive=False, key=None, mode=None, seed=None, ending=None, start_tick=0,
            lead_track="lead", bass_track="bass", drum_track="drums", kick_slot="bd", snare_slot="sd", hat_slot="hh"):
    if len({lead_track, bass_track, drum_track}) != 3:
        raise ValueError("Select three distinct Track IDs for lead, bass and drums.")
    tonic = ("A" if mode in ("minor", "harmonic-minor") else "C") if key is None else key
    harmony = HarmonyGenerationRequest(
        id="composition", key=tonic, start_tick=start_tick, mode=mode, seed=seed, ending=ending,
    )
    project = open_project(source, PROJECT_LIMITS) if project_archive else None
    core = project.score.original.copy_bytes() if project is not None else source
    progression = generate_harmony(core, harmony, LIMIT)
    if project is not None:
        source = materialize_ostfp_harmony_candidate(
            source, project.original.identify(), PROJECT_LIMITS, harmony, progression,
        ).copy_bytes()
        project = open_project(source, PROJECT_LIMITS)
        core = project.score.original.copy_bytes()
    else:
        core = materialize_harmony_candidate(core, harmony, progression, LIMIT).output.copy_bytes()
    drum_kit = next((track.get("drumKitId") for track in json.loads(core)["tracks"] if track["id"] == drum_track), None)
    if not drum_kit:
        raise ValueError("The selected drum Track must declare a drumKitId.")
    for number, chord in enumerate(progression.chords, 1):
        start = chord.start
        end = start + chord.duration
        step, alter = chord.root
        root_pitch = MIDI_ROOTS[step] + alter
        lead, bass, drums = f"lead-{number}", f"bass-{number}", f"drums-{number}"
        tracks = json.loads(core)["tracks"]
        phrase = PhraseGenerationRequest(
            f"phrase-{number}",
            MelodyGenerationRequest(lead, lead_track, find_clip_id(tracks, lead_track, lead, start, end),
                                    start, root_pitch),
            BassGenerationRequest(bass, bass_track, find_clip_id(tracks, bass_track, bass, start, end),
                                  start, root_pitch - 24),
            RhythmGenerationRequest(drums, drum_track, find_clip_id(tracks, drum_track, drums, start, end),
                                    start, drum_kit, kick_slot, snare_slot, hat_slot),
        )
        candidate = generate_phrase(core, phrase, LIMIT)
        if project is not None:
            source = materialize_ostfp_phrase_candidate(
                source, project.original.identify(), PROJECT_LIMITS, phrase, candidate,
            ).copy_bytes()
            project = open_project(source, PROJECT_LIMITS)
            core = project.score.original.copy_bytes()
        else:
            core = materialize_phrase_candidate(core, phrase, candidate, LIMIT).output.copy_bytes()
    return source if project_archive else core


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("score", type=Path, nargs="?", default=Path(__file__).with_name("composition-four-bars.ostf"))
    parser.add_argument("--output", type=Path, help="Write the completed Core or OSTFP to a new file.")
    parser.add_argument("--seed", type=int)
    parser.add_argument("--key", help="Spelled tonic such as Db or E.")
    parser.add_argument("--mode", choices=("major", "minor", "harmonic-minor"))
    parser.add_argument("--ending", choices=("tonic", "dominant", "plagal"))
    parser.add_argument("--start-tick", type=int, default=0, help="Source Tick at the start of the four prepared bars.")
    parser.add_argument("--lead-track", default="lead", help="Core Track ID for the melody.")
    parser.add_argument("--bass-track", default="bass", help="Core Track ID for the bass.")
    parser.add_argument("--drum-track", default="drums", help="Core Track ID for the drums.")
    parser.add_argument("--kick-slot", default="bd", help="Kick Sound Slot ID in the selected kit.")
    parser.add_argument("--snare-slot", default="sd", help="Snare Sound Slot ID in the selected kit.")
    parser.add_argument("--hat-slot", default="hh", help="Hi-hat Sound Slot ID in the selected kit.")
    options = parser.parse_args()
    arguments = vars(options).copy()
    score = arguments.pop("score")
    output = arguments.pop("output")
    composed = compose(score.read_bytes(), project_archive=score.suffix.lower() == ".ostfp", **arguments)
    if output is None:
        sys.stdout.buffer.write(composed)
    else:
        with output.open("xb") as destination:
            destination.write(composed)


if __name__ == "__main__":
    main()
