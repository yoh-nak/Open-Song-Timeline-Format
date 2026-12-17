# SPDX-License-Identifier: MIT
"""Create a DAWproject handoff containing one checked retained-audio region."""

import argparse
from io import BytesIO
import json
from pathlib import Path
import re
from xml.etree.ElementTree import Element, SubElement, tostring
from zipfile import ZipFile, ZipInfo

from ostf_sdk import SDK_VERSION
from ostfp_handoff_preview import (
    LIMITS, PRESET_LIMIT, RETAINED_RENDER_SUBJECT_NAMES, digest, inspect_preview, write_new_handoff_file,
)


WAVE_PATH = "audio/retained.wav"
RATE = 48000
OMISSIONS = {
    "muted-source-route": ("production.json", "/channels", "The muted source route stays in the OSTFP."),
    "native-devices-and-presets": ("production.json", "/devices", "Native devices and preset references stay in the OSTFP."),
    "score-and-tempo-map": (None, "", "The Score stays in the OSTFP. The retained clip uses absolute time."),
    "required-companion-documents": ("manifest.json", "/documents", "Reviewed companion documents stay in the OSTFP."),
    "editable-source-automation": ("production.json", "/automation", "The verified gain is baked into the retained WAV."),
}


def read_bounded(path, limit):
    with path.open("rb") as stream:
        data = stream.read(limit + 1)
    if len(data) > limit:
        raise ValueError(f"{path.name} exceeds the handoff input limit.")
    return data


def check_saved_route(project, measured_automation):
    production = json.loads(project.read_member("production.json").copy_bytes())
    channels = {channel["id"]: channel for channel in production["channels"]}
    source, retained, master = (channels[key] for key in ("source", "retained", "master"))
    if (set(channels) != {"source", "retained", "master"} or source["mute"] is not True
            or any(channel["mute"] or channel["solo"] or channel["pan"] != 0 or channel["gainDb"] != 0
                   or channel["audioChannels"] != 1 or channel["deviceIds"] or channel["sends"]
                   for channel in (retained, master))
            or retained["outputChannelId"] != master["id"] or master["kind"] != "master"
            or production.get("sidechains")):
        raise ValueError("Expected only the muted source and a unity mono retained route to the master.")
    saved_lanes = [lane["id"] for lane in production.get("automation", [])]
    baked_lanes = [measured_automation["laneId"]] if measured_automation is not None else []
    if saved_lanes != baked_lanes:
        raise ValueError("The saved automation must be accounted for in the checked PCM.")
    return baked_lanes


def audio_dawproject(tracks, *, application, title, comment, application_version=SDK_VERSION):
    """Write checked 48 kHz mono media as unity routes at absolute frame positions."""
    root = Element("Project", version="1.0")
    SubElement(root, "Application", name=application, version=application_version)
    structure = SubElement(root, "Structure")
    arrangement = SubElement(root, "Arrangement")
    lanes = SubElement(arrangement, "Lanes", timeUnit="seconds")
    for track_id, name, path, first_frame, frames, _ in tracks:
        time, duration = first_frame / RATE, frames / RATE
        if round(time * RATE) != first_frame or round((time + duration) * RATE) != first_frame + frames:
            raise ValueError("The DAWproject seconds cannot preserve the checked frame boundaries.")
        track = SubElement(structure, "Track", id=f"{track_id}-track", name=name, contentType="audio", loaded="true")
        channel = SubElement(track, "Channel", id=f"{track_id}-channel", role="regular",
                             destination="master-channel", audioChannels="1")
        SubElement(channel, "Mute", value="false")
        SubElement(channel, "Volume", unit="linear", value="1.0")
        track_lane = SubElement(lanes, "Lanes", track=f"{track_id}-track", timeUnit="seconds")
        clips = SubElement(track_lane, "Clips", timeUnit="seconds")
        clip = SubElement(clips, "Clip", time=str(time), duration=str(duration), contentTimeUnit="seconds",
                          playStart="0", playStop=str(duration), enable="true")
        audio = SubElement(clip, "Audio", channels="1", sampleRate=str(RATE), duration=str(duration), timeUnit="seconds")
        SubElement(audio, "File", path=path, external="false")
    master_track = SubElement(structure, "Track", id="master-track", name="Master", contentType="audio")
    master = SubElement(master_track, "Channel", id="master-channel", role="master", audioChannels="1")
    SubElement(master, "Volume", unit="linear", value="1.0")
    metadata = Element("MetaData")
    SubElement(metadata, "Title").text = title
    SubElement(metadata, "Comment").text = comment
    output = BytesIO()
    with ZipFile(output, "w") as bundle:
        bundle.writestr(ZipInfo("project.xml"), tostring(root, encoding="utf-8", xml_declaration=True))
        bundle.writestr(ZipInfo("metadata.xml"), tostring(metadata, encoding="utf-8", xml_declaration=True))
        for _, _, path, _, _, wav in tracks:
            bundle.writestr(ZipInfo(path), wav)
    return output.getvalue()


def dawproject_payload(wav, first_frame, frames, *, application_version=SDK_VERSION):
    return audio_dawproject(
        [("retained", "Retained audio", WAVE_PATH, first_frame, frames, wav)],
        application="OSTF SDK retained audio example", title="OSTF retained audio handoff",
        comment="One rendered region at its original absolute time. Keep the source OSTFP.",
        application_version=application_version,
    )


def prepare_handoff(source, receipt, preset=None, *, review=False,
                    expected_archive_sha256=None, expected_receipt_sha256=None, include_render_subjects=True,
                    application_version=SDK_VERSION):
    if len(source) > LIMITS.max_archive_bytes or len(receipt) > 65_536:
        return {"status": "refused", "code": "SDK.RESOURCE_LIMIT", "cause": "Handoff input exceeds the byte limit."}, None
    source, receipt = bytes(source), bytes(receipt)
    if expected_archive_sha256 is not None and digest(source) != expected_archive_sha256:
        return {"status": "refused", "code": "SDK.STALE_ARTIFACT", "targetId": "archive",
                "pointer": "/originalIdentity/sha256",
                "cause": "The archive changed since the previous assessment."}, None
    if expected_receipt_sha256 is not None and digest(receipt) != expected_receipt_sha256:
        return {"status": "refused", "code": "HANDOFF_RECEIPT_MISMATCH", "targetId": "receipt",
                "pointer": "/receipt", "cause": "The receipt changed since the previous assessment."}, None
    reviewed_receipt = receipt if expected_archive_sha256 is not None and expected_receipt_sha256 is not None else None
    subjects = json.loads(receipt)["subjects"]
    preview, wav, project = inspect_preview(source, subjects, subjects["coverage"], external_preset=preset,
                                           check_portable_render=True, reviewed_receipt_bytes=reviewed_receipt)
    if wav is None:
        return preview, None
    if preview.get("sampleRateHz", RATE) != RATE:
        return {"status": "refused", "code": "HANDOFF_DAWPROJECT_SAMPLE_RATE_UNSUPPORTED",
                "targetId": preview["targetId"], "memberPath": "dsp.json",
                "pointer": "/renderAlternatives/0/coverage", "sampleRateHz": preview["sampleRateHz"],
                "cause": "This DAWproject example is verified only for 48 kHz audio."}, None
    comparison = preview["portableRender"]
    baked_lanes = check_saved_route(project, comparison.get("automation"))
    clock = comparison["sourceClockBoundaries"]
    first, end = clock[0]["sampleFrame"], clock[-1]["sampleFrame"]
    bundle = dawproject_payload(wav, first, end - first, application_version=application_version)
    report = {
        "format": "OSTF-RetainedDawprojectHandoff-1",
        "archiveIdentity": project.original.identify().as_dict(),
        "receiptSha256": digest(receipt), "dawprojectSha256": digest(bundle),
        "wavePath": WAVE_PATH, "waveSha256": digest(wav), "pcmSha256": preview["pcmSha256"],
        "sourceTickCoverage": preview["coverage"], "targetFrameRange": [first, end], "sampleRateHz": RATE,
        "omitted": ["muted-source-route", "native-devices-and-presets", "score-and-tempo-map"],
    }
    if include_render_subjects:
        # inspect_preview has already compared every receipt subject with the opened OSTFP.
        report["retainedRenderSubjects"] = {name: subjects[name] for name in RETAINED_RENDER_SUBJECT_NAMES}
    if "suppliedPreset" in preview:
        report["suppliedPreset"] = preview["suppliedPreset"]
    if "reviewedRequiredCompanions" in preview:
        report["reviewedRequiredCompanions"] = preview["reviewedRequiredCompanions"]
        report["omitted"].append("required-companion-documents")
    if baked_lanes:
        report["bakedAutomationLaneIds"] = baked_lanes
        report["omitted"].append("editable-source-automation")
    return (review_handoff(report, project.score_path) if review else report), bundle


def review_handoff(report, score_path):
    losses = []
    for code in report["omitted"]:
        member, pointer, cause = OMISSIONS[code]
        loss = {"code": code, "memberPath": member if member is not None else score_path,
                "pointer": pointer, "cause": cause, "retainedInSource": True}
        if code == "required-companion-documents":
            loss["targetIds"] = [row["id"] for row in report["reviewedRequiredCompanions"]]
        if code == "editable-source-automation":
            loss["renderedIn"] = report["wavePath"]
            loss["targetIds"] = report["bakedAutomationLaneIds"]
        losses.append(loss)
    review = {"format": "OSTF-RetainedDawprojectReview-1", "status": "partial", "export": report, "losses": losses}
    canonical = json.dumps(review, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return {**review, "reviewSha256": digest(canonical)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    parser.add_argument("receipt", type=Path, help="Trusted report identifying the saved handoff subjects")
    parser.add_argument("destination", nargs="?", type=Path, help="New DAWproject ZIP file")
    parser.add_argument("--preview", action="store_true", help="Report the conversion and omissions without writing a file")
    parser.add_argument("--review-sha256", help="Require the SHA-256 reported by a reviewed preview")
    parser.add_argument("--external-preset", type=Path, help="Host-authorized bytes for the declared preset")
    parser.add_argument("--receipt-sha256", help="Expected SHA-256 of the original handoff report")
    parser.add_argument("--expected-archive-sha256", help="Expected SHA-256 of the reviewed source OSTFP")
    args = parser.parse_args()
    if args.preview == (args.destination is not None) or (args.preview and args.review_sha256 is not None):
        parser.error("Use --preview alone or provide a destination with an optional --review-sha256.")
    for flag, value in (("--receipt-sha256", args.receipt_sha256), ("--review-sha256", args.review_sha256),
                        ("--expected-archive-sha256", args.expected_archive_sha256)):
        if value is not None and re.fullmatch(r"[0-9a-f]{64}", value) is None:
            parser.error(f"{flag} must be 64 lowercase hexadecimal characters")
    try:
        receipt = read_bounded(args.receipt, 65536)
        if args.receipt_sha256 is not None and digest(receipt) != args.receipt_sha256:
            raise ValueError("HANDOFF_RECEIPT_MISMATCH")
        source = read_bounded(args.archive, LIMITS.max_archive_bytes)
        preset = read_bounded(args.external_preset, PRESET_LIMIT) if args.external_preset is not None else None
        reviewed = args.preview or args.review_sha256 is not None
        report, bundle = prepare_handoff(source, receipt, preset, review=reviewed,
                                         expected_archive_sha256=args.expected_archive_sha256,
                                         expected_receipt_sha256=args.receipt_sha256)
        if bundle is None:
            parser.exit(1, json.dumps(report) + "\n")
        if args.preview:
            print(json.dumps(report, indent=2))
            return
        if args.review_sha256 is not None:
            if report["reviewSha256"] != args.review_sha256:
                parser.exit(1, json.dumps({
                    "status": "refused", "code": "SDK.STALE_ARTIFACT", "pointer": "/reviewSha256",
                    "cause": "The conversion differs from the reviewed preview.",
                    "expectedReviewSha256": args.review_sha256, "actualReviewSha256": report["reviewSha256"],
                }) + "\n")
            report = report["export"]
        write_new_handoff_file(args.destination, bundle)
        print(json.dumps(report, indent=2))
    except (OSError, ValueError, KeyError) as error:
        parser.exit(1, f"{error}\n")


if __name__ == "__main__":
    main()
