# SPDX-License-Identifier: MIT
"""Replay a retained-audio DAWproject capture without the receiving host."""

import argparse
from importlib import import_module
from io import BytesIO
import json
from pathlib import Path
import re
from xml.etree.ElementTree import ParseError, fromstring
from zipfile import BadZipFile, ZipFile

from ostfp_handoff_preview import LIMITS, PRESET_LIMIT, mono_pcm16, write_new_handoff_file


EXPORT = import_module("export-retained-dawproject")
CAPTURE = import_module("check-retained-dawproject-capture")
UPGRADE = import_module("upgrade-retained-dawproject")
EVIDENCE = {
    "source.ostfp": LIMITS.max_archive_bytes,
    "receipt.json": 65536,
    "handoff.dawproject": 2_000_000,
    "export.json": 65536,
    "project-timeline.json": 65536,
    "receiving-timeline.json": 65536,
    "saved.project": LIMITS.max_expanded_bytes,
    "saved-media.wav": LIMITS.max_expanded_bytes,
    "reopened.wav": 2_000_000,
}
DEFAULT_AUDIO_PROFILE = b'{"mediaEncoding":"float32","mixdownEncoding":"float32","gainsDb":[-3,-3]}'


def audio_profile(raw):
    profile = json.loads(raw)
    if not isinstance(profile, dict) or set(profile) != {"mediaEncoding", "mixdownEncoding", "gainsDb"}:
        raise ValueError("Expected the media encoding, mixdown encoding and ordered channel gains.")
    if profile["mediaEncoding"] not in ("pcm16", "float32"):
        raise ValueError("Expected mono PCM16 or Float32 media.")
    gains = profile["gainsDb"]
    encoding = profile["mixdownEncoding"]
    if encoding == "pcm16" and gains == []:
        return profile, (("mono", None, None),)
    if (encoding != "float32" or not isinstance(gains, list) or len(gains) not in (1, 2)
            or any(type(gain) not in (int, float) or not -120 <= gain <= 24 for gain in gains)):
        raise ValueError("Expected exact PCM16 or Float32 with one or two declared route gains in dB.")
    channels = ("mono",) if len(gains) == 1 else ("left", "right")
    return profile, tuple((channel, gain, channel if len(gains) == 2 else None)
                          for channel, gain in zip(channels, gains, strict=True))


def replay_application_version(project):
    with ZipFile(BytesIO(project)) as archive:
        if archive.namelist().count("project.xml") != 1:
            raise ValueError("Expected one saved DAWproject XML member.")
        xml = UPGRADE.read_member(archive, "project.xml", 65536)
    if b"<!DOCTYPE" in xml or b"<!ENTITY" in xml:
        raise ValueError("Unsupported declarations in the saved project XML.")
    application, = fromstring(xml.decode("utf-8-sig")).findall("Application")
    version = application.get("version", "")
    if (application.get("name") != "OSTF SDK retained audio example" or len(version) > 64
            or not re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+(?:[-+.][0-9A-Za-z.+-]+)?", version)):
        raise ValueError("Expected the recorded version of the retained DAWproject exporter.")
    return version


def check_import_mode(host, embedded_wave, project_sha256):
    mode = host.get("inputMode")
    if mode not in ("dawproject", "audio-media", "native-resave"):
        raise ValueError("Expected a DAWproject import, checked audio import or native resave.")
    if mode == "audio-media" and host.get("inputWaveSha256") != EXPORT.digest(embedded_wave):
        raise CAPTURE.ReceivingHandoffError(
            "SDK.STALE_ARTIFACT", "The imported WAV does not identify the verified embedded retained audio.",
            project_sha256, member_path="receiving-timeline.json", target_id="retained-clip", pointer="/inputWaveSha256",
        )
    return mode


def verify(directory, *, expected_archive_sha256=None, expected_receipt_sha256=None):
    if (expected_archive_sha256 is None) != (expected_receipt_sha256 is None):
        raise ValueError("Supply both the reviewed archive and receipt SHA-256 values.")
    reviewed_source = expected_archive_sha256 is not None
    files = {name: EXPORT.read_bounded(directory / name, limit) for name, limit in EVIDENCE.items()}
    if not reviewed_source:
        files["source-reader.json"] = EXPORT.read_bounded(directory / "source-reader.json", 65536)
    for name, limit in (("preset.bin", PRESET_LIMIT), ("audio-profile.json", 4096), ("conversion-review.json", 65536)):
        try:
            files[name] = EXPORT.read_bounded(directory / name, limit)
        except FileNotFoundError:
            pass
    profile, channels = audio_profile(files.get("audio-profile.json", DEFAULT_AUDIO_PROFILE))
    has_review = "conversion-review.json" in files
    recorded_export = json.loads(files["export.json"])
    companions = recorded_export.get("reviewedRequiredCompanions")
    pins = {}
    if reviewed_source:
        pins = {"expected_archive_sha256": expected_archive_sha256, "expected_receipt_sha256": expected_receipt_sha256}
    elif companions:
        pins = {"expected_archive_sha256": recorded_export["archiveIdentity"]["sha256"],
                "expected_receipt_sha256": recorded_export["receiptSha256"]}
    original = files["handoff.dawproject"]
    export, bundle = EXPORT.prepare_handoff(
        files["source.ostfp"], files["receipt.json"], files.get("preset.bin"), review=has_review,
        include_render_subjects="retainedRenderSubjects" in recorded_export,
        application_version=replay_application_version(original), **pins,
    )
    if bundle is None:
        failure = CAPTURE.ReceivingHandoffError(
            export["code"], export.get("cause", "The original OSTFP cannot reproduce the handoff."),
            EXPORT.digest(original), member_path=export.get("memberPath"),
            target_id=export.get("targetId"), pointer=export.get("pointer"),
        )
        failure.report.update(export)
        raise failure
    if has_review:
        if export != json.loads(files["conversion-review.json"]):
            raise ValueError("The saved conversion review differs from the regenerated preview.")
        review_sha256 = export["reviewSha256"]
        export = export["export"]
    legacy_layout = original != bundle
    if legacy_layout:
        upgraded, _ = UPGRADE.upgrade(original)
        if upgraded != bundle:
            raise ValueError("The captured DAWproject differs from the regenerated handoff after track binding normalization.")
    expected_export = {**export, "dawprojectSha256": EXPORT.digest(original)}
    if expected_export != recorded_export:
        CAPTURE.verify_export_handoff(recorded_export, {**expected_export, "coverage": export["sourceTickCoverage"]},
                                      expected_export["dawprojectSha256"], export["targetFrameRange"])
        raise ValueError("The reported DAWproject differs from the regenerated handoff.")

    checked = CAPTURE.checked_handoff_bytes(
        original, files["project-timeline.json"], files.get("source-reader.json"),
        reviewed_export=expected_export if reviewed_source else None,
    )
    _, _, (first, end), reference, pcm = checked
    if profile["mediaEncoding"] == "pcm16":
        frames, saved_media = mono_pcm16(files["saved-media.wav"])
        identical = saved_media == pcm
    else:
        frames, saved_media = CAPTURE.float32_wave(files["saved-media.wav"], 1)
        identical = frames == end - first and CAPTURE.compare_float_render(saved_media, pcm, 0, 0, frames, 0) == (None, 0.0)
    if frames != end - first or not identical:
        raise ValueError("The host's saved media differs from the original clip PCM.")

    receiving = files["receiving-timeline.json"]
    host = json.loads(receiving)
    extent = host.get("exportFrameRange")
    mode = check_import_mode(host, reference, expected_export["dawprojectSha256"])
    if not isinstance(extent, list) or len(extent) != 2 or extent[0] != 0:
        raise ValueError("Expected a receiving mixdown starting at frame zero.")
    results = {}
    for channel, gain, float_channel in channels:
        result = CAPTURE.check_saved_capture(
            checked, files["saved.project"], files["reopened.wav"], 0, host["hostBuildDeclared"],
            receiving_timeline=receiving, handoff_bytes=files["export.json"], reviewed_source=reviewed_source,
            float_render_gain_db=gain, float_render_channel=float_channel,
            verified_render_subjects=expected_export.get("retainedRenderSubjects"),
        )
        if not result["matches"]:
            frame = result["firstDifferentTimelineFrame"]
            raise CAPTURE.ReceivingHandoffError(
                "HANDOFF_RENDER_CHANGED", f"The reopened {channel} channel differs at frame {frame}.",
                result["dawprojectSha256"], member_path="reopened.wav", target_id="retained-clip",
                timeline_frame=frame,
            )
        results[channel] = result

    scope = "direct-dawproject-retained-pcm-evidence-replay" if mode == "dawproject" else "retained-pcm-evidence-replay"
    report = {"scope": scope, "targetFrameRange": [first, end],
              "savedMediaSha256": EXPORT.digest(files["saved-media.wav"]), "channels": results}
    if mode == "audio-media":
        report["inputWaveSha256"] = host["inputWaveSha256"]
    if reviewed_source:
        report["sourceVerification"] = "reviewed-ostfp-and-receipt-replay"
        report["reviewedSource"] = {"archiveSha256": expected_archive_sha256, "receiptSha256": expected_receipt_sha256}
    if "audio-profile.json" in files:
        report["audioProfileSha256"] = EXPORT.digest(files["audio-profile.json"])
    if has_review:
        report["reviewSha256"] = review_sha256
    if legacy_layout:
        report["projectLayout"] = "legacy-clips-track-binding"
    return report, files


def saved_binding(report, files):
    project_sha = EXPORT.digest(files["saved.project"])
    channels = report["channels"]
    capture = next(iter(channels.values()))
    review = capture.get("retainedRenderReview", {})
    if "reviewedSource" not in report or review.get("status") != "verified":
        raise CAPTURE.ReceivingHandoffError(
            "HANDOFF_SOURCE_REVIEW_REQUIRED", "Supply the reviewed OSTFP, receipt and render subject identities.",
            capture["dawprojectSha256"], target_id="saved-project", pointer="/retainedRenderSubjects",
        )
    timeline = capture["receivingTimeline"]
    parent = timeline.get("previousSavedHostProjectSha256")
    transition = {"previousSavedHostProjectSha256": parent} if parent is not None else {}
    return {
        "format": "OSTF-RetainedDawprojectSavedBinding-1",
        "savedProject": {"sha256": project_sha, "byteLength": len(files["saved.project"])},
        "receivingTimelineSha256": timeline["receiptSha256"],
        **transition,
        "dawprojectSha256": capture["dawprojectSha256"],
        "source": report["reviewedSource"],
        "sampleRateHz": capture["sampleRateHz"],
        "targetFrameRange": report["targetFrameRange"],
        "savedMediaSha256": report["savedMediaSha256"],
        "reopenedWaveSha256": capture["exportWaveSha256"],
        "retainedRenderSubjects": review["subjects"],
    }


def check_saved_binding(record, expected):
    if not isinstance(record, dict) or record.keys() != expected.keys() or record.get("format") != expected["format"]:
        raise CAPTURE.ReceivingHandoffError(
            "SDK.INVALID_STRUCTURE", "Expected a saved receiving project binding.",
            expected["dawprojectSha256"], target_id="saved-project", pointer="",
        )
    # Canonical JSON also distinguishes booleans or floats from exact frame integers.
    for field in expected:
        if json.dumps(record[field], sort_keys=True) != json.dumps(expected[field], sort_keys=True):
            raise CAPTURE.ReceivingHandoffError(
                "SDK.STALE_ARTIFACT", "The saved binding differs from the verified receiving project.",
                expected["dawprojectSha256"], target_id="saved-project", pointer=f"/{field}",
            )


def verify_replacement(directory, binding_path, current, **source_review):
    """Recheck the previous native save and compare the retained clip contract."""
    previous_bytes = EXPORT.read_bounded(binding_path, 65536)
    previous_record = json.loads(previous_bytes)
    if isinstance(previous_record, dict) and "source" in previous_record and previous_record["source"] != current["source"]:
        raise CAPTURE.ReceivingHandoffError(
            "SDK.STALE_ARTIFACT", "The previous binding identifies a different OSTFP or receipt.",
            current["dawprojectSha256"], target_id="saved-project", pointer="/source",
        )
    previous_report, previous_files = verify(directory, **source_review)
    previous = saved_binding(previous_report, previous_files)
    check_saved_binding(previous_record, previous)
    parent = current.get("previousSavedHostProjectSha256")
    if parent is not None and parent != previous["savedProject"]["sha256"]:
        raise CAPTURE.ReceivingHandoffError(
            "SDK.STALE_ARTIFACT", "The edit and resave report refers to a different previous native save.",
            current["dawprojectSha256"], target_id="saved-project", pointer="/previousSavedHostProjectSha256",
        )

    # Each capture has already checked rendered audio against the source clip.
    # Native project, stored media and mixdown encodings may differ across hosts.
    for field in ("retainedRenderSubjects", "sampleRateHz", "targetFrameRange"):
        if previous[field] != current[field]:
            raise CAPTURE.ReceivingHandoffError(
                "SDK.STALE_ARTIFACT", "The replacement does not preserve the reviewed retained render.",
                current["dawprojectSha256"], target_id="saved-project", pointer=f"/{field}",
            )
    return {"status": "verified", "previousBindingSha256": EXPORT.digest(previous_bytes),
            "previousSavedProject": previous["savedProject"]}


def verify_pair(primary, peer, **source_review):
    captures = {"primary": verify(primary, **source_review), "peer": verify(peer, **source_review)}
    hosts = {}
    identity = None
    subjects = {}
    for role, (result, files) in captures.items():
        timeline = json.loads(files["receiving-timeline.json"])
        if timeline.get("inputMode", "dawproject") != "dawproject":
            raise ValueError("A second direct import needs a DAWproject import capture.")
        host = timeline["hostBuildDeclared"]
        if not isinstance(host, str) or not host.strip() or host in hosts:
            raise ValueError("Supply two distinct receiving host identities.")
        export = json.loads(files["export.json"])
        project_digest = export.pop("dawprojectSha256")
        if "retainedRenderSubjects" in export:
            subjects[role] = export.pop("retainedRenderSubjects")
        normalized, _ = UPGRADE.upgrade(files["handoff.dawproject"])
        common = {**export, "normalizedDawprojectSha256": EXPORT.digest(normalized)}
        if identity is not None and common != identity:
            raise ValueError("The receiving hosts did not use the same source, rendered audio and normalized arrangement.")
        identity = common
        hosts[host] = {"role": role, "openedDawprojectSha256": project_digest, **result}
    if len(subjects) == len(captures):
        if subjects["primary"] != subjects["peer"]:
            raise ValueError("The retained render subjects differ between receiving hosts.")
        identity["retainedRenderSubjects"] = subjects["primary"]
    report = {"scope": "same-retained-dawproject-arrangement-two-hosts", "handoff": identity, "hosts": hosts}
    reviewed = captures["primary"][0].get("reviewedSource")
    if reviewed is not None:
        report["reviewedSource"] = reviewed
    return report, {f"{role}/{name}": data for role, (_, files) in captures.items() for name, data in files.items()}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument("--peer", type=Path, help="Compare another host's verified direct import")
    parser.add_argument("--expected-archive-sha256", help="Previously reviewed source OSTFP SHA-256")
    parser.add_argument("--receipt-sha256", help="Previously reviewed receipt SHA-256")
    binding = parser.add_mutually_exclusive_group()
    binding.add_argument("--retain", type=Path)
    binding.add_argument("--save-binding", type=Path, help="Save a new binding for the verified native project")
    binding.add_argument("--reopen-binding", type=Path, help="Verify a saved binding against the replayed evidence")
    parser.add_argument("--previous-save", nargs=2, type=Path, metavar=("EVIDENCE", "BINDING"),
                        help="Replay and compare the previous native save and its binding")
    args = parser.parse_args()
    if args.previous_save and args.save_binding is None:
        parser.error("--previous-save requires --save-binding.")
    if (args.save_binding is not None or args.reopen_binding is not None) and args.peer is not None:
        parser.error("A saved binding applies to a single receiving project.")
    review = {}
    if args.expected_archive_sha256 is not None or args.receipt_sha256 is not None:
        review = {"expected_archive_sha256": args.expected_archive_sha256, "expected_receipt_sha256": args.receipt_sha256}
    try:
        report, files = (verify_pair(args.directory, args.peer, **review) if args.peer
                         else verify(args.directory, **review))
        if args.save_binding is not None or args.reopen_binding is not None:
            record = saved_binding(report, files)
            if args.save_binding is not None:
                if "previousSavedHostProjectSha256" in record and not args.previous_save:
                    raise CAPTURE.ReceivingHandoffError(
                        "HANDOFF_PREVIOUS_SAVE_REQUIRED", "Supply the verified previous save and binding.",
                        record["dawprojectSha256"], target_id="saved-project", pointer="/previousSavedHostProjectSha256",
                    )
                if args.previous_save:
                    report["replacementReview"] = verify_replacement(*args.previous_save, record, **review)
                try:
                    write_new_handoff_file(args.save_binding, (json.dumps(record, indent=2) + "\n").encode("utf-8"))
                except FileExistsError as error:
                    raise CAPTURE.ReceivingHandoffError(
                        "HANDOFF_OUTPUT_EXISTS", "Choose a new path for the saved binding.",
                        record["dawprojectSha256"], target_id="saved-project",
                    ) from error
            else:
                check_saved_binding(json.loads(EXPORT.read_bounded(args.reopen_binding, 65536)), record)
            report["savedBinding"] = {"status": "saved" if args.save_binding is not None else "verified",
                                      "savedProject": record["savedProject"]}
        if args.retain is not None:
            args.retain.mkdir()
            for name, data in files.items():
                destination = args.retain / name
                destination.parent.mkdir(exist_ok=True)
                destination.write_bytes(data)
        print(json.dumps(report, indent=2))
    except CAPTURE.ReceivingHandoffError as error:
        parser.exit(1, json.dumps(error.report) + "\n")
    except (BadZipFile, KeyError, OSError, ParseError, TypeError, ValueError) as error:
        parser.exit(1, f"{error}\n")


if __name__ == "__main__":
    main()
