# SPDX-License-Identifier: MIT
"""Select native state or retained audio independently for each reviewed frozen track."""

from argparse import ArgumentParser
from importlib import import_module
from io import BytesIO
import json
from pathlib import Path
import re
import wave
from zipfile import ZipFile

from ostf_sdk import (
    OstfpLimits, SdkError, inspect_draft_ostfp_track_freezes, inspect_edition_ostfp,
    stage_draft_track_unfreeze_all,
)
from ostfp_handoff_preview import write_new_handoff_file
from preset_map_inputs import MAX_MAP, read_bounded

fallback = import_module("check-instrument-preset-map-fallback")
LIMITS = OstfpLimits(max_archive_bytes=2_000_000, max_expanded_bytes=2_000_000, max_members=64)
REVIEW_FORMAT = "OSTF-FrozenTrackReceiveReview-1"
RESTORE_FORMAT = "OSTF-FrozenTrackNativeRestore-1"
AUDITION_TOLERANCE = 1


class UnsupportedMixer(SdkError):
    def __init__(self, cause, member_path, pointer, target_id=None):
        super().__init__("SDK.UNSUPPORTED_FORMAT", cause, pointer=pointer)
        self.member_path = member_path
        self.target_id = target_id


class MissingRendererInventory(SdkError):
    def __init__(self, pointer, channel_id, renderer):
        super().__init__("SDK.UNSUPPORTED_FORMAT", "No completed scan covers this renderer format.", pointer=pointer)
        self.channel_id = channel_id
        self.renderer = renderer


def plan_mixer(production, member_path, frozen_channels):
    for field in ("audioRegions", "audioModel", "audioTakeGroups", "automation", "sidechainConnections"):
        if production.get(field):
            raise UnsupportedMixer("The receiver cannot project this Production Session feature.", member_path, f"/{field}")
    channels = production["channels"]
    masters = [row for row in channels if row["kind"] == "master"]
    buses = [row for row in channels if row["kind"] == "bus"]
    if len(masters) != 1 or len(buses) > 1 or len(channels) != len(frozen_channels) + len(masters) + len(buses):
        raise UnsupportedMixer("Expected the frozen tracks, one master and at most one bus.", member_path, "/channels")
    master_id = masters[0]["id"]
    bus_id = buses[0]["id"] if buses else None
    rows = []
    for index, row in enumerate(channels):
        channel_id = row["id"]
        pointer = f"/channels/{index}"
        kind = row["kind"]
        if channel_id in frozen_channels:
            if kind != "track":
                raise UnsupportedMixer("Expected a frozen Score track.", member_path, pointer, channel_id)
            allowed_outputs = (master_id, bus_id) if bus_id is not None else (master_id,)
        elif kind == "bus":
            allowed_outputs = (master_id,)
        elif kind == "master":
            allowed_outputs = (None,)
        else:
            raise UnsupportedMixer("The channel has no reviewed source.", member_path, pointer, channel_id)
        output = row.get("outputChannelId")
        if output not in allowed_outputs:
            raise UnsupportedMixer("Expected a direct route to the saved bus or master.", member_path,
                                   f"{pointer}/outputChannelId", channel_id)
        if (row["audioChannels"] != 2 or row["pan"] or row["mute"] or row["solo"] or row["soloSafe"]
                or (kind != "track" and row["deviceIds"])):
            raise UnsupportedMixer("The receiver supports stereo static gain with no downstream devices.",
                                   member_path, pointer, channel_id)
        planned = {"channelId": channel_id, "kind": kind, "outputChannelId": output, "gainDb": row["gainDb"]}
        sends = row.get("sends", [])
        if sends:
            if (kind != "track" or bus_id is None or len(sends) != 1
                    or sends[0]["targetChannelId"] != bus_id):
                raise UnsupportedMixer("A frozen track can project one send to the saved bus.", member_path,
                                       f"{pointer}/sends", channel_id)
            send, = sends
            planned["send"] = {key: send[key] for key in ("id", "targetChannelId", "gainDb", "preFader", "enabled")}
        rows.append(planned)
    if bus_id is not None and not any(row["outputChannelId"] == bus_id or "send" in row for row in rows):
        raise UnsupportedMixer("The saved bus has no frozen input.", member_path, "/channels", bus_id)
    if bus_id is not None or any(row["gainDb"] for row in rows):
        return {"memberPath": member_path, "sourceTap": "preFader", "channels": rows}
    return None


def compare_native_audition(expected_wav, observed_wav, frames, rate, pointer="/nativeAudition"):
    def pcm(data):
        try:
            with wave.open(BytesIO(data), "rb") as header:
                if header.getparams()[:4] != (2, 3, rate, frames):
                    raise SdkError("SDK.UNSUPPORTED_FORMAT", "Expected stereo PCM24 with the reviewed sample rate and duration.",
                                   pointer=pointer)
                payload = header.readframes(frames)
        except (wave.Error, EOFError) as error:
            raise SdkError("SDK.INVALID_DOCUMENT", "Expected a valid native audition WAV.", pointer=pointer) from error
        if len(payload) != frames * 6:
            raise SdkError("SDK.INVALID_DOCUMENT", "The native audition has incomplete PCM.", pointer=pointer)
        return payload

    first, peak = None, 0
    expected, observed = pcm(expected_wav), pcm(observed_wav)
    for offset in range(0, len(expected), 3):
        a = int.from_bytes(expected[offset:offset + 3], "little", signed=True)
        b = int.from_bytes(observed[offset:offset + 3], "little", signed=True)
        delta = abs(a - b)
        peak = max(peak, delta)
        if first is None and delta > AUDITION_TOLERANCE:
            first = offset // 3
    if first is None:
        raise SdkError("SDK.INVALID_DOCUMENT", "The audition matches the reviewed render within tolerance.",
                       pointer=pointer)
    frame, channel = divmod(first, 2)
    return {"firstDifferentFrame": frame, "firstDifferentChannel": channel, "maxAbsolutePcm24Difference": peak,
            "absoluteTolerancePcm24": AUDITION_TOLERANCE, "sampleRateHz": rate, "frameCount": frames}


def index_restore_attempts(attempts, reviewed, retained, fingerprint, review_sha256, *, legacy):
    by_channel = {}
    for index, (receipt_bytes, expected_digest, audition) in enumerate(attempts):
        pointer = "/restoreReceipt" if legacy else f"/restoreAttempts/{index}/receipt"
        audition_pointer = "/nativeAudition" if legacy else f"/restoreAttempts/{index}/audition"
        if fallback.digest(receipt_bytes) != expected_digest:
            raise SdkError("SDK.STALE_ARTIFACT", "The native restore receipt has changed.", pointer=pointer)
        receipt = fallback.load_json(receipt_bytes)
        if (not isinstance(receipt, dict) or receipt.get("format") != RESTORE_FORMAT
                or receipt.get("status") not in ("state-refused", "state-readback-mismatch", "audition-mismatch")
                or not isinstance(receipt.get("channelId"), str) or receipt["channelId"] not in reviewed
                or receipt["channelId"] in retained or receipt["channelId"] in by_channel):
            raise SdkError("SDK.INVALID_DOCUMENT", "Expected one failed native restoration per reviewed channel.",
                           pointer=pointer)
        if receipt.get("archiveSha256") != fingerprint or receipt.get("reviewSha256") != review_sha256:
            raise SdkError("SDK.STALE_ARTIFACT", "The native restore receipt refers to a different reviewed project.",
                           pointer=pointer)
        if (audition is not None) != (receipt["status"] == "audition-mismatch"):
            raise SdkError("SDK.INVALID_ARGUMENT", "Supply the native audition only with an audition mismatch receipt.",
                           pointer=audition_pointer)
        if audition is not None and len(audition) > LIMITS.max_expanded_bytes:
            raise SdkError("SDK.RESOURCE_LIMIT", "The native audition exceeds the receiver's byte limit.",
                           pointer=audition_pointer)
        by_channel[receipt["channelId"]] = (receipt, expected_digest, audition, pointer, audition_pointer)
    return by_channel


def prepare(source, review_bytes, review_sha256, inventories, *, retain_channels=(),
            restore_receipt=None, native_audition=None, restore_attempts=(), external_assets=None, external_presets=None):
    if fallback.digest(review_bytes) != review_sha256:
        raise SdkError("SDK.STALE_ARTIFACT", "The review has changed.", pointer="/review")
    review = fallback.load_json(review_bytes)
    fingerprint = fallback.digest(source)
    if review["format"] != REVIEW_FORMAT or review["archiveSha256"] != fingerprint:
        raise SdkError("SDK.STALE_ARTIFACT", "The reviewed frozen project differs from the input.", pointer="/archive")
    external = {"external_assets": external_assets} if external_assets is not None else {}
    inspection = inspect_draft_ostfp_track_freezes(source, LIMITS, **external)
    saved = {entry.declaration.channel_id: entry for entry in inspection.records}
    reviewed = {entry["channelId"]: (index, entry) for index, entry in enumerate(review["tracks"])}
    if (not saved or len(saved) != len(inspection.records) or len(reviewed) != len(review["tracks"])
            or set(saved) != set(reviewed)):
        raise SdkError("SDK.INVALID_STRUCTURE", "The review must bind every frozen channel exactly once.", pointer="/tracks")
    retained = set()
    for index, channel in enumerate(retain_channels):
        if not isinstance(channel, str) or channel not in reviewed or channel in retained:
            raise SdkError("SDK.INVALID_ARGUMENT", "Select a unique reviewed frozen channel.",
                           pointer=f"/retainChannels/{index}")
        retained.add(channel)
    presets = {}
    for index, (channel, identifier) in enumerate((external_presets or {}).items()):
        pointer = f"/externalPresets/{index}"
        if channel not in reviewed or channel in retained or not isinstance(identifier, str) or not identifier:
            raise SdkError("SDK.INVALID_ARGUMENT", "Select a reviewed native channel and an external asset ID.",
                           pointer=pointer)
        presets[channel] = (identifier, pointer)
    if restore_attempts and (restore_receipt is not None or native_audition is not None):
        raise SdkError("SDK.INVALID_ARGUMENT", "Use one form of native restore evidence.", pointer="/restoreAttempts")
    if restore_receipt is None and native_audition is not None:
        raise SdkError("SDK.INVALID_ARGUMENT", "Supply the native audition with its receipt.", pointer="/nativeAudition")
    attempts = restore_attempts
    if restore_receipt is not None:
        attempts = ((*restore_receipt, native_audition),)
    refused = index_restore_attempts(attempts, reviewed, retained, fingerprint, review_sha256,
                                     legacy=restore_receipt is not None)

    candidate = stage_draft_track_unfreeze_all(source, LIMITS, expected_project_sha256=fingerprint, **external)
    project = inspect_edition_ostfp(candidate.output.copy_bytes(), LIMITS, **external)
    score = project.score.original.copy_bytes()
    production = fallback.load_json(project.read_member(inspection.production_path).copy_bytes())
    manifest = fallback.load_json(project.read_member("manifest.json").copy_bytes())
    if any(row["role"] in ("dsp", "expression") for row in manifest["documents"]):
        raise UnsupportedMixer("The receiver cannot project DSP or Expression companion processing.",
                               "manifest.json", "/documents")
    preset_ids = {row["id"] for row in manifest.get("externalAssets", []) if row["purpose"] == "pluginPreset"}
    mixer = plan_mixer(production, inspection.production_path, saved)
    track_ids = {channel["id"]: channel.get("trackId") for channel in production["channels"]}
    files = {"score.ostf": score}
    results = []
    for index, (channel, entry) in enumerate(saved.items(), start=1):
        review_index, approved = reviewed[channel]
        pointer = f"/tracks/{review_index}"
        declaration = entry.declaration
        if (declaration.issues or entry.issues or entry.expected_frame_count != entry.observed_frame_count
                or approved["renderId"] != declaration.render_asset_id or approved["endTick"] != declaration.end_tick
                or approved["inputSha256"] != declaration.input_project_sha256):
            raise SdkError("SDK.STALE_ARTIFACT", "The saved render coverage differs from review.", pointer=pointer)
        slots = project.inspect_production_device_chain(channel)
        if (not track_ids.get(channel) or len(slots) != 1 or slots[0].role != "instrument"
                or not slots[0].enabled or slots[0].bypass
                or not slots[0].plugin or slots[0].state is None or slots[0].state.status != "bound"):
            raise SdkError("SDK.UNSUPPORTED_FORMAT", "Expected one bound native instrument on a Score track.", pointer=pointer)
        slot, = slots
        renderer = {"kind": slot.plugin["format"], "id": slot.plugin["pluginId"]}
        wav = project.resolve_resource(inspection.production_path, "productionAsset", declaration.render_asset_id)
        if (approved["renderer"] != renderer or approved["stateSha256"] != slot.state_bytes.identify().sha256
                or approved["waveSha256"] != wav.identify().sha256):
            raise SdkError("SDK.STALE_ARTIFACT", "The reviewed instrument or render bytes differ.", pointer=pointer)
        inventory = inventories.get(renderer["kind"])
        if inventory is None:
            if channel not in retained:
                raise MissingRendererInventory(pointer, channel, renderer)
            discovery = {"status": "not-scanned", "renderer": renderer}
        else:
            discovery = fallback.renderer_availability(inventory, renderer)
        rejected = channel in refused
        if rejected:
            refusal, expected_digest, audition, refusal_pointer, audition_pointer = refused[channel]
        state_identity = {"assetId": slot.state.asset_id, **slot.state_bytes.identify().as_dict()}
        if rejected and (discovery["status"] != "listed" or refusal.get("renderer") != renderer
                         or refusal.get("inventorySha256") != discovery["inventorySha256"]
                         or refusal.get("state") != state_identity):
            raise SdkError("SDK.STALE_ARTIFACT", "The refusal must identify the listed renderer, inventory and saved state.",
                           pointer=refusal_pointer)
        if rejected and refusal["status"] == "state-readback-mismatch":
            readback = refusal.get("readbackState")
            if (not isinstance(readback, dict) or set(readback) != {"sha256", "byteLength"}
                    or not isinstance(readback["sha256"], str) or not re.fullmatch(r"[0-9a-f]{64}", readback["sha256"])
                    or type(readback["byteLength"]) is not int or readback["byteLength"] < 1
                    or readback["sha256"] == state_identity["sha256"]):
                raise SdkError("SDK.INVALID_DOCUMENT", "Expected a distinct, observed native state identity.",
                               pointer=f"{refusal_pointer}/readbackState")
        with wave.open(BytesIO(wav.copy_bytes()), "rb") as header:
            rate = header.getframerate()
        audition_result = None
        if rejected and refusal["status"] == "audition-mismatch":
            observation = {"waveSha256": fallback.digest(audition), "tap": "preFader", "startFrame": 0}
            saved_readback = {"sha256": state_identity["sha256"], "byteLength": state_identity["byteLength"]}
            stated = refusal.get("audition")
            if (stated != observation or type(stated["startFrame"]) is not int
                    or refusal.get("readbackState") != saved_readback):
                raise SdkError("SDK.STALE_ARTIFACT", "The audition must identify the supplied WAV and matching saved state.",
                               pointer=f"{refusal_pointer}/audition")
            audition_result = {**observation, "reviewedWaveSha256": approved["waveSha256"],
                               **compare_native_audition(wav.copy_bytes(), audition,
                                                         entry.observed_frame_count, rate, audition_pointer)}
        native = discovery["status"] == "listed" and channel not in retained and not rejected
        path = f"tracks/{index}.{'bin' if native else 'wav'}"
        asset = slot.state_bytes if native else wav
        files[path] = asset.copy_bytes()
        result = {"channelId": channel, "trackId": track_ids[channel], "deviceId": slot.device_id,
                  "selection": "native-state" if native else "retained-audio", "nativeDiscovery": discovery,
                  "sourceTickRange": [0, declaration.end_tick], "renderFrameCount": entry.observed_frame_count,
                  "sampleRateHz": rate, "path": path, "identity": asset.identify().as_dict()}
        if channel in presets:
            identifier, preset_pointer = presets[channel]
            if not native:
                raise SdkError("SDK.UNSUPPORTED_FORMAT", "The selected channel cannot restore its native instrument.",
                               pointer=preset_pointer)
            if identifier not in preset_ids:
                raise SdkError("SDK.UNRESOLVED_RESOURCE", "Expected a declared external plug-in preset.",
                               pointer=preset_pointer)
            preset = project.resolve_external_asset(identifier)
            if preset.identify().as_dict() != slot.state_bytes.identify().as_dict():
                raise SdkError("SDK.STALE_ARTIFACT", "The external preset differs from the reviewed instrument state.",
                               pointer=preset_pointer)
            result["verifiedExternalPresetId"] = identifier
        if channel in retained:
            result.update(selectionReason="explicit-retained-selection",
                          savedNativeState=state_identity)
        elif rejected:
            result.update(selectionReason="native-" + refusal["status"], savedNativeState=state_identity,
                          restoreReceiptSha256=expected_digest)
            if refusal["status"] == "state-readback-mismatch":
                result["nativeReadbackState"] = refusal["readbackState"]
            if audition_result is not None:
                result.update(nativeReadbackState=refusal["readbackState"], nativeAudition=audition_result)
        results.append(result)
    unresolved = set(project.unresolved_external_asset_ids)
    diagnostics = [{"code": "SDK.UNRESOLVED_RESOURCE", "targetId": asset["id"], "memberPath": "manifest.json",
                    "pointer": f"/externalAssets/{index}", "cause": "Optional external asset was not supplied."}
                   for index, asset in enumerate(manifest.get("externalAssets", [])) if asset["id"] in unresolved]
    plan = {"format": "OSTF-FrozenTrackReceivePlan-1", "archiveSha256": fingerprint, "reviewSha256": review_sha256,
            "scoreSha256": fallback.digest(score), "unresolvedExternalAssetIds": list(project.unresolved_external_asset_ids),
            "diagnostics": diagnostics, "tracks": results}
    if external_assets:
        verified = {row["id"]: project.resolve_external_asset(row["id"]).identify().as_dict()
                    for row in manifest.get("externalAssets", []) if row["id"] in external_assets}
        plan["verifiedExternalAssetIds"] = list(verified)
        plan["verifiedExternalAssets"] = verified
    if mixer is not None:
        plan.update(format=("OSTF-FrozenTrackReceivePlan-3" if any("send" in row for row in mixer["channels"])
                            else "OSTF-FrozenTrackReceivePlan-2"), mixer=mixer)
    return plan, files


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    parser.add_argument("review", type=Path)
    parser.add_argument("--review-sha256", required=True)
    parser.add_argument("--inventory", action="append", default=[], type=Path,
                        help="One completed scan per format used for native selection")
    parser.add_argument("--retain-channel", action="append", default=[],
                        help="Select the approved retained WAV for this reviewed channel, even when its instrument is listed")
    parser.add_argument("--native-restore-receipt", type=Path, help="Receiver report of a failed native state restore")
    parser.add_argument("--native-restore-receipt-sha256", help="Independently pinned receiver report digest")
    parser.add_argument("--native-audition", type=Path, help="Isolated PCM24 native WAV for a reviewed audition mismatch")
    parser.add_argument("--native-restore-attempt", action="append", nargs="+", default=[],
                        metavar="FILE", help="Repeat per channel with RECEIPT SHA256 and optional AUDITION WAV")
    parser.add_argument("--output", type=Path, help="New ZIP containing the Score, route plan and selected bytes")
    parser.add_argument("--include-original-ostfp", action="store_true",
                        help="Include the reviewed original OSTFP with the receiving ZIP")
    parser.add_argument("--external-asset", action="append", default=[], metavar="ID=FILE",
                        help="Supply an authorized local snapshot for an external Manifest asset")
    parser.add_argument("--external-preset", action="append", default=[], metavar="CHANNEL=ID",
                        help="Require a supplied external preset to match this channel's reviewed native state")
    args = parser.parse_args()
    if args.include_original_ostfp and args.output is None:
        parser.error("--include-original-ostfp requires --output.")
    if not re.fullmatch(r"[0-9a-f]{64}", args.review_sha256):
        parser.error("--review-sha256 requires a lowercase SHA-256 digest.")
    if bool(args.native_restore_receipt) != bool(args.native_restore_receipt_sha256) or (
        args.native_restore_receipt_sha256 and not re.fullmatch(r"[0-9a-f]{64}", args.native_restore_receipt_sha256)
    ):
        parser.error("Supply the native restore receipt and its lowercase SHA-256 together.")
    if args.native_restore_attempt and (args.native_restore_receipt or args.native_audition):
        parser.error("Use either --native-restore-attempt or the single-receipt options.")
    if (len(args.native_restore_attempt) > LIMITS.max_members or
            any(len(row) not in (2, 3) or not re.fullmatch(r"[0-9a-f]{64}", row[1])
                for row in args.native_restore_attempt)):
        parser.error("An attempt requires its receipt, lowercase SHA-256 and optional audition WAV.")
    try:
        receipt = ((read_bounded(args.native_restore_receipt, MAX_MAP), args.native_restore_receipt_sha256)
                   if args.native_restore_receipt else None)
        attempts = []
        remaining_audition_bytes = LIMITS.max_expanded_bytes
        for path, digest, *audition_paths in args.native_restore_attempt:
            audition = None
            if audition_paths:
                audition = read_bounded(Path(audition_paths[0]), remaining_audition_bytes)
                remaining_audition_bytes -= len(audition)
            attempts.append((read_bounded(Path(path), MAX_MAP), digest, audition))
        inventories = {}
        for path in args.inventory:
            data = read_bounded(path, fallback.INVENTORY_LIMIT)
            kind = fallback.load_json(data)["rendererKind"]
            if not isinstance(kind, str) or not kind or kind in inventories:
                raise SdkError("SDK.INVALID_DOCUMENT", "Expected a single inventory per format.", pointer="/inventories")
            inventories[kind] = data
        external_assets = {}
        remaining_external = LIMITS.max_expanded_bytes
        for value in args.external_asset:
            identifier, separator, local = value.partition("=")
            if not separator or not identifier or not local or identifier in external_assets:
                raise SdkError("SDK.INVALID_ARGUMENT", "Expected a unique external asset ID and local file.",
                               pointer="/externalAssets")
            if len(external_assets) >= LIMITS.max_members:
                raise SdkError("SDK.RESOURCE_LIMIT", "Too many supplied external assets.", pointer="/externalAssets")
            external_assets[identifier] = read_bounded(Path(local), remaining_external)
            remaining_external -= len(external_assets[identifier])
        external_presets = {}
        for index, value in enumerate(args.external_preset):
            channel, separator, identifier = value.partition("=")
            if not separator or not channel or not identifier or channel in external_presets:
                raise SdkError("SDK.INVALID_ARGUMENT", "Expected a unique channel and external preset ID.",
                               pointer=f"/externalPresets/{index}")
            external_presets[channel] = identifier
        source = read_bounded(args.archive, LIMITS.max_archive_bytes)
        plan, files = prepare(source, read_bounded(args.review, MAX_MAP), args.review_sha256, inventories,
                              retain_channels=args.retain_channel, restore_receipt=receipt,
                              restore_attempts=attempts,
                              external_assets=external_assets or None, external_presets=external_presets,
                              native_audition=(read_bounded(args.native_audition, LIMITS.max_expanded_bytes)
                                               if args.native_audition else None))
        if args.output:
            if args.include_original_ostfp:
                path = "source.ostfp"
                files[path] = source
                plan["sourceArchive"] = {"path": path, "sha256": plan["archiveSha256"], "byteLength": len(source)}
            package = BytesIO()
            with ZipFile(package, "w") as archive:
                for path, data in {"plan.json": json.dumps(plan, indent=2).encode(), **files}.items():
                    archive.writestr(path, data)
            write_new_handoff_file(args.output, package.getvalue())
        print(json.dumps(plan, indent=2))
        return 0
    except (EOFError, KeyError, OSError, TypeError, ValueError, wave.Error) as error:
        code = error.diagnostic.code if isinstance(error, SdkError) else "REFERENCE.FROZEN_TRACK_OPEN_REFUSED"
        report = {"status": "refused", "code": code, "cause": str(error),
                  "pointer": error.pointer if isinstance(error, SdkError) else None}
        if isinstance(error, UnsupportedMixer):
            report.update(memberPath=error.member_path, targetId=error.target_id)
        elif isinstance(error, MissingRendererInventory):
            report.update(targetId=error.channel_id, renderer=error.renderer)
        elif getattr(error, "asset_id", None):
            report.update(memberPath="manifest.json", targetId=error.asset_id)
        print(json.dumps(report))
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
