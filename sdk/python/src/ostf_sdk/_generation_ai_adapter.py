"""Use Generation Exchange 1.1 messages from an AI connection manager."""

import json
from collections.abc import Awaitable, Callable
from contextlib import contextmanager

from . import MAX_SAFE_INTEGER, ByteSequence, SdkError
from ._ai_connection import _Job, _Request, _Transport
from ._generation_exchange import (
    GenerationJobSnapshot,
    GenerationSubmitBinding,
    inspect_generation_cancellation_reply,
    inspect_generation_diagnostic,
    inspect_generation_status_reply,
    inspect_generation_submission,
)
from ._json import parse_json


def create_generation_exchange_ai_adapter(
    binding: GenerationSubmitBinding, scope_id: str, max_message_bytes: int,
    exchange: Callable[[ByteSequence], Awaitable[ByteSequence]], next_message_id: Callable[[], str],
    recover_submission: Callable[[ByteSequence], Awaitable[ByteSequence | None]] | None = None,
) -> _Transport:
    """Bind one authorized frozen Generation Exchange 1.1 Submit to an adapter."""
    request = parse_json(binding.request_bytes.copy_bytes(), require_number_round_trip=True)
    envelope = parse_json(binding.original.copy_bytes(), require_number_round_trip=True)
    request_id = request.get("id")
    submit_message_id = envelope.get("messageId")
    if (not isinstance(request_id, str) or not request_id or not isinstance(submit_message_id, str)
            or not submit_message_id or not isinstance(scope_id, str) or not scope_id
            or type(max_message_bytes) is not int
            or not binding.original.byte_length <= max_message_bytes <= MAX_SAFE_INTEGER):
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected an identified Submit, scope and sufficient message bound.")
    message_ids = {submit_message_id}
    current: GenerationJobSnapshot | None = None
    emitted = False
    busy = False

    @contextmanager
    def serialized():
        nonlocal busy
        if busy:
            raise SdkError("SDK.STALE_ARTIFACT", "Adapter is processing another job operation.")
        busy = True
        try:
            yield
        finally:
            busy = False

    def project(job: GenerationJobSnapshot) -> _Job:
        return _Job(request_id=job.request_id, job_id=job.job_id, sequence=job.sequence, state=job.state,
                    cancellation_requested=job.cancellation_requested)

    async def receive(message: ByteSequence, message_id: str, job_id: str | None = None) -> bytes:
        return read_reply(await exchange(message), message_id, job_id)

    def read_reply(reply: ByteSequence, message_id: str, job_id: str | None = None) -> bytes:
        if not isinstance(reply, ByteSequence):
            raise SdkError("SDK.INVALID_ARGUMENT", "Expected an immutable provider reply.")
        if reply.byte_length > max_message_bytes:
            raise SdkError("SDK.RESOURCE_LIMIT", "Provider reply exceeds max_message_bytes.")
        data = reply.copy_bytes()
        root = parse_json(data, require_number_round_trip=True)
        if isinstance(root, dict) and root.get("operation") == "diagnostic":
            notice = inspect_generation_diagnostic(data, max_message_bytes, binding, job_id, message_id)
            raise SdkError("SDK.UNRESOLVED_RESOURCE", ", ".join(item.code for item in notice.diagnostics))
        return data

    def require_original(approved: _Request) -> None:
        if (approved["scope_id"] != scope_id or approved["request_id"] != request_id
                or approved["payload"].copy_bytes() != binding.original.copy_bytes()):
            raise SdkError("SDK.STALE_ARTIFACT", "Approved bytes do not match this frozen Submit.")

    async def read_acceptance() -> _Job:
        nonlocal current
        if recover_submission is None:
            raise SdkError("SDK.UNSUPPORTED_FORMAT", "Provider does not offer read-only recovery.")
        receipt = await recover_submission(binding.original)
        if receipt is None:
            raise SdkError("SDK.UNRESOLVED_RESOURCE", "Provider has no matching retained acceptance.")
        recovered = inspect_generation_submission(read_reply(receipt, submit_message_id), max_message_bytes, binding)
        if recovered.job is None:
            raise SdkError("SDK.UNRESOLVED_RESOURCE", "Provider has no matching accepted job.")
        current = recovered.job
        return project(current)

    async def submit(approved: _Request) -> _Job:
        nonlocal current, emitted
        with serialized():
            require_original(approved)
            if emitted:
                raise SdkError("SDK.IDEMPOTENCY_CONFLICT", "Submit was already attempted.")
            emitted = True
            reply = await receive(binding.original, submit_message_id)
            response = inspect_generation_submission(reply, max_message_bytes, binding)
            if response.job is None:
                raise SdkError("SDK.INVALID_STRUCTURE", "Provider rejected the Generation Exchange Submit.")
            current = response.job
            return project(current)

    async def control(identifier: str, known: str | None, operation: str) -> _Job:
        nonlocal current
        with serialized():
            if (identifier == request_id and known is None and operation == "statusRequest"
                    and current is None and emitted and recover_submission is not None):
                return await read_acceptance()
            previous = current
            if identifier != request_id or previous is None or (known is not None and known != previous.job_id):
                raise SdkError("SDK.STALE_ARTIFACT", "No matching accepted job is available. No Submit was sent.")
            message_id = next_message_id()
            if not isinstance(message_id, str) or not message_id or message_id in message_ids:
                raise SdkError("SDK.INVALID_ARGUMENT", "Expected a new job control message ID.")
            payload: dict[str, str | int] = {"jobId": previous.job_id, "requestSha256": previous.request_sha256}
            if operation == "statusRequest":
                payload["afterSequence"] = previous.sequence
            message = ByteSequence.capture(json.dumps({
                "protocol": "OSTF-Generation-Exchange", "protocolVersion": "1.1.0",
                "messageId": message_id, "operation": operation, "payload": payload,
            }, ensure_ascii=False, separators=(",", ":")).encode(), max_message_bytes)
            message_ids.add(message_id)
            reply = await receive(message, message_id, previous.job_id)
            request_bytes = message.copy_bytes()
            if operation == "statusRequest":
                current = inspect_generation_status_reply(request_bytes, reply, max_message_bytes, binding, previous).current
            else:
                update = inspect_generation_cancellation_reply(request_bytes, reply, max_message_bytes, binding, previous)
                current = update.current
                if update.disposition == "denied":
                    raise SdkError("SDK.INVALID_ARGUMENT", "Provider denied cancellation.")
            return project(current)

    async def status(identifier: str, known: str | None) -> _Job:
        return await control(identifier, known, "statusRequest")

    async def cancel(identifier: str, known: str | None) -> _Job:
        return await control(identifier, known, "cancel")

    async def recover(approved: _Request) -> _Job:
        nonlocal emitted
        with serialized():
            require_original(approved)
            if current is not None:
                raise SdkError("SDK.IDEMPOTENCY_CONFLICT", "Use status for an accepted job.")
            emitted = True
            return await read_acceptance()

    result = _Transport(submit=submit, status=status, cancel=cancel)
    if recover_submission is not None:
        result["recover"] = recover
    return result
