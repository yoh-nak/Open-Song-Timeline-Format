# SPDX-License-Identifier: MIT
"""Reference host transaction for a reviewed, retained OSTFP playback route."""

from argparse import ArgumentParser
from base64 import b64decode, b64encode
from contextlib import closing
from dataclasses import dataclass
from importlib import import_module
from io import BytesIO
import json
from pathlib import Path
import re
import sqlite3
from uuid import uuid4
import wave

from ostf_sdk import ByteSequence, SqliteEfficientCheckpointStorage
from ostf_sdk.validation import preflight_edition_ostfp
from ostfp_handoff_preview import mono_pcm16

receiver = import_module("receive-retained-effect")
MAX_CHECKPOINT_BYTES = 8_000_000
PLAYBACK_FORMAT = "OSTF-RetainedPlaybackSelection-1"


class PlaybackRefused(Exception):
    def __init__(self, report):
        super().__init__(report.get("cause", report["code"]))
        self.report = report


def refuse(code, target, pointer, cause):
    raise PlaybackRefused({"status": "refused", "code": code, "targetId": target,
                           "pointer": pointer, "cause": cause})


def byte_identity(data):
    return {"sha256": receiver.digest(data), "byteLength": len(data)}


def check_saved_asset_proof(proof, assessment, target):
    checked_ids = set()
    explicit_assets = assessment.get("externalAssets")
    separate_preset = assessment.get("preset")
    pointer = "/project/playback/verifiedOpeningAssets"

    def invalid():
        refuse("SDK.INVALID_STRUCTURE", target, pointer, "The saved asset proof does not match the reviewed delivery.")

    if not isinstance(explicit_assets, dict) or not isinstance(proof, list) or not proof:
        invalid()
    for row in proof:
        if (not isinstance(row, dict) or row.keys() != {"id", "pointer", "identity"}
                or not isinstance(row["id"], str) or not row["id"] or row["id"] in checked_ids
                or not isinstance(row["pointer"], str)
                or re.fullmatch(r"/externalAssets/[0-9]+", row["pointer"]) is None
                or not isinstance(row["identity"], dict)):
            invalid()
        identity = row["identity"]
        if (identity.keys() != {"sha256", "byteLength"} or not isinstance(identity["sha256"], str)
                or re.fullmatch(r"[0-9a-f]{64}", identity["sha256"]) is None
                or type(identity["byteLength"]) is not int or identity["byteLength"] < 0):
            invalid()
        asset_id = row["id"]
        checked_ids.add(asset_id)
        if asset_id in explicit_assets:
            if identity != explicit_assets[asset_id]:
                invalid()
        else:
            if identity != separate_preset:
                invalid()
            separate_preset = None
    if explicit_assets.keys() - checked_ids:
        invalid()


def route_digest(route):
    wire = json.dumps(route, sort_keys=True, ensure_ascii=True, separators=(",", ":")).encode("ascii")
    return receiver.digest(wire)


def inspect_saved_audio(route, payload):
    target = route["targetId"]
    try:
        with wave.open(BytesIO(payload)) as audio:
            media_rate = audio.getframerate()
        if not 1 <= media_rate <= 384_000:
            raise ValueError("Unsupported playback sample rate.")
        frames, pcm = mono_pcm16(payload, media_rate)
    except (EOFError, ValueError, wave.Error):
        refuse("SDK.INVALID_STRUCTURE", target, "/project/playback/wav",
               "The saved audio is not complete mono PCM16.")
    frame_range = route.get("targetFrameRange")
    if (not isinstance(frame_range, list) or len(frame_range) != 2
            or any(type(frame) is not int or not 0 <= frame < 2**53 for frame in frame_range)
            or frame_range[1] - frame_range[0] != frames):
        refuse("SDK.INVALID_STRUCTURE", target, "/project/playback/targetFrameRange",
               "The saved range must match the complete PCM frame count.")
    return media_rate, frames, pcm


@dataclass(frozen=True)
class RetainedTimeline:
    """A prepared, same-rate PCM16 view of a single project revision for offline use."""

    revision: str
    sample_rate_hz: int
    target_id: str | None = None
    first_frame: int = 0
    pcm: bytes = b""

    def render_pcm16(self, first_frame, frame_count):
        if (type(first_frame) is not int or type(frame_count) is not int or first_frame < 0 or frame_count < 0):
            refuse("SDK.INVALID_ARGUMENT", "timeline", "/timeline/frameRange",
                   "Use a nonnegative frame origin and frame count.")
        if frame_count > receiver.PCM_FRAME_LIMIT:
            refuse("SDK.RESOURCE_LIMIT", "timeline", "/timeline/frameRange", "The render window exceeds the host limit.")
        begin = max(first_frame, self.first_frame)
        end = min(first_frame + frame_count, self.first_frame + len(self.pcm) // 2)
        if begin >= end:
            return bytes(frame_count * 2)
        return (bytes((begin - first_frame) * 2)
                + self.pcm[(begin - self.first_frame) * 2:(end - self.first_frame) * 2]
                + bytes((first_frame + frame_count - end) * 2))


@dataclass(frozen=True)
class PlaybackApproval:
    revision: str
    assessment_sha256: str
    target_id: str


class RetainedPlaybackHost:
    """Keep the original OSTFP and the host's playback selection in one checkpoint."""

    def __init__(self, database):
        self.database = Path(database).resolve()
        self.location = receiver.digest(self.database.as_uri().encode("utf-8"))

    def _token(self, revision, state):
        return f"{self.location}:{state['projectId']}:{revision}"

    def _read(self):
        try:
            with closing(sqlite3.connect(f"{self.database.as_uri()}?mode=ro", uri=True, timeout=5)) as database:
                row = database.execute(
                    """SELECT CASE WHEN typeof(revision) = 'integer' AND revision > 0 THEN CAST(revision AS TEXT) END,
                              typeof(data), CASE WHEN typeof(data) = 'blob' AND length(data) <= ? THEN data END
                       FROM ostf_checkpoints WHERE namespace = ?""",
                    (MAX_CHECKPOINT_BYTES, "retained-playback"),
                ).fetchone()
        except sqlite3.Error as error:
            code = getattr(error, "sqlite_errorcode", 0) & 0xFF
            if code == sqlite3.SQLITE_CANTOPEN:
                refuse("SDK.UNRESOLVED_RESOURCE", "project", "/project", "The checkpoint database could not be opened.")
            if code in (sqlite3.SQLITE_ERROR, sqlite3.SQLITE_NOTADB, sqlite3.SQLITE_CORRUPT):
                refuse("SDK.INVALID_STRUCTURE", "project", "/project", "Expected a retained playback database.")
            refuse("HANDOFF_CHECKPOINT_UNAVAILABLE", "project", "/project", "The checkpoint database could not be read.")
        if row is None:
            refuse("SDK.UNRESOLVED_RESOURCE", "project", "/project", "The retained playback checkpoint is absent.")
        revision, storage_type, data = row
        if revision is None or storage_type != "blob":
            refuse("SDK.INVALID_STRUCTURE", "project", "/project", "Expected a saved revision and binary checkpoint.")
        if data is None:
            refuse("SDK.RESOURCE_LIMIT", "project", "/project", "The checkpoint exceeds the reader's byte limit.")
        try:
            state = json.loads(data.decode("utf-8"))
        except (UnicodeDecodeError, ValueError, RecursionError):
            refuse("SDK.INVALID_STRUCTURE", "project", "/project", "Expected a UTF-8 checkpoint object.")
        if not isinstance(state, dict) or not isinstance(state.get("projectId"), str) or not state["projectId"]:
            refuse("SDK.INVALID_STRUCTURE", "project", "/project", "Expected a retained playback project ID.")
        return revision, state

    def _save(self, expected, state):
        wire = json.dumps(state, separators=(",", ":")).encode("utf-8")
        if len(wire) > MAX_CHECKPOINT_BYTES:
            refuse("SDK.RESOURCE_LIMIT", "project", "/project", "The checkpoint exceeds the host's byte limit.")
        with closing(SqliteEfficientCheckpointStorage(self.database, MAX_CHECKPOINT_BYTES)) as store:
            result = store.replace("retained-playback", expected, ByteSequence.capture(wire, MAX_CHECKPOINT_BYTES))
        if result.state != "saved":
            refuse("SDK.STALE_ARTIFACT", "project", "/project/revision",
                   "The project changed before the transaction committed.")
        return self._token(result.revision, state)

    def open(self, archive):
        archive = bytes(archive)
        if len(archive) > receiver.LIMITS.max_archive_bytes:
            refuse("SDK.RESOURCE_LIMIT", "archive", "/archive", "The OSTFP exceeds the reference host's byte limit.")
        state = {"projectId": uuid4().hex, "archive": b64encode(archive).decode("ascii"),
                 "playback": None, "undo": []}
        return self._save(None, state)

    def read(self):
        revision, state = self._read()
        archive = b64decode(state["archive"], validate=True)
        archive_identity = byte_identity(archive)
        route, _ = self._validated_playback(state["playback"], archive_identity)
        return {"revision": self._token(revision, state), "archiveSha256": archive_identity["sha256"],
                "playback": route, "undoDepth": len(state["undo"])}

    def _read_playback(self, expected_revision):
        revision, state = self._read()
        self._require_revision(expected_revision, revision, state)
        archive = b64decode(state["archive"], validate=True)
        return self._validated_playback(state["playback"], byte_identity(archive))

    def _validated_playback(self, playback, archive_identity):
        if playback is None:
            return None, None
        route = playback["route"]
        target = route["targetId"]
        companion_review = route.get("requiredCompanionReview")
        if companion_review is not None and companion_review["archiveSha256"] != archive_identity["sha256"]:
            refuse("SDK.STALE_ARTIFACT", target, "/originalIdentity/sha256",
                   "The saved companion review belongs to a different archive.")
        try:
            payload = b64decode(playback["wav"], validate=True)
        except (TypeError, ValueError):
            refuse("SDK.INVALID_STRUCTURE", target, "/project/playback",
                   "The saved playback bytes are not valid Base64.")
        payload_identity = byte_identity(payload)
        if payload_identity["sha256"] != route["wavSha256"]:
            refuse("SDK.INVALID_STRUCTURE", target, "/project/playback",
                   "The saved playback bytes differ from the selected route.")
        # Legacy selections have no versioned binding and retain their existing checks.
        if ("format" in playback or "routeSha256" in playback or "reviewedDelivery" in route
                or "verifiedOpeningAssets" in route):
            assessment = route.get("reviewedDelivery")
            if playback.get("format") != PLAYBACK_FORMAT or not isinstance(assessment, dict):
                refuse("SDK.INVALID_STRUCTURE", target, "/project/playback/reviewedDelivery",
                       "The saved playback review is missing or unsupported.")
            if assessment.get("archive") != archive_identity:
                refuse("SDK.STALE_ARTIFACT", target, "/originalIdentity/sha256",
                       "The saved playback review belongs to a different archive.")
            if (assessment.get("payload") != payload_identity or playback.get("routeSha256") != route_digest(route)):
                refuse("SDK.INVALID_STRUCTURE", target, "/project/playback/reviewedDelivery",
                       "The saved playback review, route or payload changed after approval.")
            if "verifiedOpeningAssets" in route:
                check_saved_asset_proof(route["verifiedOpeningAssets"], assessment, target)
        return route, payload

    def copy_playback(self, expected_revision):
        return self._read_playback(expected_revision)[1]

    def recheck_external_assets(self, expected_revision, assets):
        """Compare newly authorized source assets with the saved review without changing playback."""
        revision, state = self._read()
        self._require_revision(expected_revision, revision, state)
        archive = b64decode(state["archive"], validate=True)
        archive_identity = byte_identity(archive)
        route, payload = self._validated_playback(state["playback"], archive_identity)
        if route is None or "verifiedOpeningAssets" not in route:
            refuse("HANDOFF_SOURCE_REVIEW_REQUIRED", "project", "/project/playback/verifiedOpeningAssets",
                   "Review the playback route with verified external assets first.")
        rate, frames, pcm = inspect_saved_audio(route, payload)
        opening = preflight_edition_ostfp(archive, receiver.LIMITS, external_assets=assets,
                                         expected_archive_sha256=archive_identity["sha256"])
        if opening["operations"]["preview"]["status"] == "blocked":
            raise PlaybackRefused({"status": "refused", "code": "HANDOFF_PREVIEW_BLOCKED",
                                   "findings": opening["findings"], "previewAssessment": opening["operations"]["preview"]})
        if opening.get("verifiedExternalAssets") != route["verifiedOpeningAssets"]:
            refuse("SDK.STALE_ARTIFACT", route["targetId"], "/project/playback/verifiedOpeningAssets",
                   "The supplied asset identities differ from the saved playback review.")
        return {"revision": expected_revision, "archiveIdentity": archive_identity,
                "targetId": route["targetId"], "previewAssessment": opening["operations"]["preview"],
                "verifiedExternalAssets": opening["verifiedExternalAssets"],
                "playbackAudio": {"sampleRateHz": rate, "frameCount": frames, "pcmIdentity": byte_identity(pcm)}}

    def prepare_timeline(self, expected_revision, sample_rate_hz):
        if type(sample_rate_hz) is not int or not 1 <= sample_rate_hz <= 384_000:
            refuse("SDK.INVALID_ARGUMENT", "timeline", "/timeline/sampleRateHz", "Choose a supported integer sample rate.")
        route, payload = self._read_playback(expected_revision)
        if payload is None:
            return RetainedTimeline(expected_revision, sample_rate_hz)
        target = route["targetId"]
        media_rate, _, pcm = inspect_saved_audio(route, payload)
        if media_rate != sample_rate_hz:
            refuse("HANDOFF_PLAYBACK_RATE_MISMATCH", target, "/timeline/sampleRateHz",
                   f"The saved route uses {media_rate} Hz. Prepare it at that rate.")
        return RetainedTimeline(expected_revision, sample_rate_hz, target, route["targetFrameRange"][0], pcm)

    def _prepare(self, state, receipt, receipt_sha256, inventory, preset, assets, archive_sha256):
        archive = b64decode(state["archive"], validate=True)
        assets = assets or {}
        limits = (("receipt", receipt, 65_536), ("inventory", inventory, receiver.inventory_contract.INVENTORY_LIMIT),
                  ("preset", preset, receiver.PRESET_LIMIT))
        for field, data, limit in limits:
            if data is not None and len(data) > limit:
                refuse("SDK.RESOURCE_LIMIT", field, f"/assessment/{field}",
                       "The supplied file exceeds the receiver's byte limit.")
        if (len(assets) > receiver.LIMITS.max_members
                or sum(map(len, assets.values())) > receiver.LIMITS.max_expanded_bytes):
            refuse("SDK.RESOURCE_LIMIT", "externalAssets", "/assessment/externalAssets",
                   "The supplied assets exceed the receiver's budget.")
        receipt, inventory = bytes(receipt), bytes(inventory)
        preset = None if preset is None else bytes(preset)
        assets = {key: bytes(data) for key, data in assets.items()}
        report, payload = receiver.prepare(archive, receipt, receipt_sha256, inventory,
                                           external_preset=preset, external_assets=assets,
                                           expected_archive_sha256=archive_sha256)
        if payload is None:
            raise PlaybackRefused(report)
        assessment = receiver.delivery_assessment(archive, receipt, inventory, preset, assets, None,
                                                  native=False, payload=payload)
        return report, payload, assessment

    def review(self, receipt, receipt_sha256, inventory, *, preset=None, assets=None, archive_sha256=None):
        revision, state = self._read()
        report, _, assessment = self._prepare(state, receipt, receipt_sha256, inventory, preset, assets, archive_sha256)
        return PlaybackApproval(self._token(revision, state), assessment["sha256"], report["targetId"])

    def _require_revision(self, requested, actual, state):
        if requested != self._token(actual, state):
            refuse("SDK.STALE_ARTIFACT", "project", "/project/revision",
                   "The request belongs to a different project or an obsolete revision.")

    def apply(self, approval, receipt, receipt_sha256, inventory, *, preset=None, assets=None, archive_sha256=None):
        revision, state = self._read()
        self._require_revision(approval.revision, revision, state)
        report, payload, assessment = self._prepare(state, receipt, receipt_sha256, inventory, preset, assets, archive_sha256)
        if assessment["sha256"] != approval.assessment_sha256 or report["targetId"] != approval.target_id:
            refuse("SDK.STALE_ARTIFACT", approval.target_id, "/assessment/sha256",
                   "The playback inputs changed since approval.")
        route = {key: report[key] for key in ("targetId", "coverage", "targetFrameRange", "wavSha256")}
        if "reviewedRequiredCompanions" in report:
            route["requiredCompanionReview"] = {
                "archiveSha256": report["archiveIdentity"]["sha256"],
                "receiptSha256": report["receiptSha256"],
                "documents": report["reviewedRequiredCompanions"],
            }
        route["reviewedDelivery"] = assessment
        route["retainedRenderSubjects"] = report["retainedRenderSubjects"]
        if "verifiedOpeningAssets" in report:
            check_saved_asset_proof(report["verifiedOpeningAssets"], assessment, route["targetId"])
            route["verifiedOpeningAssets"] = report["verifiedOpeningAssets"]
        if state["playback"] and state["playback"]["route"] == route:
            refuse("SDK.INVALID_ARGUMENT", approval.target_id, "/project/playback",
                   "The approved playback is already selected.")
        state["undo"].append(state["playback"])
        state["playback"] = {"format": PLAYBACK_FORMAT, "route": route, "routeSha256": route_digest(route),
                             "wav": b64encode(payload).decode("ascii")}
        return self._save(revision, state)

    def undo(self, expected_revision):
        revision, state = self._read()
        self._require_revision(expected_revision, revision, state)
        if not state["undo"]:
            refuse("SDK.INVALID_ARGUMENT", "project", "/project/undo", "There is no playback change to undo.")
        archive = b64decode(state["archive"], validate=True)
        self._validated_playback(state["undo"][-1], byte_identity(archive))
        state["playback"] = state["undo"].pop()
        return self._save(revision, state)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("database", type=Path, help="Reopen and report the current host checkpoint")
    parser.add_argument("--recheck-assets", action="store_true", help="Recheck supplied local source assets")
    parser.add_argument("--external-asset", action="append", nargs=2, default=[], metavar=("ID", "FILE"))
    args = parser.parse_args()
    if args.external_asset and not args.recheck_assets:
        parser.error("--external-asset requires --recheck-assets.")
    paths = receiver.external_asset_paths(parser, args.external_asset)
    try:
        host = RetainedPlaybackHost(args.database)
        report = host.read()
        if args.recheck_assets:
            report = host.recheck_external_assets(report["revision"], receiver.read_external_assets(paths))
        print(json.dumps(report, indent=2))
    except PlaybackRefused as error:
        parser.exit(1, json.dumps(error.report) + "\n")
    except receiver.ExternalAssetInputError as error:
        report = {"status": "refused", "code": error.diagnostic.code, "targetId": error.target_id,
                  "pointer": error.pointer, "cause": "The selected source asset could not be read within the host limit."}
        parser.exit(1, json.dumps(report) + "\n")
