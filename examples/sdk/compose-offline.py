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
PARTS = ("lead", "bass", "drums")
EMPTY_CLIP_IDS = (None,) * 4


def read_clip_map(path):
    clip_map = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(clip_map, dict) or not clip_map.keys() <= set(PARTS):
        raise ValueError("Clip map must be a JSON object with lead, bass or drums entries.")
    for part, ids in clip_map.items():
        if not isinstance(ids, list) or len(ids) != 4 or any(
            id_ is not None and (not isinstance(id_, str) or not id_) for id_ in ids
        ):
            raise ValueError(f"Clip map for {part} must contain four nonempty Clip IDs or nulls.")
        bars_by_id = {}
        for bar, clip_id in enumerate(ids, 1):
            if clip_id is None:
                continue
            if clip_id in bars_by_id:
                raise ValueError(f"Clip map for {part} repeats Clip {clip_id} in bars {bars_by_id[clip_id]} and {bar}.")
            bars_by_id[clip_id] = bar
    return clip_map


def eligible_clip_ids(tracks, track_id, start, end):
    clips = next((track["clips"] for track in tracks if track["id"] == track_id), [])
    return [clip["id"] for clip in clips if clip.get("enabled", True) and not clip["notes"]
            and clip["start"] <= start and clip["start"] + clip["duration"] >= end]


def find_clip_id(tracks, track_id, preferred_id, start, end, ids, index):
    matches = eligible_clip_ids(tracks, track_id, start, end)
    requested_id = ids[index]
    if requested_id is not None:
        if requested_id not in matches:
            raise ValueError(f"Clip {requested_id} on {track_id} must be enabled, empty and span Source Ticks {start}–{end}.")
        return requested_id
    reserved = ids[index + 1:]
    available = [clip_id for clip_id in matches if clip_id not in reserved]
    if matches and not available:
        raise ValueError(f"All eligible Clips on {track_id} for bar {index + 1} are reserved for later bars.")
    if preferred_id in available:
        return preferred_id
    if len(available) != 1:
        raise ValueError(f"Expected exactly one enabled empty Clip spanning Source Ticks {start}–{end} on {track_id}.")
    return available[0]


def compose(source, *, project_archive=False, list_clips=False, clip_map=None, key=None, mode=None, seed=None, ending=None, start_tick=0,
            lead_track="lead", bass_track="bass", drum_track="drums", kick_slot="bd", snare_slot="sd", hat_slot="hh"):
    if len({lead_track, bass_track, drum_track}) != 3:
        raise ValueError("Select three distinct Track IDs for lead, bass and drums.")
    clip_map = {} if clip_map is None else clip_map
    lead_ids, bass_ids, drum_ids = (clip_map.get(part, EMPTY_CLIP_IDS) for part in PARTS)
    tonic = ("A" if mode in ("minor", "harmonic-minor") else "C") if key is None else key
    harmony = HarmonyGenerationRequest(
        id="composition", key=tonic, start_tick=start_tick, mode=mode, seed=seed, ending=ending,
    )
    project = open_project(source, PROJECT_LIMITS) if project_archive else None
    core = project.score.original.copy_bytes() if project is not None else source
    progression = generate_harmony(core, harmony, LIMIT)
    if list_clips:
        return describe_clips(json.loads(core)["tracks"], progression.chords, (lead_track, bass_track, drum_track))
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
    for index, chord in enumerate(progression.chords):
        number = index + 1
        start = chord.start
        end = start + chord.duration
        step, alter = chord.root
        root_pitch = MIDI_ROOTS[step] + alter
        lead, bass, drums = f"lead-{number}", f"bass-{number}", f"drums-{number}"
        tracks = json.loads(core)["tracks"]
        lead_clip = find_clip_id(tracks, lead_track, lead, start, end, lead_ids, index)
        bass_clip = find_clip_id(tracks, bass_track, bass, start, end, bass_ids, index)
        drum_clip = find_clip_id(tracks, drum_track, drums, start, end, drum_ids, index)
        phrase = PhraseGenerationRequest(
            f"phrase-{number}",
            MelodyGenerationRequest(lead, lead_track, lead_clip, start, root_pitch),
            BassGenerationRequest(bass, bass_track, bass_clip, start, root_pitch - 24),
            RhythmGenerationRequest(drums, drum_track, drum_clip, start, drum_kit, kick_slot, snare_slot, hat_slot),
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


def describe_clips(tracks, chords, track_ids):
    bars = []
    for number, chord in enumerate(chords, 1):
        start, end = chord.start, chord.start + chord.duration
        parts = {}
        for part, track_id in zip(PARTS, track_ids):
            candidates = eligible_clip_ids(tracks, track_id, start, end)
            preferred = f"{part}-{number}"
            parts[part] = {
                "trackId": track_id, "eligibleClipIds": candidates,
                "preferredClipId": preferred if preferred in candidates else None,
            }
        bars.append({"bar": number, "startTick": start, "endTick": end, "parts": parts})
    return {"bars": bars}


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("score", type=Path, nargs="?", default=Path(__file__).with_name("composition-four-bars.ostf"))
    parser.add_argument("--output", type=Path, help="Write the completed Core or OSTFP to a new file.")
    parser.add_argument("--clip-map", type=Path, help="JSON file with explicit Clip IDs for the four bars.")
    parser.add_argument("--list-clips", action="store_true", help="Print eligible Clip IDs per bar without composing.")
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
    if options.list_clips and (options.output is not None or options.clip_map is not None):
        parser.error("--list-clips cannot be combined with --output or --clip-map.")
    arguments = vars(options).copy()
    score = arguments.pop("score")
    output = arguments.pop("output")
    if options.clip_map is not None:
        arguments["clip_map"] = read_clip_map(options.clip_map)
    composed = compose(score.read_bytes(), project_archive=score.suffix.lower() == ".ostfp", **arguments)
    if options.list_clips:
        print(json.dumps(composed, ensure_ascii=False, indent=2))
    elif output is None:
        sys.stdout.buffer.write(composed)
    else:
        with output.open("xb") as destination:
            destination.write(composed)


if __name__ == "__main__":
    main()
