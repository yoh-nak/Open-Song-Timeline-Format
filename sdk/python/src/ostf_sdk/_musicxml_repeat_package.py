"""Prepare and verify a MusicXML repeat candidate inside a bounded OSTFP."""

from fractions import Fraction
from hashlib import sha256
import json
from typing import Literal, NotRequired

from . import ByteSequence
from ._lite import ConversionResult
from ._musicxml import CORE_LIMIT
from ._musicxml_package import LIMITS, inspect_package_scope, open_tempo_project, rebuild_tempo_package, resolve_recording
from ._musicxml_repeat import (
    _RepeatPreviewFields, _apply_repeat_preview, _repeat_inputs, preview_musicxml_repeat, require, require_matching_repeat_preview,
    require_reviewed_repeat_inputs,
)


RECORDING_REVIEW_CHECKS = 100_000


class MusicXmlOstfpRepeatPreview(_RepeatPreviewFields):
    """Review a finite plan, its archive and the recorded audio it will visit."""

    kind: Literal["MusicXMLRepeatPackagePreview"]
    packageSha256: str
    changedMembers: list[str]
    recordingReview: NotRequired[dict[str, list[dict[str, object]]]]


def preview_bytes(report):
    return (json.dumps(report, indent=2) + "\n").encode("ascii")


def capture_repeat_package(package):
    require(isinstance(package, (bytes, bytearray)), "invalid-input", "Expected OSTFP package bytes.")
    require(len(package) <= LIMITS.max_archive_bytes, "input-limit", "The OSTFP input exceeds the archive size limit.")
    return bytes(package)


def recording_review(project, revised, documents, production, plan):
    regions = [] if production is None else production.get("audioRegions", [])
    require(regions, "companion-review", "Recording review needs at least one native recording.")
    document_path = documents[0]["path"]
    assets = {asset["id"]: asset for asset in production.get("assets", [])}
    channels = {channel["id"] for channel in production["channels"] if channel["kind"] == "audioTrack"}
    waves = {}
    recordings = []
    for region in regions:
        asset = assets.get(region["sourceAssetId"])
        require(asset is not None and region["channelId"] in channels,
                "companion-review", "Each recording needs a local source asset and an audio channel.")
        region_id, rate, wav_sha, start, duration, first, count = resolve_recording(
            project, document_path, region, asset, waves,
        )
        recordings.append({
            "regionId": region_id, "sourceTicks": [start, start + duration],
            "sourceWindow": [first, first + count], "sampleRateHz": rate, "wavSha256": wav_sha,
        })

    for asset_id, (_, _, original_digest) in waves.items():
        candidate_asset = revised.resolve_resource(document_path, "productionAsset", asset_id)
        require(candidate_asset.identify().sha256 == original_digest,
                "repeat-candidate-mismatch", "A recording changed in the candidate.")
    return {"recordings": recordings, "visits": recording_visits(revised, plan)}


def recording_visits(project, plan):
    visits = []
    performance_tick = 0
    visit_checks = RECORDING_REVIEW_CHECKS // len(plan["visits"])
    for visit in plan["visits"]:
        inspected = project.inspect_audio_visit(plan["id"], visit["id"], visit_checks)
        slices = []
        for row in inspected.slices:
            phase = row.phase
            require(phase.mode == "native" and phase.status == "integrated"
                    and phase.start is not None and phase.end is not None,
                    "unresolved-clock", "Every repeated recording slice needs an exact native source phase.")
            slices.append({
                "regionId": row.region_id, "sourceTicks": [row.start_tick, row.end_tick],
                "performanceTicks": [performance_tick + row.visit_start_tick, performance_tick + row.visit_end_tick],
                "idealSourceFrames": [str(Fraction(int(point.numerator), int(point.denominator)))
                                      for point in (phase.start, phase.end)],
                "exhaustion": phase.exhaustion,
            })
        visits.append({"visitId": visit["id"], "slices": slices})
        performance_tick += visit["sourceRange"]["duration"]
    return visits


def prepare_package(project, xml, mapping, plan_id, *, review_recordings):
    xml, score, mapping = _repeat_inputs(xml, project.score.original.copy_bytes(), mapping)
    preview = preview_musicxml_repeat(xml, score, mapping, plan_id=plan_id)
    members = []
    candidate = None
    if preview["action"] == "insert" or review_recordings:
        documents, production = inspect_package_scope(project, score, native_region_review=review_recordings)
    if preview["action"] == "insert":
        members = ["manifest.json", project.score_path, *(row["path"] for row in documents)]
    report = {
        **preview,
        "kind": "MusicXMLRepeatPackagePreview",
        "packageSha256": project.original.identify().sha256,
        "changedMembers": members,
    }
    if review_recordings:
        revised = _apply_repeat_preview(xml, score, mapping, plan_id=plan_id, preview=preview)
        candidate = project.original.copy_bytes() if revised == score else rebuild_tempo_package(project, revised, LIMITS)
        reopened = open_tempo_project(candidate, LIMITS)
        report["recordingReview"] = recording_review(project, reopened, documents, production, preview["plan"])
        require(len(preview_bytes(report)) <= CORE_LIMIT,
                "input-limit", "The recording preview exceeds the accepted report size.")
    return report, candidate


def preview_musicxml_ostfp_repeat(
    xml: bytes | bytearray, package: bytes | bytearray, mapping: bytes | bytearray, *,
    plan_id: str, review_recordings: bool = False,
) -> MusicXmlOstfpRepeatPreview:
    """Preview a repeat and the OSTFP member changes before approving it."""
    report, _ = prepare_package(open_tempo_project(capture_repeat_package(package), LIMITS), xml, mapping, plan_id,
                                review_recordings=review_recordings)
    return report


def stage_musicxml_ostfp_repeat(
    xml: bytes | bytearray, package: bytes | bytearray, mapping: bytes | bytearray, *,
    plan_id: str, accepted: MusicXmlOstfpRepeatPreview, review_recordings: bool = False,
    allow_omissions: bool = False,
) -> ConversionResult:
    """Stage an approved repeat without modifying the input OSTFP archive."""
    require(isinstance(accepted, dict), "repeat-preview-mismatch", "Supply the accepted OSTFP repeat preview.")
    require(type(allow_omissions) is bool, "invalid-input", "Expected a boolean omission policy.")
    package = capture_repeat_package(package)
    require(accepted.get("packageSha256") == sha256(package).hexdigest(),
            "package-changed", "The OSTFP bytes changed after preview.")
    project = open_tempo_project(package, LIMITS)
    xml, score, mapping = _repeat_inputs(xml, project.score.original.copy_bytes(), mapping)
    require_reviewed_repeat_inputs(xml, score, mapping, accepted)
    preview, reviewed_candidate = prepare_package(project, xml, mapping, plan_id, review_recordings=review_recordings)
    require_matching_repeat_preview(accepted, preview)
    losses = preview.get("diagnostics", [])
    report = {
        "scope": "repeat-plan",
        "source": {"format": "MusicXML", "version": "4.0", "sha256": preview["sourceSha256"], "byteLength": len(xml)},
        "base": {"format": "OSTFP", "version": "2.0.0", "sha256": preview["packageSha256"], "byteLength": len(package)},
        "embeddedCore": {"format": "OSTF", "version": "6.0.0", "path": project.score_path,
                         "sha256": preview["baseSha256"], "byteLength": len(score)},
        "mapping": {"sha256": preview["mappingSha256"], "byteLength": len(mapping)},
        "changedMembers": preview["changedMembers"],
        "losses": losses,
    }
    if losses and not allow_omissions:
        return ConversionResult("rejected", None, report)
    if reviewed_candidate is None:
        revised = _apply_repeat_preview(xml, score, mapping, plan_id=plan_id, preview=preview)
        reviewed_candidate = package if revised == score else rebuild_tempo_package(project, revised, LIMITS)
    candidate = ByteSequence.capture(reviewed_candidate, LIMITS.max_archive_bytes)
    report["output"] = {"format": "OSTFP", "version": "2.0.0", **candidate.identify().as_dict()}
    return ConversionResult("partial" if losses else "complete", candidate, report)
