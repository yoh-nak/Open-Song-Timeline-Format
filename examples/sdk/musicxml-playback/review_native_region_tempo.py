"""Review the effect of a MusicXML initial tempo on native recordings in OSTFP."""

import argparse
from fractions import Fraction
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
import re
from wave import Error as WaveError, open as open_wave

from ostf_sdk import SdkError
from ostf_sdk._json import parse_json
from ostf_sdk._package import _source_tempos

from read_initial_tempo import MAX_BYTES, TempoError, read_initial_tempo
from stage_ostfp_initial_tempo import LIMITS, inspect_package_scope, open_tempo_project


ACCEPTANCE_KIND = "OSTF-Native-Region-Tempo-Review-Acceptance"
MULTIPLE_ACCEPTANCE_KIND = "OSTF-Native-Recordings-Tempo-Review-Acceptance"
REVIEW_IDENTITIES = ("packageSha256", "baseSha256", "sourceSha256")
SHA256 = re.compile(r"[a-f0-9]{64}")
ACCEPTANCE_MAX_BYTES = 4096


def resolve_recording(project, path, region, asset, waves):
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

    if asset["id"] not in waves:
        waves[asset["id"]] = read_recording_wave(project, path, asset)
    rate, frames, audio_sha256 = waves[asset["id"]]
    if start_frame + frame_count > frames:
        raise TempoError("recording-wave", "The recording's declared window exceeds the available WAVE samples.")
    return region["id"], rate, audio_sha256, start_tick, duration, start_frame, frame_count


def read_recording_wave(project, path, asset):
    audio = project.resolve_resource(path, "productionAsset", asset["id"]).copy_bytes()
    try:
        with open_wave(BytesIO(audio), "rb") as wav:
            rate, frames, channels = wav.getframerate(), wav.getnframes(), wav.getnchannels()
            payload_size = len(wav.readframes(frames))
            expected_size = frames * wav.getsampwidth() * channels
    except (WaveError, EOFError) as error:
        raise TempoError("recording-wave", "The recording asset could not be read as PCM WAVE.") from error
    if ((rate, frames, channels) != (asset["sampleRateHz"], asset["frameCount"], asset["audioChannels"])
            or payload_size != expected_size):
        raise TempoError("recording-wave", "WAVE metadata or available samples differ from the declared recording.")
    return rate, frames, sha256(audio).hexdigest()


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


def review_recordings(xml, package, *, limits, multiple):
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

    documents, production = inspect_package_scope(project, original.copy_bytes(), native_region_review=True)
    regions = [] if production is None else production.get("audioRegions", [])
    assets = [] if production is None else production.get("assets", [])
    if multiple and not regions:
        raise TempoError("companion-review", "Review requires at least one native recording region.")
    if not multiple and (len(regions) != 1 or len(assets) != 1):
        raise TempoError("companion-review", "Review requires exactly one recording region and its one local Production asset.")
    assets_by_id = {asset["id"]: asset for asset in assets}
    audio_channels = {channel["id"] for channel in production["channels"] if channel["kind"] == "audioTrack"}
    if len(assets_by_id) != len(assets) or len({region["id"] for region in regions}) != len(regions):
        raise TempoError("companion-review", "Recording region and asset IDs must be unique.")
    waves = {}
    comparisons = []
    proposed_tempos = [(0, bpm), *tempos[1:]]
    for region in regions:
        asset = assets_by_id.get(region["sourceAssetId"])
        if asset is None or region["channelId"] not in audio_channels:
            raise TempoError("companion-review", "Each region must identify a Production audio track and local source asset.")
        region_id, rate, audio_sha256, start_tick, duration, start_frame, frame_count = resolve_recording(
            project, documents[0]["path"], region, asset, waves,
        )
        ticks = [start_tick, start_tick + duration]
        args = (project.score.ppq, *ticks, start_frame, frame_count, rate)
        comparisons.append({
            "region": {"id": region_id, "sourceTicks": ticks, "sourceWindow": [start_frame, start_frame + frame_count],
                       "sampleRateHz": rate, "wavSha256": audio_sha256},
            "before": timing(tempos, *args),
            "after": timing(proposed_tempos, *args),
        })
        if multiple:
            comparisons[-1]["region"]["channelId"] = region["channelId"]
    report = {
        "disposition": "review-required",
        "comparisonPolicy": "keep-source-ticks-and-frame-window",
        "packageSha256": project.original.identify().sha256,
        "baseSha256": original.identify().sha256,
        "sourceSha256": sha256(xml).hexdigest(),
        "tempo": {"beforeQuarterBpm": str(tempos[0][1]), "afterQuarterBpm": str(bpm),
                  "selectedFrom": proposed["selectedFrom"], "location": proposed["location"]},
    }
    return {**report, "recordings": comparisons} if multiple else {**report, **comparisons[0]}


def review_native_region_tempo(xml, package, *, limits=LIMITS, multiple=False):
    report = review_recordings(xml, package, limits=limits, multiple=multiple)
    canonical = json.dumps(report, ensure_ascii=True, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return {**report, "reviewSha256": sha256(canonical).hexdigest()}


def acceptance_record(review, *, multiple=False):
    audio = (
        {"recordingWavSha256": [entry["region"]["wavSha256"] for entry in review["recordings"]]}
        if multiple else {"wavSha256": review["region"]["wavSha256"]}
    )
    return {
        "kind": MULTIPLE_ACCEPTANCE_KIND if multiple else ACCEPTANCE_KIND,
        "version": "1",
        "decision": "accept-reviewed-timing",
        **{key: review[key] for key in REVIEW_IDENTITIES},
        **audio,
        "reviewSha256": review["reviewSha256"],
    }


def accept_native_region_tempo(xml, package, expected_review_sha256, *, limits=LIMITS, multiple=False):
    """Return a record of the caller's explicit acceptance of exact reviewed timing."""
    if not isinstance(expected_review_sha256, str) or not SHA256.fullmatch(expected_review_sha256):
        raise TempoError("invalid-acceptance", "Supply the complete SHA-256 of the review being accepted.")
    report = review_native_region_tempo(xml, package, limits=limits, multiple=multiple)
    if expected_review_sha256 != report["reviewSha256"]:
        raise TempoError("review-changed", "The current inputs do not produce the accepted timing review.")
    return acceptance_record(report, multiple=multiple)


def verify_native_region_acceptance(xml, package, receipt, *, limits=LIMITS, multiple=False):
    """Verify the saved acceptance against a freshly computed review."""
    kind = MULTIPLE_ACCEPTANCE_KIND if multiple else ACCEPTANCE_KIND
    fixed = {"kind": kind, "version": "1", "decision": "accept-reviewed-timing"}
    hashes = (*REVIEW_IDENTITIES, "reviewSha256")
    audio_key = "recordingWavSha256" if multiple else "wavSha256"
    if (not isinstance(receipt, dict) or receipt.keys() != {*fixed, *hashes, audio_key}
            or any(receipt[key] != value for key, value in fixed.items())
            or any(not isinstance(receipt[key], str) or not SHA256.fullmatch(receipt[key]) for key in hashes)):
        raise TempoError("invalid-acceptance", "The acceptance record has an invalid shape or digest.")
    audio = receipt[audio_key] if multiple else [receipt[audio_key]]
    if not isinstance(audio, list) or not audio or any(not isinstance(pin, str) or not SHA256.fullmatch(pin) for pin in audio):
        raise TempoError("invalid-acceptance", "The acceptance record requires valid WAV digests in recording order.")
    if len(xml) > MAX_BYTES or len(package) > limits.max_archive_bytes:
        raise TempoError("input-limit", "The MusicXML or OSTFP input exceeds the review limits.")
    if receipt["packageSha256"] != sha256(package).hexdigest() or receipt["sourceSha256"] != sha256(xml).hexdigest():
        raise TempoError("review-changed", "The package or MusicXML bytes changed after timing acceptance.")
    report = review_native_region_tempo(xml, package, limits=limits, multiple=multiple)
    if receipt != acceptance_record(report, multiple=multiple):
        raise TempoError("review-changed", "A digest in the acceptance record differs from the current timing review.")
    return report


def read_acceptance(path, *, max_bytes=ACCEPTANCE_MAX_BYTES):
    with path.open("rb") as record:
        encoded = record.read(max_bytes + 1)
    if len(encoded) > max_bytes:
        raise TempoError("invalid-acceptance", "The acceptance record exceeds the input limit.")
    return parse_json(encoded)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("musicxml", type=Path)
    parser.add_argument("package", type=Path)
    decision = parser.add_mutually_exclusive_group()
    decision.add_argument("--accept-review-sha256")
    decision.add_argument("--verify-acceptance", type=Path)
    parser.add_argument("--all-recordings", action="store_true", help="Review or verify acceptance for all native recordings.")
    args = parser.parse_args()
    try:
        with args.musicxml.open("rb") as xml, args.package.open("rb") as package:
            source = xml.read(MAX_BYTES + 1)
            archive = package.read(LIMITS.max_archive_bytes + 1)
        if args.accept_review_sha256 is not None:
            result = accept_native_region_tempo(source, archive, args.accept_review_sha256, multiple=args.all_recordings)
        elif args.verify_acceptance is not None:
            max_bytes = LIMITS.max_expanded_bytes if args.all_recordings else ACCEPTANCE_MAX_BYTES
            receipt = read_acceptance(args.verify_acceptance, max_bytes=max_bytes)
            result = verify_native_region_acceptance(source, archive, receipt, multiple=args.all_recordings)
        else:
            result = review_native_region_tempo(source, archive, multiple=args.all_recordings)
    except (OSError, SdkError, TempoError) as error:
        parser.exit(2, json.dumps({"code": getattr(error, "code", "input-read"), "message": str(error)}) + "\n")
    print(json.dumps(result, ensure_ascii=True, indent=2))


if __name__ == "__main__":
    main()
