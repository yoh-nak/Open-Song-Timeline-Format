"""Review the effect of a MusicXML initial tempo on one native recording in OSTFP."""

import argparse
from fractions import Fraction
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
from wave import Error as WaveError, open as open_wave

from ostf_sdk import SdkError
from ostf_sdk._json import parse_json
from ostf_sdk._package import _source_tempos

from read_initial_tempo import MAX_BYTES, TempoError, read_initial_tempo
from stage_ostfp_initial_tempo import LIMITS, inspect_package_scope, open_tempo_project


def resolve_single_recording(project, score_bytes):
    documents, production = inspect_package_scope(project, score_bytes.copy_bytes(), native_region_review=True)
    regions = [] if production is None else production.get("audioRegions", [])
    assets = [] if production is None else production.get("assets", [])
    if len(regions) != 1 or len(assets) != 1:
        raise TempoError("companion-review", "Review requires exactly one recording region and its one local Production asset.")
    region, asset = regions[0], assets[0]
    if (region["playbackMode"] != "native" or region.get("pitchPolicy") is not None
            or any(region.get(key, 0) for key in ("fadeInTicks", "fadeOutTicks"))
            or region["mute"] or region["sourceAssetId"] != asset["id"] or asset["purpose"] != "audioSource"):
        raise TempoError("companion-review", "The recording must be unmuted native audio without fades or pitch policy.")
    clocks = [region[key] for key in ("startTick", "durationTicks", "sourceStartFrame", "sourceFrameCount")]
    if any(type(value) not in (int, float) or int(value) != value or value < 0 for value in clocks):
        raise TempoError("companion-review", "The recording requires nonnegative integral ticks and frames.")
    start_tick, duration, start_frame, frame_count = map(int, clocks)
    if not duration or not frame_count:
        raise TempoError("companion-review", "The recording must have a nonempty tick and source-frame window.")

    audio = project.resolve_resource(documents[0]["path"], "productionAsset", asset["id"]).copy_bytes()
    try:
        with open_wave(BytesIO(audio), "rb") as wav:
            rate, frames, channels = wav.getframerate(), wav.getnframes(), wav.getnchannels()
            payload_size = len(wav.readframes(frames))
            expected_size = frames * wav.getsampwidth() * channels
    except (WaveError, EOFError) as error:
        raise TempoError("recording-wave", "The recording asset could not be read as PCM WAVE.") from error
    if ((rate, frames, channels) != (asset["sampleRateHz"], asset["frameCount"], asset["audioChannels"])
            or payload_size != expected_size or start_frame + frame_count > frames):
        raise TempoError("recording-wave", "WAVE metadata or available samples differ from the declared recording.")
    return region["id"], rate, sha256(audio).hexdigest(), start_tick, duration, start_frame, frame_count


def seconds_at(tick, ppq, tempos):
    seconds = Fraction()
    for (start, bpm), (end, _) in zip(tempos, [*tempos[1:], (tick, None)]):
        if start >= tick:
            break
        seconds += Fraction(60 * (min(end, tick) - start), ppq) / bpm
    return seconds


def timing(tempos, ppq, start_tick, end_tick, start_frame, frame_count, rate):
    start = seconds_at(start_tick, ppq, tempos)
    end = seconds_at(end_tick, ppq, tempos)
    source_duration = min(end - start, Fraction(frame_count, rate))
    return {
        "startSeconds": str(start), "endSeconds": str(end),
        "sourceEndFrame": str(start_frame + source_duration * rate),
        "sourceDurationSeconds": str(source_duration),
        "silentTailSeconds": str(end - start - source_duration),
    }


def review_native_region_tempo(xml, package, *, limits=LIMITS):
    proposed = read_initial_tempo(xml)
    project = open_tempo_project(package, limits)
    original = project.score.original
    score = parse_json(original.copy_bytes())
    tempos = _source_tempos(score, source=original)
    if not tempos or tempos[0][0] != 0:
        raise TempoError("unresolved-clock", "Review needs a valid saved tempo map starting at tick 0.")
    bpm = Fraction(proposed["selectedQuarterBpm"])
    if bpm > 1000:
        raise TempoError("unresolved-clock", "The proposed BPM exceeds the range of native tempo inspection.")

    region_id, rate, audio_sha256, start_tick, duration, start_frame, frame_count = resolve_single_recording(project, original)
    args = (project.score.ppq, start_tick, start_tick + duration, start_frame, frame_count, rate)
    before = timing(tempos, *args)
    after = timing([(0, bpm), *tempos[1:]], *args)
    return {
        "disposition": "review-required",
        "comparisonPolicy": "keep-source-ticks-and-frame-window",
        "packageSha256": project.original.identify().sha256,
        "baseSha256": original.identify().sha256,
        "sourceSha256": sha256(xml).hexdigest(),
        "tempo": {"beforeQuarterBpm": str(tempos[0][1]), "afterQuarterBpm": str(bpm),
                  "selectedFrom": proposed["selectedFrom"], "location": proposed["location"]},
        "region": {"id": region_id, "sourceTicks": [start_tick, start_tick + duration],
                   "sourceWindow": [start_frame, start_frame + frame_count], "sampleRateHz": rate, "wavSha256": audio_sha256},
        "before": before, "after": after,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("musicxml", type=Path)
    parser.add_argument("package", type=Path)
    args = parser.parse_args()
    try:
        with args.musicxml.open("rb") as xml, args.package.open("rb") as package:
            report = review_native_region_tempo(xml.read(MAX_BYTES + 1), package.read(LIMITS.max_archive_bytes + 1))
    except (OSError, SdkError, TempoError) as error:
        parser.exit(2, json.dumps({"code": getattr(error, "code", "input-read"), "message": str(error)}) + "\n")
    print(json.dumps(report, ensure_ascii=True, indent=2))


if __name__ == "__main__":
    main()
