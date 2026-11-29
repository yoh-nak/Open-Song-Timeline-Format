"""Bounded input inspection of Efficient Exchange 1.0 inventory requests."""

from base64 import b64decode, b64encode
from binascii import Error as Base64Error
from dataclasses import dataclass, replace
import json
import re
from types import MappingProxyType
from typing import Callable, Literal, Mapping, NoReturn

from . import ArtifactIdentity, ByteSequence, MAX_SAFE_INTEGER, SdkError, _require_count
from ._json import _equal_json, _resolve_pointer, json_member_byte_length, parse_json
from ._package import (
    OstfpInspection, _closed_musical_snapshot_documents, _inspect_declared_resource_registry,
    _is_fixed_transfer_history, _matches_asset_declaration, inspect_ostfp,
)
from ._zip import OstfpLimits, _write_stored_ostfp
from ._zip_path import decode_zip_path, zip_path_key

_LIMIT_KEYS = (
    "maxInventoryBytes", "maxMemberBytes", "maxChunkBytes", "maxFragmentBytes",
    "maxRecipeSegments", "maxStagedBytes", "maxTransactions",
)
_OPERATIONS = frozenset(
    "inventoryRequest inventory blobRequest blobChunk fragmentRequest fragment propose "
    "proposalStatus statusRequest commit commitResult discard diagnostic".split()
)


@dataclass(frozen=True, slots=True)
class EfficientInventoryRequest:
    original: ByteSequence
    message_id: str
    in_reply_to: str | None
    project_id: str
    inventory_sha256: str | None
    limits: Mapping[str, int]


def _invalid(pointer: str) -> NoReturn:
    raise SdkError("SDK.INVALID_STRUCTURE", f"Invalid Efficient Exchange value at {pointer or '/'}.")


def _object(value: object, pointer: str, keys: tuple[str, ...] | None = None) -> dict:
    if not isinstance(value, dict) or (keys is not None and value.keys() - set(keys)):
        _invalid(pointer)
    return value


def _id(value: object, pointer: str) -> str:
    if not isinstance(value, str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._:-]{0,127}", value):
        _invalid(pointer)
    return value


def _envelope(value: object, expected: str) -> tuple[object, str, str | None]:
    root = _object(value, "", (
        "protocol", "protocolVersion", "messageId", "operation", "payload", "inReplyTo", "extensions",
    ))
    if root.get("protocol") != "OSTF-Efficient-Exchange" or root.get("protocolVersion") != "1.0.0":
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Expected OSTF Efficient Exchange 1.0.0.")
    message_id = _id(root.get("messageId"), "/messageId")
    in_reply_to = _id(root["inReplyTo"], "/inReplyTo") if "inReplyTo" in root else None
    operation = root.get("operation")
    if not isinstance(operation, str) or operation not in _OPERATIONS:
        _invalid("/operation")
    if operation != expected:
        raise SdkError("SDK.UNSUPPORTED_FORMAT", f"unsupported-operation: expected {expected}.")
    if "extensions" in root:
        for namespace, value in _object(root["extensions"], "/extensions").items():
            if not re.fullmatch(r"[a-z][a-z0-9-]*(?:\.[a-z0-9-]+)+", namespace):
                _invalid("/extensions")
            pointer = f"/extensions/{namespace}"
            extension = _object(value, pointer, ("version", "data"))
            if not isinstance(extension.get("version"), str) or not extension["version"]:
                _invalid(pointer + "/version")
            _object(extension.get("data"), pointer + "/data")

    return root.get("payload"), message_id, in_reply_to


def inspect_efficient_inventory_request(
    source: bytes | bytearray, max_byte_length: int,
) -> EfficientInventoryRequest:
    """Inspect a bounded inventory request and preserve its exact input bytes."""
    original = ByteSequence.capture(source, max_byte_length)
    value, message_id, in_reply_to = _envelope(parse_json(original.copy_bytes()), "inventoryRequest")
    payload = _object(value, "/payload", ("projectId", "inventorySha256", "limits"))
    project_id = _id(payload.get("projectId"), "/payload/projectId")
    digest = payload.get("inventorySha256")
    if "inventorySha256" in payload and (not isinstance(digest, str) or not re.fullmatch(r"[0-9a-f]{64}", digest)):
        _invalid("/payload/inventorySha256")
    parsed_limits = _object(payload.get("limits", {}), "/payload/limits", _LIMIT_KEYS)
    limits = {}
    for key, value in parsed_limits.items():
        if type(value) is not float or not value.is_integer() or not 1 <= value <= MAX_SAFE_INTEGER:
            _invalid(f"/payload/limits/{key}")
        limits[key] = int(value)
    return EfficientInventoryRequest(original, message_id, in_reply_to, project_id, digest, MappingProxyType(limits))


@dataclass(frozen=True, slots=True)
class InventoryMember:
    path: str
    sha256: str
    byte_length: int
    media_type: str


InventoryMemberStatus = Literal["missing", "verified", "identity-mismatch", "manifest-view-mismatch"]


@dataclass(frozen=True, slots=True)
class InventoryMemberAvailability:
    path: str
    status: InventoryMemberStatus


@dataclass(frozen=True, slots=True)
class InventoryBindingEvidence:
    document_path: str
    resource_kind: str
    resource_id: str
    asset_id: str
    status: str


@dataclass(frozen=True, slots=True)
class BoundInventoryInspection:
    original: ByteSequence
    inventory_bytes: ByteSequence
    inventory_identity: ArtifactIdentity
    project_id: str
    kind: str
    members: tuple[InventoryMember, ...]
    availability: tuple[InventoryMemberAvailability, ...] = ()
    binding_evidence: tuple[InventoryBindingEvidence, ...] = ()
    message_id: str | None = None
    in_reply_to: str | None = None


def _digest(value: object, pointer: str) -> str:
    if not isinstance(value, str) or not re.fullmatch(r"[0-9a-f]{64}", value):
        _invalid(pointer)
    return value


def _byte_length(value: object, pointer: str) -> int:
    if type(value) is not float or not value.is_integer() or not 0 <= value <= MAX_SAFE_INTEGER:
        _invalid(pointer)
    return int(value)


def _array(value: object, pointer: str) -> list:
    if not isinstance(value, list):
        _invalid(pointer)
    return value



@dataclass(frozen=True, slots=True)
class ProjectTransferInventory:
    project: OstfpInspection
    inventory: BoundInventoryInspection


@dataclass(frozen=True, slots=True)
class FullProjectInventory(ProjectTransferInventory):
    """A full-project transfer with its original package."""


def make_full_project_inventory(
    source: bytes | bytearray, limits: OstfpLimits, max_inventory_bytes: int, max_record_bytes: int,
) -> FullProjectInventory:
    """Author a closed full-project Efficient Exchange inventory for a fixed 5.4 OSTFP."""
    project = _inspect_closed_inventory_project(source, limits, max_inventory_bytes, max_record_bytes)
    inventory = _author_inventory(project, "full-project", max_inventory_bytes, max_record_bytes)
    return FullProjectInventory(project, inventory)


def make_musical_snapshot_inventory(
    source: bytes | bytearray, limits: OstfpLimits, max_inventory_bytes: int, max_record_bytes: int,
) -> ProjectTransferInventory:
    """Bind an already history-free 5.4 snapshot for an Efficient Exchange transaction."""
    project = _inspect_closed_inventory_project(source, limits, max_inventory_bytes, max_record_bytes)
    _closed_musical_snapshot_documents(project)
    inventory = _author_inventory(project, "musical-snapshot", max_inventory_bytes, max_record_bytes)
    return ProjectTransferInventory(project, inventory)


def _inspect_closed_inventory_project(source, limits, max_inventory_bytes, max_record_bytes):
    _require_count(max_inventory_bytes, "max_inventory_bytes")
    _require_count(max_record_bytes, "max_record_bytes")
    project = inspect_ostfp(source, limits)
    if project.required_opaque_document_paths:
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Required opaque documents need dependency review.")
    if (project.unresolved_external_asset_ids or project.unbound_resources or
            any(use.status != "bound" for use in project.resource_uses)):
        raise SdkError("SDK.UNRESOLVED_RESOURCE", "Transfer inventory requires closed local dependencies.")
    return project


def _author_inventory(project, kind, max_inventory_bytes, max_record_bytes):
    manifest_bytes = project.read_member("manifest.json")
    if manifest_bytes.byte_length > max_inventory_bytes:
        raise SdkError("SDK.RESOURCE_LIMIT", "Manifest exceeds the inventory limit.")
    raw = manifest_bytes.copy_bytes()
    manifest = parse_json(raw, require_number_round_trip=True)
    media = {asset["path"]: asset["mediaType"] for asset in manifest["assets"]}
    media["mimetype"] = "text/plain"
    media.update((path, "application/octet-stream") for path in project.opaque_document_paths)

    def compact(value):
        return json.dumps(value, ensure_ascii=False, separators=(",", ":")).encode("utf-8")

    prefix = compact({"format": "OSTF-Transfer-Inventory", "version": "1.0.0", "projectId": manifest["projectId"],
                      "kind": kind, "closure": "closed", "manifestPath": "manifest.json"})[:-1] + b',"manifest":'
    member_prefix = b',"members":['
    size = len(prefix) + len(raw) + len(member_prefix) + 2
    rows = []
    members = {}
    for path in project.member_paths:
        member = project.read_member(path)
        row = compact({"path": path, "blob": member.identify().as_dict(), "mediaType": media.get(path, "application/json")})
        size += len(row) + (1 if rows else 0)
        if size > max_inventory_bytes:
            raise SdkError("SDK.RESOURCE_LIMIT", "Inventory exceeds its byte limit.")
        rows.append(row)
        members[path] = member
    value = b"".join((prefix, raw, member_prefix, b",".join(rows), b"]}"))
    identity = ByteSequence.capture(value, max_inventory_bytes).identify()
    header = compact(identity.as_dict())[:-1] + b',"dataBase64":"'
    middle = b'","value":'
    if len(header) + 4 * ((len(value) + 2) // 3) + len(middle) + len(value) + 1 > max_record_bytes:
        raise SdkError("SDK.RESOURCE_LIMIT", "Bound inventory exceeds its record byte limit.")
    record = b"".join((header, b64encode(value), middle, value, b"}"))
    inspected = inspect_bound_inventory(record, max_record_bytes, max_inventory_bytes, members)
    if any(row.status != "verified" for row in inspected.availability):
        _invalid("/value/members")
    if any(row.status != "matched-declaration" for row in inspected.binding_evidence):
        _invalid("/value/manifest/bindings")
    return inspected


def inspect_bound_inventory(
    source: bytes | bytearray, max_record_bytes: int, max_inventory_bytes: int,
    local_members: Mapping[str, ByteSequence] | None = None,
) -> BoundInventoryInspection:
    """Verify a BoundInventory record and inspect its declared file closure."""
    original = ByteSequence.capture(source, max_record_bytes)
    value = parse_json(original.copy_bytes(), require_number_round_trip=True)
    return _inspect_inventory_record(original, value, max_inventory_bytes, local_members)


def inspect_efficient_inventory_response(
    source: bytes | bytearray, max_message_bytes: int, max_inventory_bytes: int,
    local_members: Mapping[str, ByteSequence] | None = None,
) -> BoundInventoryInspection:
    """Inspect an inventory publication and keep the complete envelope bytes."""
    original = ByteSequence.capture(source, max_message_bytes)
    value, message_id, in_reply_to = _envelope(
        parse_json(original.copy_bytes(), require_number_round_trip=True), "inventory")
    payload = _object(value, "/payload", ("record",))
    result = _inspect_inventory_record(original, payload.get("record"), max_inventory_bytes, local_members)
    return replace(result, message_id=message_id, in_reply_to=in_reply_to)


def _inspect_inventory_record(
    original: ByteSequence, value: object, max_inventory_bytes: int,
    local_members: Mapping[str, ByteSequence] | None,
) -> BoundInventoryInspection:
    _require_count(max_inventory_bytes, "max_inventory_bytes")
    bound = _object(value, "", ("sha256", "byteLength", "dataBase64", "value"))
    expected = _digest(bound.get("sha256"), "/sha256")
    size = _byte_length(bound.get("byteLength"), "/byteLength")
    if not size:
        _invalid("/byteLength")
    if size > max_inventory_bytes:
        raise SdkError("SDK.RESOURCE_LIMIT", "Inventory exceeds its decoded byte limit.")
    inventory_bytes = _decode_exact_base64(bound.get("dataBase64"), size, max_inventory_bytes, "/dataBase64")
    decoded = inventory_bytes.copy_bytes()
    identity = inventory_bytes.identify()
    if identity.sha256 != expected:
        _invalid("/sha256")
    inventory = _object(parse_json(decoded, require_number_round_trip=True), "/value", (
        "format", "version", "projectId", "kind", "closure", "manifestPath", "manifest", "members",
    ))
    if not _equal_json(inventory, bound.get("value")):
        _invalid("/value")
    kind = inventory.get("kind")
    if (inventory.get("format") != "OSTF-Transfer-Inventory" or inventory.get("version") != "1.0.0"
            or kind not in ("full-project", "musical-snapshot") or inventory.get("closure") != "closed"
            or inventory.get("manifestPath") != "manifest.json"):
        _invalid("/value")
    project_id = _id(inventory.get("projectId"), "/value/projectId")
    manifest = _object(inventory.get("manifest"), "/value/manifest", (
        "packageFormat", "packageVersion", "projectId", "title", "score", "documents", "assets",
        "bindings", "externalAssets", "metadata", "extensions",
    ))
    if (manifest.get("packageFormat") != "OSTFP" or manifest.get("packageVersion") != "1.4.0"
            or manifest.get("projectId") != project_id or not isinstance(manifest.get("title"), str)):
        _invalid("/value/manifest")
    bindings = _array(manifest.get("bindings"), "/value/manifest/bindings")
    if _array(manifest.get("externalAssets", []), "/value/manifest/externalAssets"):
        _invalid("/value/manifest/externalAssets")

    members: dict[str, InventoryMember] = {}
    keys: set[str] = set()
    for item in _array(inventory.get("members"), "/value/members"):
        member = _object(item, "/value/members", ("path", "blob", "mediaType"))
        path, media_type = member.get("path"), member.get("mediaType")
        if not isinstance(path, str) or path.endswith("/") or not isinstance(media_type, str) or not media_type:
            _invalid("/value/members")
        try:
            path_bytes = path.encode("utf-8")
        except UnicodeEncodeError:
            _invalid("/value/members/path")
        decode_zip_path(path_bytes, 0x800)
        key = zip_path_key(path)
        if key in keys:
            _invalid("/value/members")
        keys.add(key)
        blob = _object(member.get("blob"), "/value/members/blob", ("sha256", "byteLength"))
        members[path] = InventoryMember(path, _digest(blob.get("sha256"), "/value/members/blob/sha256"),
                                        _byte_length(blob.get("byteLength"), "/value/members/blob/byteLength"), media_type)
    if "manifest.json" not in members:
        _invalid("/value/members")
    declared = {"manifest.json", "mimetype"}

    def require_member(descriptor: object, pointer: str, *, asset: bool = False) -> None:
        entry = _object(descriptor, pointer)
        path = entry.get("path")
        if not isinstance(path, str) or path in declared:
            _invalid(pointer)
        member = members.get(path)
        if (member is None or member.sha256 != _digest(entry.get("sha256"), pointer + "/sha256")
                or (asset and (member.media_type != entry.get("mediaType")
                              or member.byte_length != _byte_length(entry.get("sizeBytes"), pointer + "/sizeBytes")))):
            _invalid(pointer)
        declared.add(path)

    require_member(manifest.get("score"), "/value/manifest/score")
    for entry in _array(manifest.get("documents"), "/value/manifest/documents"):
        require_member(entry, "/value/manifest/documents")
        if kind == "musical-snapshot" and _is_fixed_transfer_history(entry):
            _invalid("/value/manifest/documents")
    document_paths = declared - {"manifest.json", "mimetype"}
    asset_ids: dict[str, dict] = {}
    for entry in _array(manifest.get("assets"), "/value/manifest/assets"):
        require_member(entry, "/value/manifest/assets", asset=True)
        asset_id = _id(entry.get("id"), "/value/manifest/assets/id")
        if asset_id in asset_ids:
            _invalid("/value/manifest/assets/id")
        asset_ids[asset_id] = entry
    binding_keys: set[tuple[str, str, str]] = set()
    declared_bindings: list[tuple[str, str, str, str]] = []
    kinds = ("coreResource", "productionAsset", "generationResource", "expressionResource",
             "dspResource", "reproducibilityResource")
    for index, item in enumerate(bindings):
        pointer = f"/value/manifest/bindings/{index}"
        binding = _object(item, pointer, ("documentPath", "resourceId", "assetId", "resourceKind"))
        resource = _id(binding.get("resourceId"), pointer + "/resourceId")
        asset = _id(binding.get("assetId"), pointer + "/assetId")
        document_path, resource_kind = binding.get("documentPath"), binding.get("resourceKind")
        if (not isinstance(document_path, str) or document_path not in document_paths
                or not isinstance(resource_kind, str) or resource_kind not in kinds or asset not in asset_ids):
            _invalid(pointer)
        key = (document_path, resource_kind, resource)
        if key in binding_keys:
            _invalid(pointer)
        binding_keys.add(key)
        declared_bindings.append((document_path, resource_kind, resource, asset))
    if members.keys() - declared:
        _invalid("/value/members")
    availability = []
    verified: dict[str, ByteSequence] = {}
    for member in members.values():
        local = local_members.get(member.path) if local_members is not None else None
        status: InventoryMemberStatus = "missing"
        if local is not None:
            status = "identity-mismatch"
            if local.byte_length == member.byte_length and local.identify().sha256 == member.sha256:
                status = "verified"
                if member.path == "manifest.json":
                    try:
                        parsed = parse_json(local.copy_bytes(), require_number_round_trip=True)
                        if not _equal_json(parsed, manifest):
                            status = "manifest-view-mismatch"
                    except SdkError:
                        status = "manifest-view-mismatch"
        if local is not None and status == "verified":
            verified[member.path] = local
        availability.append(InventoryMemberAvailability(member.path, status))

    score = manifest["score"]
    documents = {entry["path"]: entry for entry in manifest["documents"]}
    registries: dict[str, tuple[str, dict[str, dict[str, object]]] | None] = {}
    binding_evidence = []
    for path, resource_kind, resource_id, asset_id in declared_bindings:
        local = verified.get(path)
        status = "document-not-verified"
        if local is not None:
            if path not in registries:
                is_score = path == score["path"]
                try:
                    registries[path] = _inspect_declared_resource_registry(
                        local, score if is_score else documents[path], is_score)
                except SdkError:
                    registries[path] = None
            registry = registries[path]
            if registry is None:
                status = "invalid-resource-registry"
            elif registry[0] != resource_kind:
                status = "resource-kind-mismatch"
            else:
                declaration = registry[1].get(resource_id)
                asset = asset_ids[asset_id]
                if declaration is None:
                    status = "missing-resource"
                elif _matches_asset_declaration(declaration, asset, asset["sizeBytes"]):
                    status = "matched-declaration"
                else:
                    status = "resource-metadata-mismatch"
        binding_evidence.append(InventoryBindingEvidence(path, resource_kind, resource_id, asset_id, status))
    return BoundInventoryInspection(original, inventory_bytes, identity, project_id, kind,
                                    tuple(members.values()), tuple(availability), tuple(binding_evidence))


def _decode_exact_base64(data: object, size: int, max_bytes: int, pointer: str) -> ByteSequence:
    if not isinstance(data, str) or not data.isascii() or len(data) != 4 * ((size + 2) // 3):
        _invalid(pointer)
    try:
        decoded = b64decode(data, validate=True)
    except Base64Error:
        _invalid(pointer)
    if len(decoded) != size or b64encode(decoded).decode("ascii") != data:
        _invalid(pointer)
    return ByteSequence.capture(decoded, max_bytes)


@dataclass(frozen=True, slots=True)
class EfficientBlobRequest:
    original: ByteSequence
    message_id: str
    in_reply_to: str | None
    blob: ArtifactIdentity
    offset: int
    byte_length: int


@dataclass(frozen=True, slots=True)
class EfficientBlobChunk(EfficientBlobRequest):
    chunk_sha256: str
    chunk: ByteSequence


def _blob_range(payload: dict) -> tuple[ArtifactIdentity, int, int]:
    blob = _object(payload.get("blob"), "/payload/blob", ("sha256", "byteLength"))
    whole = _byte_length(blob.get("byteLength"), "/payload/blob/byteLength")
    sha256 = _digest(blob.get("sha256"), "/payload/blob/sha256")
    offset = _byte_length(payload.get("offset"), "/payload/offset")
    length = _byte_length(payload.get("byteLength"), "/payload/byteLength")
    if offset > whole or length > whole - offset or (length == 0 and whole != 0):
        _invalid("/payload")
    return ArtifactIdentity(sha256, whole), offset, length


def inspect_efficient_blob_request(
    source: bytes | bytearray, max_message_bytes: int, max_chunk_bytes: int,
) -> EfficientBlobRequest:
    """Inspect a bounded half-open request without obtaining any bytes."""
    _require_count(max_chunk_bytes, "max_chunk_bytes")
    original = ByteSequence.capture(source, max_message_bytes)
    value, message_id, in_reply_to = _envelope(parse_json(original.copy_bytes()), "blobRequest")
    blob, offset, length = _blob_range(_object(value, "/payload", ("blob", "offset", "byteLength")))
    if length > max_chunk_bytes:
        raise SdkError("SDK.RESOURCE_LIMIT", "Requested chunk exceeds its byte limit.")
    return EfficientBlobRequest(original, message_id, in_reply_to, blob, offset, length)


def inspect_efficient_blob_chunk(
    source: bytes | bytearray, max_message_bytes: int, request: EfficientBlobRequest,
) -> EfficientBlobChunk:
    """Inspect a response against an already inspected request."""
    original = ByteSequence.capture(source, max_message_bytes)
    value, message_id, in_reply_to = _envelope(parse_json(original.copy_bytes()), "blobChunk")
    payload = _object(value, "/payload", ("blob", "offset", "byteLength", "chunkSha256", "dataBase64"))
    blob, offset, length = _blob_range(payload)
    if in_reply_to is not None and in_reply_to != request.message_id:
        _invalid("/inReplyTo")
    if (blob, offset, length) != (request.blob, request.offset, request.byte_length):
        _invalid("/payload")
    chunk_sha256 = _digest(payload.get("chunkSha256"), "/payload/chunkSha256")
    chunk = _decode_exact_base64(payload.get("dataBase64"), length, request.byte_length, "/payload/dataBase64")
    if chunk.identify().sha256 != chunk_sha256:
        _invalid("/payload/chunkSha256")
    if length == blob.byte_length and chunk_sha256 != blob.sha256:
        _invalid("/payload/blob/sha256")
    return EfficientBlobChunk(original, message_id, in_reply_to, blob, offset, length, chunk_sha256, chunk)


def restore_efficient_blob_chunk(
    request_bytes: bytes | bytearray, reply_bytes: bytes | bytearray,
    max_message_bytes: int, max_chunk_bytes: int,
) -> EfficientBlobChunk:
    """Restore a retained chunk by checking its original request and reply again."""
    request = inspect_efficient_blob_request(request_bytes, max_message_bytes, max_chunk_bytes)
    return inspect_efficient_blob_chunk(reply_bytes, max_message_bytes, request)


def assemble_efficient_blob(
    blob: ArtifactIdentity, chunks: list[EfficientBlobChunk] | tuple[EfficientBlobChunk, ...],
    max_blob_bytes: int, max_chunks: int,
) -> ByteSequence:
    """Assemble inspected pieces only after exact coverage and whole-blob verification."""
    _require_count(max_blob_bytes, "max_blob_bytes")
    _require_count(max_chunks, "max_chunks")
    size = blob.byte_length
    _require_count(size, "blob.byte_length")
    expected = _digest(blob.sha256, "/blob/sha256")
    if size > max_blob_bytes or len(chunks) > max_chunks:
        raise SdkError("SDK.RESOURCE_LIMIT", "Blob assembly exceeds its byte or chunk count limit.")
    if not chunks:
        _invalid("/chunks")
    ordered = sorted(chunks, key=lambda piece: piece.offset)
    edge = previous_start = 0
    gap = False
    previous_bytes = b""
    for piece in ordered:
        start, length = piece.offset, piece.byte_length
        _require_count(start, "chunk.offset")
        _require_count(length, "chunk.byte_length")
        if (piece.blob != blob or start > size or length > size - start
                or (length == 0 and size != 0) or piece.chunk.byte_length != length):
            _invalid("/chunks")
        if piece.chunk.identify().sha256 != piece.chunk_sha256:
            _invalid("/chunks/chunkSha256")
        end = start + length
        gap = gap or start > edge
        data = piece.chunk.copy_bytes()
        overlap = min(edge, end) - start
        if overlap > 0:
            prior = start - previous_start
            if memoryview(data)[:overlap] != memoryview(previous_bytes)[prior:prior + overlap]:
                raise SdkError("SDK.INVALID_STRUCTURE", "Conflicting overlapping blob chunks.")
        if end > edge:
            edge, previous_bytes, previous_start = end, data, start
    if gap or edge != size:
        raise SdkError("SDK.INVALID_STRUCTURE", "Blob chunk coverage is incomplete.")
    output = bytearray(size)
    for piece in ordered:
        output[piece.offset:piece.offset + piece.byte_length] = piece.chunk.copy_bytes()
    result = ByteSequence.capture(output, max_blob_bytes)
    if result.identify().sha256 != expected:
        _invalid("/blob/sha256")
    return result


def _blob_chunk_bytes(request: EfficientBlobRequest, message_id: str, chunk_sha256: str, data_base64: str) -> bytes:
    response = {
        "protocol": "OSTF-Efficient-Exchange", "protocolVersion": "1.0.0", "operation": "blobChunk",
        "messageId": message_id, "inReplyTo": request.message_id,
        "payload": {"blob": request.blob.as_dict(), "offset": request.offset, "byteLength": request.byte_length,
                    "chunkSha256": chunk_sha256, "dataBase64": data_base64},
    }
    return json.dumps(response, separators=(",", ":")).encode("utf-8")


def _require_blob_reply_space(request: EfficientBlobRequest, message_id: str, limit: int) -> None:
    overhead = len(_blob_chunk_bytes(request, message_id, request.blob.sha256, ""))
    if 4 * ((request.byte_length + 2) // 3) > limit - overhead:
        raise SdkError("SDK.RESOURCE_LIMIT", "Requested chunk exceeds its message byte limit.")


def read_blob_range(
    source: bytes | bytearray, message_id: str, resolve: Callable[[EfficientBlobRequest], ByteSequence | None],
    *, max_blob_bytes: int, max_chunk_bytes: int, max_message_bytes: int,
) -> ByteSequence:
    """Serve one Efficient Exchange range through the host's authorized resolver."""
    _require_count(max_blob_bytes, "max_blob_bytes")
    if not callable(resolve):
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected a blob resolver.")
    _id(message_id, "/messageId")
    request = inspect_efficient_blob_request(source, max_message_bytes, max_chunk_bytes)
    if request.blob.byte_length > max_blob_bytes:
        raise SdkError("SDK.RESOURCE_LIMIT", "Complete blob exceeds its byte limit.")
    _require_blob_reply_space(request, message_id, max_message_bytes)
    original = resolve(request)
    if original is None:
        raise SdkError("SDK.UNRESOLVED_RESOURCE", "No authorized bytes for this request.")
    if not isinstance(original, ByteSequence):
        raise SdkError("SDK.INVALID_ARGUMENT", "Resolver must return immutable bytes or None.")
    return make_efficient_blob_chunk(request, original, message_id, max_chunk_bytes, max_message_bytes)


def make_efficient_blob_chunk(
    request: EfficientBlobRequest, original: ByteSequence, message_id: str,
    max_chunk_bytes: int, max_message_bytes: int,
) -> ByteSequence:
    """Author a local blobChunk response from an exact, caller-supplied blob."""
    _id(message_id, "/messageId")
    _id(request.message_id, "/inReplyTo")
    _require_count(max_chunk_bytes, "max_chunk_bytes")
    _require_count(max_message_bytes, "max_message_bytes")
    size, offset, length = request.blob.byte_length, request.offset, request.byte_length
    _require_count(size, "blob.byte_length")
    _require_count(offset, "request.offset")
    _require_count(length, "request.byte_length")
    _digest(request.blob.sha256, "/payload/blob/sha256")
    if offset > size or length > size - offset or (length == 0 and size != 0):
        _invalid("/payload")
    if length > max_chunk_bytes:
        raise SdkError("SDK.RESOURCE_LIMIT", "Requested chunk exceeds its response limits.")
    _require_blob_reply_space(request, message_id, max_message_bytes)
    if original.byte_length != size or original.identify() != request.blob:
        _invalid("/payload/blob")
    data = original.copy_range(offset, length, max_chunk_bytes)
    chunk = ByteSequence.capture(data, max_chunk_bytes)
    return ByteSequence.capture(_blob_chunk_bytes(request, message_id, chunk.identify().sha256, b64encode(data).decode("ascii")),
                                max_message_bytes)


@dataclass(frozen=True, slots=True)
class FragmentSelector:
    id: str
    document_path: str
    pointer: str
    purpose: str
    entity: Mapping[str, str] | None


@dataclass(frozen=True, slots=True)
class EfficientFragmentRequest:
    original: ByteSequence
    message_id: str
    in_reply_to: str | None
    inventory: ArtifactIdentity
    max_bytes: int
    include_declared_dependencies: bool
    selectors: tuple[FragmentSelector, ...]


def inspect_efficient_fragment_request(
    source: bytes | bytearray, max_message_bytes: int, max_selectors: int,
) -> EfficientFragmentRequest:
    """Inspect selector syntax and bounds without resolving documents or entities."""
    _require_count(max_selectors, "max_selectors")
    original = ByteSequence.capture(source, max_message_bytes)
    value, message_id, in_reply_to = _envelope(parse_json(original.copy_bytes()), "fragmentRequest")
    body = _object(value, "/payload", ("inventory", "selectors", "includeDeclaredDependencies", "maxBytes"))
    binding = _object(body.get("inventory"), "/payload/inventory", ("sha256", "byteLength"))
    inventory = ArtifactIdentity(_digest(binding.get("sha256"), "/payload/inventory/sha256"),
                                 _byte_length(binding.get("byteLength"), "/payload/inventory/byteLength"))
    max_bytes = _byte_length(body.get("maxBytes"), "/payload/maxBytes")
    include_dependencies = body.get("includeDeclaredDependencies")
    if not max_bytes or type(include_dependencies) is not bool:
        _invalid("/payload")
    requested = _array(body.get("selectors"), "/payload/selectors")
    if not requested:
        _invalid("/payload/selectors")
    if len(requested) > max_selectors:
        raise SdkError("SDK.RESOURCE_LIMIT", "Fragment selector count exceeds its limit.")
    ids: set[str] = set()
    selectors: list[FragmentSelector] = []
    for index, item in enumerate(requested):
        location = f"/payload/selectors/{index}"
        selector = _object(item, location, ("id", "documentPath", "pointer", "purpose", "entity"))
        selector_id = _id(selector.get("id"), location + "/id")
        if selector_id in ids:
            _invalid(location + "/id")
        ids.add(selector_id)
        path, pointer, purpose = selector.get("documentPath"), selector.get("pointer"), selector.get("purpose")
        if not isinstance(path, str) or path.endswith("/"):
            _invalid(location + "/documentPath")
        try:
            path_bytes = path.encode("utf-8")
        except UnicodeEncodeError:
            _invalid(location + "/documentPath")
        decode_zip_path(path_bytes, 0x800)
        if not isinstance(pointer, str) or (pointer and not pointer.startswith("/")) or re.search(r"~(?![01])", pointer):
            _invalid(location + "/pointer")
        if purpose not in ("target", "context", "dependency"):
            _invalid(location + "/purpose")
        entity = None
        if "entity" in selector:
            where = location + "/entity"
            ref = _object(selector["entity"], where, ("domain", "type", "id", "ownerId"))
            domain, entity_type = ref.get("domain"), ref.get("type")
            if (domain not in ("core", "model", "notation", "production", "audio")
                    or not isinstance(entity_type, str) or not re.fullmatch(r"[A-Za-z][A-Za-z0-9._:-]{0,63}", entity_type)):
                _invalid(where)
            fields = {"domain": domain, "type": entity_type, "id": _id(ref.get("id"), where + "/id")}
            if "ownerId" in ref:
                fields["ownerId"] = _id(ref["ownerId"], where + "/ownerId")
            entity = MappingProxyType(fields)
        selectors.append(FragmentSelector(selector_id, path, pointer, purpose, entity))
    return EfficientFragmentRequest(original, message_id, in_reply_to, inventory, max_bytes,
                                    include_dependencies, tuple(selectors))


def resolve_efficient_fragment(
    request: EfficientFragmentRequest, inventory: BoundInventoryInspection,
    local_documents: Mapping[str, ByteSequence], max_payload_bytes: int,
) -> ByteSequence:
    """Build bounded fragment payload bytes from supplied, identity-checked local documents."""
    _require_count(max_payload_bytes, "max_payload_bytes")
    if request.inventory != inventory.inventory_identity:
        _invalid("/inventory")
    value = _object(parse_json(inventory.inventory_bytes.copy_bytes(), require_number_round_trip=True), "/inventory")
    manifest = _object(value.get("manifest"), "/inventory/manifest")
    score_path = _object(manifest.get("score"), "/inventory/manifest/score").get("path")
    document_paths = {score_path}
    for descriptor in _array(manifest.get("documents"), "/inventory/manifest/documents"):
        document_paths.add(_object(descriptor, "/inventory/manifest/documents").get("path"))
    members = {member.path: member for member in inventory.members}
    documents: dict[str, object] = {}
    missing = object()
    entries: list[dict[str, object]] = []
    omissions: list[dict[str, str]] = []
    dependency_members: list[dict[str, object]] = []
    limit = min(request.max_bytes, max_payload_bytes)

    def encode() -> bytes:
        return json.dumps({
            "inventory": request.inventory.as_dict(), "entries": entries, "omissions": omissions,
            "selectionComplete": not omissions,
            "dependencyClosure": "incomplete" if request.include_declared_dependencies else "not-requested",
            "dependencyMembers": dependency_members,
        }, ensure_ascii=False, separators=(",", ":")).encode("utf-8", errors="backslashreplace")

    def omit(selector_id: str, reason: str, detail: str) -> None:
        omissions.append({"selectorId": selector_id, "reason": reason, "detail": detail})

    for selector in request.selectors:
        path = selector.document_path
        member, local = members.get(path), local_documents.get(path)
        entity = selector.entity
        if path not in document_paths or (entity is not None and (
                path != score_path or entity["domain"] != "core" or "ownerId" in entity
                or entity["type"] not in ("track", "section"))):
            omit(selector.id, "unsupported", "Selector requires unsupported document or entity resolution.")
            continue
        if member is None or local is None:
            omit(selector.id, "not-found", "Pinned document bytes are unavailable.")
            continue
        if path not in documents:
            document = missing
            if local.byte_length == member.byte_length and local.identify().sha256 == member.sha256:
                try:
                    document = parse_json(local.copy_bytes(), require_number_round_trip=True)
                except SdkError:
                    pass
            documents[path] = document
        if documents[path] is missing:
            omit(selector.id, "unsupported", "Local bytes do not identify a supported pinned JSON document.")
            continue
        selected = _resolve_pointer(documents[path], selector.pointer, missing)
        if selected is missing:
            omit(selector.id, "not-found", "JSON Pointer does not exist in the pinned document.")
            continue
        if entity is not None and not _matches_fragment_core_entity(documents[path], selector.pointer, selected, entity):
            omit(selector.id, "not-found", "Core entity does not match the selected value.")
            continue
        entries.append({"selectorId": selector.id, "documentPath": path, "documentSha256": member.sha256,
                        "pointer": selector.pointer, "purpose": selector.purpose, "value": selected})
        if len(encode()) > limit:
            entries.pop()
            omit(selector.id, "too-large", "Exact value exceeds the fragment payload budget.")
    output = encode()
    while len(output) > limit and entries:
        selector_id = str(entries.pop()["selectorId"])
        omit(selector_id, "too-large", "Exact value exceeds the fragment payload budget.")
        output = encode()
    if request.include_declared_dependencies:
        asset_paths = {asset["id"]: asset["path"] for asset in manifest["assets"]}
        matched = {item.resource_id: item.asset_id for item in inventory.binding_evidence
                   if item.document_path == score_path and item.resource_kind == "coreResource"
                   and item.status == "matched-declaration"}
        seen: set[str] = set()
        for entry in entries:
            if entry["documentPath"] != score_path or not re.fullmatch(r"/resources/(?:0|[1-9][0-9]*)", str(entry["pointer"])):
                continue
            resource = _resolve_pointer(entry["value"], "/id", None)
            path = asset_paths.get(matched.get(resource)) if isinstance(resource, str) else None
            if path is None or path in seen or path not in members:
                continue
            seen.add(path)
            member = members[path]
            dependency_members.append({"path": path, "mediaType": member.media_type,
                                       "blob": {"sha256": member.sha256, "byteLength": member.byte_length}})
            candidate = encode()
            if len(candidate) > limit:
                dependency_members.pop()
            else:
                output = candidate
    return ByteSequence.capture(output, limit)





@dataclass(frozen=True, slots=True)
class EfficientFragmentResponse:
    original: ByteSequence
    message_id: str
    in_reply_to: str | None
    entry_count: int
    omission_count: int
    selection_complete: bool
    reported_dependency_closure: str


def inspect_efficient_fragment_response(
    source: bytes | bytearray, max_message_bytes: int, request: EfficientFragmentRequest,
    inventory: BoundInventoryInspection,
) -> EfficientFragmentResponse:
    """Inspect response coverage and inventory bindings, retaining the original envelope."""
    original = ByteSequence.capture(source, max_message_bytes)
    raw = original.copy_bytes()
    value, message_id, in_reply_to = _envelope(parse_json(raw, require_number_round_trip=True), "fragment")
    if in_reply_to is not None and in_reply_to != request.message_id:
        _invalid("/inReplyTo")
    body = _object(value, "/payload", (
        "inventory", "entries", "omissions", "selectionComplete", "dependencyClosure", "dependencyMembers",
    ))
    if json_member_byte_length(raw, "payload") > request.max_bytes:
        raise SdkError("SDK.RESOURCE_LIMIT", "Fragment payload exceeds the requested byte limit.")
    pin = _object(body.get("inventory"), "/payload/inventory", ("sha256", "byteLength"))
    identity = ArtifactIdentity(_digest(pin.get("sha256"), "/payload/inventory/sha256"),
                                _byte_length(pin.get("byteLength"), "/payload/inventory/byteLength"))
    if identity != request.inventory or identity != inventory.inventory_identity:
        _invalid("/payload/inventory")
    pending = {selector.id: selector for selector in request.selectors}
    members = {member.path: member for member in inventory.members}
    view = _object(parse_json(inventory.inventory_bytes.copy_bytes(), require_number_round_trip=True), "/inventory")
    manifest = _object(view.get("manifest"), "/inventory/manifest")
    documents = {_object(manifest.get("score"), "/inventory/manifest/score").get("path")}
    for item in _array(manifest.get("documents"), "/inventory/manifest/documents"):
        documents.add(_object(item, "/inventory/manifest/documents").get("path"))
    entries = _array(body.get("entries"), "/payload/entries")
    for item in entries:
        entry = _object(item, "/payload/entries", ("selectorId", "documentPath", "documentSha256", "pointer", "purpose", "value"))
        selector = pending.pop(_id(entry.get("selectorId"), "/payload/entries/selectorId"), None)
        if selector is None or selector.document_path not in documents:
            _invalid("/payload/entries")
        member = members.get(selector.document_path)
        if (member is None or entry.get("documentPath") != selector.document_path
                or entry.get("pointer") != selector.pointer or entry.get("purpose") != selector.purpose
                or "value" not in entry or entry.get("documentSha256") != member.sha256):
            _invalid("/payload/entries")
    omissions = _array(body.get("omissions"), "/payload/omissions")
    for item in omissions:
        entry = _object(item, "/payload/omissions", ("selectorId", "reason", "detail"))
        selector_id = _id(entry.get("selectorId"), "/payload/omissions/selectorId")
        if (pending.pop(selector_id, None) is None
                or entry.get("reason") not in ("not-found", "not-authorized", "too-large", "unsupported", "dependency-unavailable")
                or not isinstance(entry.get("detail"), str) or not entry["detail"]):
            _invalid("/payload/omissions")
    if pending or body.get("selectionComplete") is not (not omissions):
        _invalid("/payload/selectionComplete")
    dependencies = _array(body.get("dependencyMembers"), "/payload/dependencyMembers")
    closure = body.get("dependencyClosure")
    if request.include_declared_dependencies:
        if closure not in ("complete", "incomplete"):
            _invalid("/payload/dependencyClosure")
    elif closure != "not-requested" or dependencies:
        _invalid("/payload/dependencyClosure")
    seen: set[str] = set()
    for item in dependencies:
        entry = _object(item, "/payload/dependencyMembers", ("path", "blob", "mediaType"))
        path = entry.get("path")
        if not isinstance(path, str) or path in seen:
            _invalid("/payload/dependencyMembers")
        member = members.get(path)
        blob = _object(entry.get("blob"), "/payload/dependencyMembers/blob", ("sha256", "byteLength"))
        if (member is None or entry.get("mediaType") != member.media_type or blob.get("sha256") != member.sha256
                or _byte_length(blob.get("byteLength"), "/payload/dependencyMembers/blob/byteLength") != member.byte_length):
            _invalid("/payload/dependencyMembers")
        seen.add(path)
    return EfficientFragmentResponse(original, message_id, in_reply_to, len(entries), len(omissions), not omissions, closure)


def _matches_fragment_core_entity(doc: object, pointer: str, selected: object, entity: Mapping[str, str]) -> bool:
    parent = "/tracks" if entity["type"] == "track" else "/timeline/sections"
    if (not isinstance(doc, dict) or doc.get("format") != "OSTF" or doc.get("version") != "5.4.0"
            or not pointer.startswith(parent + "/") or not re.fullmatch(r"0|[1-9][0-9]*", pointer[len(parent) + 1:])):
        return False
    collection = _resolve_pointer(doc, parent, None)
    return (isinstance(selected, dict) and selected.get("id") == entity["id"] and isinstance(collection, list)
            and sum(isinstance(item, dict) and item.get("id") == entity["id"] for item in collection) == 1)


def verify_efficient_fragment_values(
    source: bytes | bytearray, max_message_bytes: int, request: EfficientFragmentRequest,
    inventory: BoundInventoryInspection, local_documents: Mapping[str, ByteSequence],
) -> tuple[EfficientFragmentResponse, tuple[tuple[str, str], ...]]:
    """Return response inspection and per-entry evidence against supplied pinned documents."""
    inspection = inspect_efficient_fragment_response(source, max_message_bytes, request, inventory)
    root = _object(parse_json(inspection.original.copy_bytes(), require_number_round_trip=True), "")
    payload = _object(root["payload"], "/payload")
    selectors = {selector.id: selector for selector in request.selectors}
    members = {member.path: member for member in inventory.members}
    view = _object(parse_json(inventory.inventory_bytes.copy_bytes(), require_number_round_trip=True), "/inventory")
    score_path = view["manifest"]["score"]["path"]
    documents: dict[str, object] = {}
    missing = object()
    evidence = []
    for entry in payload["entries"]:
        selector_id = entry["selectorId"]
        selector = selectors[selector_id]
        path = selector.document_path
        local = local_documents.get(path)
        member = members[path]
        status = "document-unavailable"
        if local is not None:
            if path not in documents:
                doc = missing
                if local.byte_length == member.byte_length and local.identify().sha256 == member.sha256:
                    try:
                        doc = parse_json(local.copy_bytes(), require_number_round_trip=True)
                    except SdkError:
                        pass
                documents[path] = doc
            doc = documents[path]
            if doc is missing:
                status = "document-not-verified"
            else:
                selected = _resolve_pointer(doc, selector.pointer, missing)
                entity = selector.entity
                if selected is missing or not _equal_json(selected, entry["value"]):
                    status = "value-mismatch"
                elif entity is None:
                    status = "verified"
                elif (path != score_path or entity["domain"] != "core" or "ownerId" in entity
                      or entity["type"] not in ("track", "section")):
                    status = "entity-unsupported"
                elif _matches_fragment_core_entity(doc, selector.pointer, selected, entity):
                    status = "verified"
                else:
                    status = "entity-mismatch"
        evidence.append((selector_id, status))
    return inspection, tuple(evidence)


@dataclass(frozen=True, slots=True)
class _RecipeCopy:
    pointer: str
    length: int
    local: ByteSequence
    offset: int
    sha256: str


@dataclass(frozen=True, slots=True)
class _RecipeLiteral:
    pointer: str
    length: int
    data: object
    sha256: str


def reconstruct_efficient_blob_recipe(
    source: bytes | bytearray, max_recipe_bytes: int, max_output_bytes: int, max_segments: int,
    local_blobs: Mapping[str, ByteSequence],
) -> ByteSequence:
    """Reconstruct exact output bytes from a recipe and explicitly supplied immutable sources."""
    _require_count(max_output_bytes, "max_output_bytes")
    _require_count(max_segments, "max_segments")
    original = ByteSequence.capture(source, max_recipe_bytes)
    recipe = _object(parse_json(original.copy_bytes()), "", ("output", "segments"))
    output = _object(recipe.get("output"), "/output", ("sha256", "byteLength"))
    size = _byte_length(output.get("byteLength"), "/output/byteLength")
    expected = _digest(output.get("sha256"), "/output/sha256")
    segments = _array(recipe.get("segments"), "/segments")
    if size > max_output_bytes or len(segments) > max_segments:
        raise SdkError("SDK.RESOURCE_LIMIT", "Blob recipe exceeds the output or segment limit.")
    if not segments:
        _invalid("/segments")
    staged: list[_RecipeCopy | _RecipeLiteral] = []
    total = 0
    for i, item in enumerate(segments):
        pointer = f"/segments/{i}"
        segment = _object(item, pointer)
        length = _byte_length(segment.get("byteLength"), pointer + "/byteLength")
        if length > size - total:
            _invalid(pointer + "/byteLength")
        total += length
        if segment.get("kind") == "copy":
            _object(segment, pointer, ("kind", "source", "offset", "byteLength"))
            blob = _object(segment.get("source"), pointer + "/source", ("sha256", "byteLength"))
            source_size = _byte_length(blob.get("byteLength"), pointer + "/source/byteLength")
            sha256 = _digest(blob.get("sha256"), pointer + "/source/sha256")
            offset = _byte_length(segment.get("offset"), pointer + "/offset")
            if not length or offset > source_size or length > source_size - offset:
                _invalid(pointer)
            local = local_blobs.get(sha256)
            if local is None:
                raise SdkError("SDK.UNRESOLVED_RESOURCE", "Blob recipe copy source is unavailable.")
            if local.byte_length != source_size:
                _invalid(pointer + "/source")
            staged.append(_RecipeCopy(pointer, length, local, offset, sha256))
        elif segment.get("kind") == "literal":
            _object(segment, pointer, ("kind", "byteLength", "sha256", "dataBase64"))
            sha256 = _digest(segment.get("sha256"), pointer + "/sha256")
            staged.append(_RecipeLiteral(pointer, length, segment.get("dataBase64"), sha256))
        else:
            _invalid(pointer + "/kind")
    if total != size:
        _invalid("/segments")
    output_bytes = bytearray(size)
    verified: set[str] = set()
    position = 0
    for piece in staged:
        if isinstance(piece, _RecipeCopy):
            if piece.sha256 not in verified:
                if piece.local.identify().sha256 != piece.sha256:
                    _invalid(piece.pointer + "/source")
                verified.add(piece.sha256)
            data = piece.local.copy_range(piece.offset, piece.length, max_output_bytes)
        else:
            literal = _decode_exact_base64(piece.data, piece.length, max_output_bytes, piece.pointer + "/dataBase64")
            if literal.identify().sha256 != piece.sha256:
                _invalid(piece.pointer + "/sha256")
            data = literal.copy_bytes()
        output_bytes[position:position + piece.length] = data
        position += piece.length
    result = ByteSequence.capture(output_bytes, max_output_bytes)
    if result.identify().sha256 != expected:
        _invalid("/output/sha256")
    return result


@dataclass(frozen=True, slots=True)
class EfficientProposalInspection:
    original: ByteSequence
    message_id: str
    in_reply_to: str | None
    transaction_id: str
    idempotency_key: str
    proposal_id: str
    proposal_bytes: ByteSequence
    proposal_identity: ArtifactIdentity
    base_inventory_present: bool
    result_inventory_present: bool
    recipe_outputs_checked: bool
    member_changes_checked: bool = False
    document_scopes: tuple[tuple[str, str], ...] = ()
    base_inventory: BoundInventoryInspection | None = None
    result_inventory: BoundInventoryInspection | None = None


def _blob_identity(value: object, pointer: str) -> ArtifactIdentity:
    blob = _object(value, pointer, ("sha256", "byteLength"))
    return ArtifactIdentity(_digest(blob.get("sha256"), pointer + "/sha256"),
                            _byte_length(blob.get("byteLength"), pointer + "/byteLength"))


def make_efficient_proposal(
    base_source: bytes | bytearray, result_source: bytes | bytearray, intent: bytes | bytearray, limits: OstfpLimits, *,
    max_proposal_bytes: int, max_inventory_bytes: int, max_record_bytes: int, max_message_bytes: int,
) -> EfficientProposalInspection:
    """Bind explicit write scopes to two closed 5.4 snapshots and author a propose message."""
    _require_count(max_message_bytes, "max_message_bytes")
    raw_plan = ByteSequence.capture(intent, max_proposal_bytes)
    plan = _object(parse_json(raw_plan.copy_bytes(), require_number_round_trip=True), "/intent",
                   ("messageId", "transactionId", "idempotencyKey", "id", "origin", "description", "documents", "assets"))
    base = make_musical_snapshot_inventory(base_source, limits, max_inventory_bytes, max_record_bytes)
    result = make_musical_snapshot_inventory(result_source, limits, max_inventory_bytes, max_record_bytes)
    old = {row.path: row.sha256 for row in base.inventory.members}
    current = {row.path: row.sha256 for row in result.inventory.members}

    def changes(kind):
        output = []
        keys = ("path", "operation", "allowedPointers", "protectedPointers") if kind == "documents" else ("path", "operation")
        for index, item in enumerate(_array(plan.get(kind), "/intent/" + kind)):
            pointer = f"/intent/{kind}/{index}"
            row = _object(item, pointer, keys)
            path = row.get("path")
            if not isinstance(path, str):
                _invalid(pointer + "/path")
            change = {"path": path, "operation": row.get("operation")}
            if path in old:
                change["expectedSha256"] = old[path]
            if path in current:
                change["resultSha256"] = current[path]
            if kind == "documents":
                change.update(allowedPointers=row.get("allowedPointers"), protectedPointers=row.get("protectedPointers"))
            output.append(change)
        return output

    def identity(row):
        return {"sha256": row.sha256, "byteLength": row.byte_length}

    def encode(value):
        return json.dumps(value, ensure_ascii=False, separators=(",", ":")).encode("utf-8")

    proposal = {"id": plan.get("id"), "baseInventory": identity(base.inventory.inventory_identity),
                "resultInventory": identity(result.inventory.inventory_identity), "documents": changes("documents"),
                "assets": changes("assets"), "recipes": [], "origin": plan.get("origin")}
    if "description" in plan:
        proposal["description"] = plan["description"]
    data = ByteSequence.capture(encode(proposal), max_proposal_bytes)
    bound = dict(identity(data.identify()), dataBase64="", value=proposal)
    message = {"protocol": "OSTF-Efficient-Exchange", "protocolVersion": "1.0.0", "messageId": plan.get("messageId"),
               "operation": "propose", "payload": {"transactionId": plan.get("transactionId"),
               "idempotencyKey": plan.get("idempotencyKey"), "proposal": bound}}
    if len(encode(message)) + 4 * ((data.byte_length + 2) // 3) > max_message_bytes:
        raise SdkError("SDK.RESOURCE_LIMIT", "Propose envelope exceeds its message limit.")
    bound["dataBase64"] = b64encode(data.copy_bytes()).decode("ascii")
    local = tuple({path: state.project.read_member(path) for path in state.project.member_paths} for state in (base, result))
    return inspect_efficient_proposal(encode(message), max_message_bytes, max_proposal_bytes, max_inventory_bytes,
                                      (base.inventory, result.inventory), local)


def inspect_efficient_proposal(
    source: bytes | bytearray, max_message_bytes: int, max_proposal_bytes: int, max_inventory_bytes: int,
    retained_inventories: tuple[BoundInventoryInspection, ...] | list[BoundInventoryInspection] = (),
    local_documents: tuple[Mapping[str, ByteSequence], Mapping[str, ByteSequence]] | None = None,
) -> EfficientProposalInspection:
    """Inspect a propose message without staging or applying its proposal."""
    _require_count(max_proposal_bytes, "max_proposal_bytes")
    _require_count(max_inventory_bytes, "max_inventory_bytes")
    original = ByteSequence.capture(source, max_message_bytes)
    payload, message_id, in_reply_to = _envelope(parse_json(original.copy_bytes(), require_number_round_trip=True), "propose")
    body = _object(payload, "/payload", ("transactionId", "idempotencyKey", "proposal", "inventories"))
    transaction_id = _id(body.get("transactionId"), "/payload/transactionId")
    key = body.get("idempotencyKey")
    if not isinstance(key, str) or not 1 <= len(key) <= 200:
        _invalid("/payload/idempotencyKey")
    bound = _object(body.get("proposal"), "/payload/proposal", ("sha256", "byteLength", "dataBase64", "value"))
    expected = _blob_identity({"sha256": bound.get("sha256"), "byteLength": bound.get("byteLength")}, "/payload/proposal")
    if not expected.byte_length:
        _invalid("/payload/proposal/byteLength")
    if expected.byte_length > max_proposal_bytes:
        raise SdkError("SDK.RESOURCE_LIMIT", "Proposal exceeds its decoded byte limit.")
    proposal_bytes = _decode_exact_base64(bound.get("dataBase64"), expected.byte_length,
                                         max_proposal_bytes, "/payload/proposal/dataBase64")
    proposal_identity = proposal_bytes.identify()
    if proposal_identity != expected:
        _invalid("/payload/proposal/sha256")
    proposal = _object(parse_json(proposal_bytes.copy_bytes(), require_number_round_trip=True), "/payload/proposal/value",
                       ("id", "baseInventory", "resultInventory", "documents", "assets", "recipes", "origin", "description"))
    if not _equal_json(proposal, bound.get("value")):
        _invalid("/payload/proposal/value")
    proposal_id = _id(proposal.get("id"), "/payload/proposal/value/id")
    if proposal.get("origin") not in ("user-authored", "implementation-authored", "authored-fixture"):
        _invalid("/payload/proposal/value/origin")
    if "description" in proposal and (not isinstance(proposal["description"], str) or not proposal["description"]):
        _invalid("/payload/proposal/value/description")
    changes = _inspect_proposal_changes(proposal)
    base = _blob_identity(proposal.get("baseInventory"), "/payload/proposal/value/baseInventory")
    result = _blob_identity(proposal.get("resultInventory"), "/payload/proposal/value/resultInventory")
    embedded = _array(body.get("inventories", []), "/payload/inventories")
    if len(embedded) > 2:
        _invalid("/payload/inventories")
    inventories = {inventory.inventory_identity: inventory for inventory in retained_inventories
                   if inventory.inventory_identity in (base, result)}
    seen: set[ArtifactIdentity] = set()
    for record in embedded:
        inventory = _inspect_inventory_record(original, record, max_inventory_bytes)
        identity = inventory.inventory_identity
        if identity not in (base, result) or identity in seen:
            _invalid("/payload/inventories")
        seen.add(identity)
        inventories[identity] = inventory
    base_inventory, result_inventory = inventories.get(base), inventories.get(result)
    for inventory in (base_inventory, result_inventory):
        if inventory is None:
            continue
        view = _object(parse_json(inventory.inventory_bytes.copy_bytes(), require_number_round_trip=True), "/inventory")
        manifest = _object(view.get("manifest"), "/inventory/manifest")
        score = _object(manifest.get("score"), "/inventory/manifest/score")
        if inventory.kind != "musical-snapshot" or score.get("format") != "OSTF" or score.get("version") != "5.4.0":
            _invalid("/payload/inventories")
    if base_inventory is not None and result_inventory is not None and base_inventory.project_id != result_inventory.project_id:
        _invalid("/payload/inventories")
    if base_inventory is not None and result_inventory is not None:
        _compare_proposal_members(changes, base_inventory, result_inventory)
    document_scopes = _check_proposal_document_scopes(changes, base_inventory, result_inventory, local_documents)
    result_members = {ArtifactIdentity(member.sha256, member.byte_length)
                      for member in result_inventory.members} if result_inventory else set()
    outputs: set[str] = set()
    path = "/payload/proposal/value/recipes"
    for item in _array(proposal.get("recipes"), path):
        recipe = _object(item, path, ("output", "segments"))
        output = _blob_identity(recipe.get("output"), path + "/output")
        if (not _array(recipe.get("segments"), path + "/segments") or output.sha256 in outputs
                or (result_inventory is not None and output not in result_members)):
            _invalid(path)
        outputs.add(output.sha256)
    return EfficientProposalInspection(original, message_id, in_reply_to, transaction_id, key, proposal_id,
                                       proposal_bytes, proposal_identity, base_inventory is not None,
                                       result_inventory is not None, result_inventory is not None,
                                       base_inventory is not None and result_inventory is not None, document_scopes,
                                       base_inventory, result_inventory)


@dataclass(frozen=True, slots=True)
class _ProposalChange:
    kind: str
    before: str | None
    after: str | None
    allowed: tuple[str, ...]
    protected: tuple[str, ...]


def _inspect_proposal_changes(proposal: dict) -> dict[str, _ProposalChange]:
    changes: dict[str, _ProposalChange] = {}
    for kind in ("document", "asset"):
        group = f"/payload/proposal/value/{kind}s"
        for index, item in enumerate(_array(proposal.get(kind + "s"), group)):
            pointer = f"{group}/{index}"
            keys = ("path", "operation", "expectedSha256", "resultSha256")
            if kind == "document":
                keys += ("allowedPointers", "protectedPointers")
            change = _object(item, pointer, keys)
            path, operation = change.get("path"), change.get("operation")
            if not isinstance(path, str) or path.endswith("/") or path in ("manifest.json", "mimetype") or path in changes:
                _invalid(pointer + "/path")
            try:
                path_bytes = path.encode("utf-8")
            except UnicodeEncodeError:
                _invalid(pointer + "/path")
            decode_zip_path(path_bytes, 0x800)
            if operation not in ("add", "replace", "remove"):
                _invalid(pointer + "/operation")
            has_before, has_after = "expectedSha256" in change, "resultSha256" in change
            if has_before != (operation != "add") or has_after != (operation != "remove"):
                _invalid(pointer)
            before = _digest(change["expectedSha256"], pointer + "/expectedSha256") if has_before else None
            after = _digest(change["resultSha256"], pointer + "/resultSha256") if has_after else None
            allowed, protected = [], []
            if kind == "document":
                allowed = _array(change.get("allowedPointers"), pointer + "/allowedPointers")
                protected = _array(change.get("protectedPointers"), pointer + "/protectedPointers")
                for values in (allowed, protected):
                    if any(not isinstance(value, str) or (value and not value.startswith("/"))
                           or re.search(r"~(?![01])", value) for value in values):
                        _invalid(pointer)
                    if len(set(values)) != len(values):
                        _invalid(pointer)
                if not allowed or (operation != "replace" and allowed != [""]):
                    _invalid(pointer)
            changes[path] = _ProposalChange(kind, before, after, tuple(allowed), tuple(protected))
    return changes


def _compare_proposal_members(
    changes: dict[str, _ProposalChange], before: BoundInventoryInspection, after: BoundInventoryInspection,
) -> None:
    def snapshot(inventory: BoundInventoryInspection):
        view = _object(parse_json(inventory.inventory_bytes.copy_bytes(), require_number_round_trip=True), "/inventory")
        manifest = _object(view.get("manifest"), "/inventory/manifest")
        descriptors = {}
        for kind, rows in (
            ("document", [manifest["score"], *manifest["documents"]]),
            ("asset", manifest["assets"]),
        ):
            for value in rows:
                descriptors[value["path"]] = (kind, value)
        return manifest, descriptors, {member.path: member for member in inventory.members}

    left, left_desc, left_members = snapshot(before)
    right, right_desc, right_members = snapshot(after)
    missing = object()
    for key in ("packageFormat", "packageVersion", "projectId", "title", "metadata", "extensions"):
        if not _equal_json(left.get(key, missing), right.get(key, missing)):
            _invalid(f"/inventory/manifest/{key}")
    def bindings(manifest: dict):
        assets = {asset["id"]: asset["path"] for asset in manifest["assets"]}
        entries = {(binding["documentPath"], binding["resourceKind"], binding["resourceId"]): binding
                   for binding in manifest["bindings"]}
        return assets, entries

    old_assets, old_bindings = bindings(left)
    new_assets, new_bindings = bindings(right)
    for key in old_bindings.keys() | new_bindings.keys():
        a, b = old_bindings.get(key), new_bindings.get(key)
        if _equal_json(a, b):
            continue
        for binding, assets in ((a, old_assets), (b, new_assets)):
            if binding is not None and binding["documentPath"] not in changes and assets[binding["assetId"]] not in changes:
                _invalid("/inventory/manifest/bindings")
    for path in (left_members.keys() | right_members.keys() | changes.keys()) - {"manifest.json"}:
        a, b = left_members.get(path), right_members.get(path)
        a_desc, b_desc = left_desc.get(path), right_desc.get(path)
        change = changes.get(path)
        if change is None:
            if a != b or (a_desc is None) != (b_desc is None) or (
                    a_desc is not None and b_desc is not None and
                    (a_desc[0] != b_desc[0] or not _equal_json(a_desc[1], b_desc[1]))):
                _invalid("/payload/proposal/value")
            continue
        if ((a is None and b is None) or change.before != (a.sha256 if a else None)
                or change.after != (b.sha256 if b else None)
                or (a is not None and (a_desc is None or a_desc[0] != change.kind))
                or (b is not None and (b_desc is None or b_desc[0] != change.kind))):
            _invalid("/payload/proposal/value")


def _check_proposal_document_scopes(
    changes: dict[str, _ProposalChange], before: BoundInventoryInspection | None, after: BoundInventoryInspection | None,
    local: tuple[Mapping[str, ByteSequence], Mapping[str, ByteSequence]] | None,
) -> tuple[tuple[str, str], ...]:
    missing = object()
    before_members = {member.path: member for member in before.members} if before else {}
    after_members = {member.path: member for member in after.members} if after else {}
    left, right = local if local is not None else ({}, {})

    def read(path: str, data: ByteSequence | None, member: InventoryMember | None) -> object:
        if data is None or member is None:
            return missing
        if data.byte_length != member.byte_length or data.identify().sha256 != member.sha256:
            _invalid("/localDocuments/" + _escape_scope_token(path))
        return parse_json(data.copy_bytes(), require_number_round_trip=True)

    evidence = []
    for path, change in changes.items():
        if change.kind != "document":
            continue
        a = read(path, left.get(path), before_members.get(path))
        b = read(path, right.get(path), after_members.get(path))
        if (before is None or after is None or (change.before is not None and a is missing)
                or (change.after is not None and b is missing)):
            evidence.append((path, "not-available"))
            continue
        for pointer in change.protected:
            previous = _resolve_pointer(a, pointer, missing)
            if (previous is missing or not _equal_json(previous, _resolve_pointer(b, pointer, missing))
                    or not _protected_array_positions_match(a, b, pointer, missing)):
                _invalid(pointer)
        _inspect_scoped_difference(a, b, "", change.allowed, missing)
        evidence.append((path, "checked"))
    return tuple(evidence)


def _escape_scope_token(key: str) -> str:
    return key.replace("~", "~0").replace("/", "~1")


def _inspect_scoped_difference(
    a: object, b: object, path: str, allowed: tuple[str, ...], missing: object,
) -> None:
    if _equal_json(a, b) or any(path == prefix or path.startswith(prefix + "/") for prefix in allowed):
        return
    if isinstance(a, list) and isinstance(b, list):
        if len(a) != len(b):
            _invalid(path)
        def counts(values: list) -> dict[str, int]:
            result: dict[str, int] = {}
            for item in values:
                identity = item.get("id") if isinstance(item, dict) else None
                if isinstance(identity, str):
                    result[identity] = result.get(identity, 0) + 1
            return result

        left_ids, right_ids = counts(a), counts(b)
        for i, (left, right) in enumerate(zip(a, b)):
            if _equal_json(left, right):
                continue
            identity = left.get("id") if isinstance(left, dict) else None
            if (not isinstance(identity, str) or not isinstance(right, dict) or identity != right.get("id")
                    or left_ids.get(identity) != 1 or right_ids.get(identity) != 1):
                _invalid(path)
            _inspect_scoped_difference(left, right, f"{path}/{i}", allowed, missing)
        return
    if isinstance(a, dict) and isinstance(b, dict):
        for key in a.keys() | b.keys():
            _inspect_scoped_difference(a.get(key, missing), b.get(key, missing),
                                       path + "/" + _escape_scope_token(key), allowed, missing)
        return
    _invalid(path)


def _protected_array_positions_match(a: object, b: object, pointer: str, missing: object) -> bool:
    if not pointer:
        return True
    prefix = ""
    for step in pointer[1:].split("/"):
        parent_a = _resolve_pointer(a, prefix, missing)
        parent_b = _resolve_pointer(b, prefix, missing)
        prefix += "/" + step
        if isinstance(parent_a, list) or isinstance(parent_b, list):
            if not isinstance(parent_a, list) or not isinstance(parent_b, list):
                return False
            left = _resolve_pointer(parent_a, "/" + step, missing)
            right = _resolve_pointer(parent_b, "/" + step, missing)
            if _equal_json(left, right):
                continue
            identity = _resolve_pointer(left, "/id", missing)
            if (not isinstance(identity, str) or identity != _resolve_pointer(right, "/id", missing)
                    or sum(_resolve_pointer(item, "/id", missing) == identity for item in parent_a) != 1
                    or sum(_resolve_pointer(item, "/id", missing) == identity for item in parent_b) != 1):
                return False
    return True


@dataclass(frozen=True, slots=True)
class EfficientProposalResources:
    proposal_identity: ArtifactIdentity
    state: Literal["waiting-resources", "local-checks-passed"]
    missing_blobs: tuple[ArtifactIdentity, ...]
    document_scopes: tuple[tuple[str, str], ...] = ()


def check_efficient_proposal_resources(
    source: bytes | bytearray, max_message_bytes: int, max_proposal_bytes: int, max_inventory_bytes: int,
    retained_inventories: tuple[BoundInventoryInspection, ...] | list[BoundInventoryInspection],
    local_blobs: Mapping[str, ByteSequence], limits: OstfpLimits,
) -> EfficientProposalResources:
    """Check exact local resources and native members without publishing or staging state."""
    proposal = inspect_efficient_proposal(source, max_message_bytes, max_proposal_bytes,
                                         max_inventory_bytes, retained_inventories)
    base, result = proposal.base_inventory, proposal.result_inventory
    view = _object(parse_json(proposal.proposal_bytes.copy_bytes(), require_number_round_trip=True), "/proposal")
    missing: dict[ArtifactIdentity, None] = {}
    if base is None:
        missing[_blob_identity(view.get("baseInventory"), "/proposal/baseInventory")] = None
    if result is None:
        missing[_blob_identity(view.get("resultInventory"), "/proposal/resultInventory")] = None
    selected: dict[str, ByteSequence] = {}
    recipes = {_blob_identity(recipe["output"], "/proposal/recipes/output").sha256: recipe
               for recipe in view["recipes"]}
    candidates = [(member, index == 0) for index, inventory in enumerate((base, result)) if inventory is not None
                  for member in inventory.members]
    inputs = {member.sha256: data for member, _ in candidates if (data := local_blobs.get(member.sha256)) is not None}
    sources_by_recipe: dict[str, list[ArtifactIdentity]] = {}
    for member, is_base in candidates:
        recipe = recipes.get(member.sha256)
        if is_base or member.sha256 in inputs or member.sha256 in sources_by_recipe or recipe is None:
            continue
        sources = []
        for item in recipe["segments"]:
            segment = _object(item, "/proposal/recipes/segments")
            if segment.get("kind") == "copy":
                identity = _blob_identity(segment.get("source"), "/proposal/recipes/segments/source")
                sources.append(identity)
                data = local_blobs.get(identity.sha256)
                if data is not None:
                    inputs[identity.sha256] = data
        sources_by_recipe[member.sha256] = sources
    remaining_recipe_bytes = limits.max_expanded_bytes
    for member, is_base in candidates:
        identity = ArtifactIdentity(member.sha256, member.byte_length)
        data = inputs.get(member.sha256)
        if data is None and not is_base:
            data = selected.get(member.sha256)
            recipe = recipes.get(member.sha256)
            if data is None and recipe is not None:
                unavailable = [item for item in sources_by_recipe.get(member.sha256, ()) if item.sha256 not in inputs]
                if unavailable:
                    for item in unavailable:
                        missing[item] = None
                    continue
                raw = json.dumps(recipe, ensure_ascii=False, separators=(",", ":")).encode("utf-8", errors="backslashreplace")
                data = reconstruct_efficient_blob_recipe(raw, max_proposal_bytes, remaining_recipe_bytes,
                                                         len(recipe["segments"]), inputs)
                remaining_recipe_bytes -= data.byte_length
        if data is None:
            missing[identity] = None
        else:
            if data.byte_length != member.byte_length or data.identify() != identity:
                _invalid("/localBlobs")
            selected[member.sha256] = data
    if base is None or result is None or missing:
        return EfficientProposalResources(proposal.proposal_identity, "waiting-resources", tuple(missing))

    def native_candidate(inventory: BoundInventoryInspection) -> dict[str, ByteSequence]:
        view = _object(parse_json(inventory.inventory_bytes.copy_bytes(), require_number_round_trip=True), "/inventory")
        manifest = _object(view.get("manifest"), "/inventory/manifest")
        score_path = _object(manifest.get("score"), "/inventory/manifest/score")["path"]
        local = {member.path: selected[member.sha256] for member in inventory.members}
        manifest_bytes = local["manifest.json"]
        if not _equal_json(parse_json(manifest_bytes.copy_bytes(), require_number_round_trip=True), manifest):
            _invalid("/inventory/manifest")
        mime = local.get("mimetype")
        if mime is None:
            data = b"application/vnd.ostf-project+zip"
            mime = ByteSequence.capture(data, len(data))
        trailing = [(path, blob) for path, blob in local.items() if path not in ("manifest.json", score_path, "mimetype")]
        archive = _write_stored_ostfp(score_path, mime, manifest_bytes, local[score_path], trailing, limits)
        native = inspect_ostfp(archive.copy_bytes(), limits)
        if native.required_opaque_document_paths:
            raise SdkError("SDK.UNSUPPORTED_FORMAT", "Required opaque documents prevent local native validation.")
        return local

    before, after = native_candidate(base), native_candidate(result)
    evidence = _check_proposal_document_scopes(_inspect_proposal_changes(view), base, result, (before, after))
    return EfficientProposalResources(proposal.proposal_identity, "local-checks-passed", (), evidence)


@dataclass(frozen=True, slots=True)
class EfficientTransactionRequest:
    original: ByteSequence
    operation: Literal["statusRequest", "discard"]
    message_id: str
    in_reply_to: str | None
    transaction_id: str
    proposal_sha256: str


def inspect_efficient_transaction_request(
    source: bytes | bytearray, max_message_bytes: int, operation: Literal["statusRequest", "discard"],
) -> EfficientTransactionRequest:
    """Inspect a read or discard request without changing the transaction store."""
    if operation not in ("statusRequest", "discard"):
        _invalid("/operation")
    original = ByteSequence.capture(source, max_message_bytes)
    payload, message_id, in_reply_to = _envelope(parse_json(original.copy_bytes()), operation)
    body = _object(payload, "/payload", ("transactionId", "proposalSha256"))
    return EfficientTransactionRequest(original, operation, message_id, in_reply_to,
                                       _id(body.get("transactionId"), "/payload/transactionId"),
                                       _digest(body.get("proposalSha256"), "/payload/proposalSha256"))

_DIAGNOSTIC_CODES = frozenset((
    "unsupported-operation", "unsupported-family", "unsupported-capability", "access-denied", "limit-exceeded",
    "missing-resource", "invalid-inventory", "byte-mismatch", "invalid-fragment", "invalid-proposal",
    "scope-conflict", "protected-change", "stale-base", "idempotency-conflict", "already-terminal",
    "transaction-expired", "outcome-unknown", "internal-error",
))


@dataclass(frozen=True, slots=True)
class EfficientStatusDiagnostic:
    code: str
    message: str
    path: str | None
    pointer: str | None


@dataclass(frozen=True, slots=True)
class EfficientProposalStatus:
    original: ByteSequence
    message_id: str
    in_reply_to: str | None
    transaction_id: str
    proposal_sha256: str
    sequence: int
    state: str
    missing_blobs: tuple[ArtifactIdentity, ...]
    diagnostics: tuple[EfficientStatusDiagnostic, ...]


def inspect_efficient_proposal_status(source: bytes | bytearray, max_message_bytes: int) -> EfficientProposalStatus:
    """Inspect a wire status without changing the caller's retained view."""
    original = ByteSequence.capture(source, max_message_bytes)
    payload, message_id, in_reply_to = _envelope(parse_json(original.copy_bytes()), "proposalStatus")
    body = _object(payload, "/payload", ("transactionId", "proposalSha256", "sequence", "state", "missingBlobs", "diagnostics"))
    transaction_id = _id(body.get("transactionId"), "/payload/transactionId")
    proposal_sha256 = _digest(body.get("proposalSha256"), "/payload/proposalSha256")
    sequence = _byte_length(body.get("sequence"), "/payload/sequence")
    state = body.get("state")
    if state not in ("waiting-resources", "ready", "rejected", "discarded", "expired", "applied"):
        _invalid("/payload/state")
    missing = tuple(_blob_identity(item, "/payload/missingBlobs")
                    for item in _array(body.get("missingBlobs"), "/payload/missingBlobs"))
    if (state == "waiting-resources") != bool(missing):
        _invalid("/payload/missingBlobs")
    diagnostics = _inspect_wire_diagnostics(body.get("diagnostics"))
    if state == "rejected" and not diagnostics:
        _invalid("/payload/diagnostics")
    return EfficientProposalStatus(original, message_id, in_reply_to, transaction_id, proposal_sha256,
                                   sequence, state, missing, tuple(diagnostics))


def advance_efficient_proposal_status(
    previous: EfficientProposalStatus, incoming: EfficientProposalStatus,
) -> EfficientProposalStatus:
    """Retain the latest consistent status for the same transaction and proposal."""
    if (previous.transaction_id, previous.proposal_sha256) != (incoming.transaction_id, incoming.proposal_sha256):
        raise SdkError("SDK.STALE_ARTIFACT", "Status belongs to a different transaction or proposal.")
    if incoming.sequence < previous.sequence:
        return previous
    if incoming.sequence == previous.sequence:
        if (incoming.state, incoming.missing_blobs, incoming.diagnostics) != (
                previous.state, previous.missing_blobs, previous.diagnostics):
            _invalid("/payload/sequence")
        return previous
    if previous.state in ("rejected", "discarded", "expired", "applied") or (
            previous.state == "ready" and incoming.state == "waiting-resources"):
        _invalid("/payload/state")
    return incoming


def _inspect_wire_diagnostics(value: object) -> tuple[EfficientStatusDiagnostic, ...]:
    diagnostics = []
    for item in _array(value, "/payload/diagnostics"):
        row = _object(item, "/payload/diagnostics", ("code", "message", "path", "pointer"))
        code, message, path, pointer = (row.get(key) for key in ("code", "message", "path", "pointer"))
        if not isinstance(code, str) or code not in _DIAGNOSTIC_CODES or not isinstance(message, str) or not message:
            _invalid("/payload/diagnostics")
        if "path" in row:
            if not isinstance(path, str) or path.endswith("/"):
                _invalid("/payload/diagnostics/path")
            try:
                path_bytes = path.encode("utf-8")
            except UnicodeEncodeError:
                _invalid("/payload/diagnostics/path")
            decode_zip_path(path_bytes, 0x800)
        if "pointer" in row and (not isinstance(pointer, str) or (pointer and not pointer.startswith("/"))
                                 or re.search(r"~(?![01])", pointer)):
            _invalid("/payload/diagnostics/pointer")
        diagnostics.append(EfficientStatusDiagnostic(code, message, path, pointer))
    return tuple(diagnostics)


@dataclass(frozen=True, slots=True)
class EfficientCommitRequest:
    original: ByteSequence
    message_id: str
    in_reply_to: str | None
    transaction_id: str
    proposal_sha256: str
    idempotency_key: str


@dataclass(frozen=True, slots=True)
class EfficientCommitResult(EfficientCommitRequest):
    outcome: Literal["applied", "not-applied", "unknown"]
    result_inventory_sha256: str | None
    diagnostics: tuple[EfficientStatusDiagnostic, ...]


def _commit_fields(body: dict) -> tuple[str, str, str]:
    key = body.get("idempotencyKey")
    if not isinstance(key, str) or not 1 <= len(key) <= 200:
        _invalid("/payload/idempotencyKey")
    return (_id(body.get("transactionId"), "/payload/transactionId"),
            _digest(body.get("proposalSha256"), "/payload/proposalSha256"), key)


def inspect_efficient_commit_request(source: bytes | bytearray, max_message_bytes: int) -> EfficientCommitRequest:
    """Inspect a commit request without applying it."""
    original = ByteSequence.capture(source, max_message_bytes)
    payload, message_id, in_reply_to = _envelope(parse_json(original.copy_bytes()), "commit")
    body = _object(payload, "/payload", ("transactionId", "proposalSha256", "idempotencyKey"))
    return EfficientCommitRequest(original, message_id, in_reply_to, *_commit_fields(body))


def inspect_efficient_commit_result(
    source: bytes | bytearray, max_message_bytes: int, request: EfficientCommitRequest, expected_result_sha256: str,
) -> EfficientCommitResult:
    """Correlate a receipt with the requested transaction, proposal and exact proposed result."""
    original = ByteSequence.capture(source, max_message_bytes)
    payload, message_id, in_reply_to = _envelope(parse_json(original.copy_bytes()), "commitResult")
    body = _object(payload, "/payload", ("transactionId", "proposalSha256", "idempotencyKey", "outcome",
                                        "resultInventorySha256", "diagnostics"))
    fields = _commit_fields(body)
    if ((in_reply_to is not None and in_reply_to != request.message_id)
            or fields != (request.transaction_id, request.proposal_sha256, request.idempotency_key)):
        _invalid("/payload")
    expected = _digest(expected_result_sha256, "/expectedResultSha256")
    diagnostics = _inspect_wire_diagnostics(body.get("diagnostics"))
    outcome = body.get("outcome")
    if outcome not in ("applied", "not-applied", "unknown"):
        _invalid("/payload/outcome")
    if outcome == "applied":
        if _digest(body.get("resultInventorySha256"), "/payload/resultInventorySha256") != expected:
            _invalid("/payload/resultInventorySha256")
    elif ("resultInventorySha256" in body or not diagnostics or
          (outcome == "unknown" and not any(item.code == "outcome-unknown" for item in diagnostics))):
        _invalid("/payload")
    return EfficientCommitResult(original, message_id, in_reply_to, *fields, outcome,
                                 expected if outcome == "applied" else None, diagnostics)


def make_efficient_commit_result(
    request: EfficientCommitRequest, message_id: str, max_message_bytes: int, expected_result_sha256: str,
    outcome: Literal["applied", "not-applied", "unknown"], diagnostics: tuple[EfficientStatusDiagnostic, ...] = (),
    result_inventory_sha256: str | None = None,
) -> ByteSequence:
    """Serialize and validate an explicitly supplied outcome without applying the request."""
    payload = {
        "transactionId": request.transaction_id, "proposalSha256": request.proposal_sha256,
        "idempotencyKey": request.idempotency_key, "outcome": outcome,
        "diagnostics": [
            {key: value for key, value in (("code", item.code), ("message", item.message),
                                           ("path", item.path), ("pointer", item.pointer)) if value is not None}
            for item in diagnostics
        ],
    }
    if result_inventory_sha256 is not None:
        payload["resultInventorySha256"] = result_inventory_sha256
    message = {"protocol": "OSTF-Efficient-Exchange", "protocolVersion": "1.0.0", "operation": "commitResult",
               "messageId": message_id, "inReplyTo": request.message_id, "payload": payload}
    return inspect_efficient_commit_result(json.dumps(message, separators=(",", ":")).encode("utf-8"),
                                           max_message_bytes, request, expected_result_sha256).original
