"""Local compare-and-swap storage for verified Distributed Session 0.7 history."""

from struct import pack, unpack_from

from . import ByteSequence, SdkError, _require_count
from ._efficient_checkpoint_storage import save_efficient_checkpoint
from ._native_session import verify_baseline_session_state_history


_MAGIC = b"OSTFS07\x01"


def _check_storage_arguments(namespace, max_bytes):
    _require_count(max_bytes, "max_bytes")
    if not isinstance(namespace, str) or not namespace:
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected a session storage namespace.")


def _encode(records, max_bytes):
    size = len(_MAGIC)
    for record in records:
        size += 4 + record.byte_length
        if size > max_bytes or record.byte_length > 0xffffffff:
            raise SdkError("SDK.RESOURCE_LIMIT", "Session checkpoint exceeds its byte limit.")
    output = bytearray(_MAGIC)
    for record in records:
        output.extend(pack(">I", record.byte_length))
        output.extend(record.copy_bytes())
    return ByteSequence.capture(output, max_bytes)


def _decode(data, max_bytes):
    if data.byte_length > max_bytes:
        raise SdkError("SDK.RESOURCE_LIMIT", "Session checkpoint exceeds its byte limit.")
    raw = data.copy_bytes()
    if not raw.startswith(_MAGIC):
        raise SdkError("SDK.INVALID_STRUCTURE", "Invalid baseline session checkpoint.")
    offset = len(_MAGIC)
    records = []
    while offset < len(raw):
        if len(records) >= 100003 or len(raw) - offset < 4:
            raise SdkError("SDK.INVALID_STRUCTURE", "Invalid baseline session checkpoint.")
        size = unpack_from(">I", raw, offset)[0]
        offset += 4
        if size == 0 or size > len(raw) - offset:
            raise SdkError("SDK.INVALID_STRUCTURE", "Invalid baseline session checkpoint.")
        records.append(raw[offset:offset + size])
        offset += size
    if len(records) < 2:
        raise SdkError("SDK.INVALID_STRUCTURE", "Invalid baseline session checkpoint.")
    return records


def initialize_baseline_session_history(storage, namespace, max_bytes, score, snapshot, limits, max_document_bytes,
                                        authenticated_participant_id):
    _check_storage_arguments(namespace, max_bytes)
    history = verify_baseline_session_state_history(score, snapshot, (), limits, max_document_bytes, authenticated_participant_id)
    records = (history["score"], history["originalSnapshot"])
    return save_efficient_checkpoint(storage, namespace, None, _encode(records, max_bytes), max_bytes)


def read_baseline_session_history(storage, namespace, max_bytes, limits, max_document_bytes, authenticated_participant_id):
    _check_storage_arguments(namespace, max_bytes)
    checkpoint = storage.read(namespace)
    if checkpoint is None:
        return None
    score, snapshot, *events = _decode(checkpoint.bytes, max_bytes)
    history = verify_baseline_session_state_history(score, snapshot, events, limits, max_document_bytes,
                                                    authenticated_participant_id)
    if len(history["events"]) != len(events):
        raise SdkError("SDK.INVALID_STRUCTURE", "Checkpoint contains redundant events.")
    return {"revision": checkpoint.revision, "history": history}


def commit_baseline_session_state_event(storage, namespace, max_bytes, event, limits, max_document_bytes,
                                        authenticated_participant_id):
    _check_storage_arguments(namespace, max_bytes)
    incoming = ByteSequence.capture(event, max_document_bytes)
    checkpoint = storage.read(namespace)
    if checkpoint is None:
        return {"state": "conflict"}
    score, snapshot, *events = _decode(checkpoint.bytes, max_bytes)
    history = verify_baseline_session_state_history(score, snapshot, [*events, incoming.copy_bytes()], limits,
                                                    max_document_bytes, authenticated_participant_id)
    retained = history["events"]
    if tuple(row.copy_bytes() for row in retained[:len(events)]) != tuple(events):
        raise SdkError("SDK.INVALID_STRUCTURE", "Checkpoint contains redundant events.")
    if len(retained) == len(events):
        return {"state": "replayed", "revision": checkpoint.revision, "stateRevision": history["stateRevision"]}
    records = (history["score"], history["originalSnapshot"], *retained)
    written = save_efficient_checkpoint(storage, namespace, checkpoint.revision, _encode(records, max_bytes), max_bytes)
    if written.state == "saved":
        return {"state": "saved", "revision": written.revision, "reconciled": written.reconciled,
                "stateRevision": history["stateRevision"]}
    return {"state": written.state}
