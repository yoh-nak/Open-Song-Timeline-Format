"""Application-side lifecycle for authorized AI provider adapters."""

import time
from collections.abc import Awaitable, Callable
from dataclasses import dataclass
from typing import Literal, NotRequired, TypedDict
from uuid import uuid4

from . import MAX_SAFE_INTEGER, ByteSequence, SdkError


class _Grant(TypedDict):
    client_id: str
    provider_id: str
    endpoint_id: str
    principal_id: str
    scope_id: str
    operations: tuple[str, ...] | list[str]
    max_bytes: int
    expires_at_ms: int


class _Request(TypedDict):
    request_id: str
    scope_id: str
    operation: str
    payload: ByteSequence


class _Job(TypedDict):
    request_id: str
    job_id: str
    sequence: int
    state: str
    cancellation_requested: NotRequired[bool]


class _Attempt(TypedDict):
    version: Literal[1]
    client_id: str
    provider_id: str
    endpoint_id: str
    principal_id: str
    scope_id: str
    request_id: str
    operation: str
    payload_identity: dict[str, str | int]


_Lookup = Callable[[str, str | None], Awaitable[_Job]]


class _Transport(TypedDict):
    submit: Callable[[_Request], Awaitable[_Job]]
    status: NotRequired[_Lookup]
    cancel: NotRequired[_Lookup]
    recover: NotRequired[Callable[[_Request], Awaitable[_Job]]]


@dataclass
class _TrackedJob:
    owner: _Grant
    operation: str
    latest: _Job | None = None


_IDENTITY = ("client_id", "provider_id", "endpoint_id", "principal_id", "scope_id")
_TERMINAL = {"succeeded", "failed", "cancelled"}
_STATES = {"queued", "running"} | _TERMINAL


def _now_ms() -> int:
    return time.time_ns() // 1_000_000


def _text(value: object) -> bool:
    return isinstance(value, str) and bool(value)


class AiConnectionManager:
    """Manage authorized AI connections in one application event loop."""

    def __init__(self) -> None:
        self._instance_id = uuid4().hex
        self._generation = 0
        self._connections: dict[str, tuple[_Grant, _Transport]] = {}
        self._jobs: dict[tuple[str, str], _TrackedJob] = {}

    def connect(self, grant: _Grant, transport: _Transport) -> str:
        """Register an authorized grant and an adapter bound to its provider."""
        operations = grant.get("operations")
        max_bytes = grant.get("max_bytes")
        expires = grant.get("expires_at_ms")
        if (not all(_text(grant.get(field)) for field in _IDENTITY)
                or not isinstance(operations, (list, tuple)) or not operations or not all(map(_text, operations))
                or type(max_bytes) is not int or not 1 <= max_bytes <= MAX_SAFE_INTEGER
                or type(expires) is not int or not _now_ms() < expires <= MAX_SAFE_INTEGER
                or not callable(transport.get("submit"))):
            raise SdkError("SDK.INVALID_ARGUMENT", "Expected an active negotiated grant and provider adapter.")
        if self._generation == MAX_SAFE_INTEGER:
            raise SdkError("SDK.RESOURCE_LIMIT", "Connection generations exhausted.")
        self._generation += 1
        key = f"ai:{self._instance_id}:{self._generation}"
        snapshot = _Grant(client_id=grant["client_id"], provider_id=grant["provider_id"],
                          endpoint_id=grant["endpoint_id"], principal_id=grant["principal_id"],
                          scope_id=grant["scope_id"], operations=tuple(operations),
                          max_bytes=max_bytes, expires_at_ms=expires)
        adapter = _Transport(submit=transport["submit"])
        if callable(transport.get("status")):
            adapter["status"] = transport["status"]
        if callable(transport.get("cancel")):
            adapter["cancel"] = transport["cancel"]
        if callable(transport.get("recover")):
            adapter["recover"] = transport["recover"]
        self._connections[key] = snapshot, adapter
        return key

    def disconnect(self, client_id: str, connection_id: str) -> None:
        """Revoke the connection immediately. Provider jobs may continue."""
        self._require(client_id, connection_id)
        del self._connections[connection_id]

    async def submit(
        self, client_id: str, connection_id: str, request: _Request,
        record_attempt: Callable[[_Attempt], Awaitable[bool]] | None = None,
    ) -> _Job:
        """Send immutable bytes whose disclosure the application has approved."""
        grant, transport = self._active(client_id, connection_id)
        approved = self._approved(grant, request)
        tracked = self._track(grant, approved)
        if record_attempt is not None:
            if await record_attempt(self._attempt(grant, approved)) is not True:
                raise SdkError("SDK.IDEMPOTENCY_CONFLICT", "Could not reserve a new durable attempt. Nothing was sent.")
            self._active(client_id, connection_id)
        try:
            reply = await transport["submit"](approved)
        except Exception:
            self._active(client_id, connection_id)
            raise
        return self._accept(client_id, connection_id, approved["request_id"], tracked, reply)

    async def resume(self, client_id: str, connection_id: str, request: _Request, retained: _Attempt) -> _Job:
        """Recover a journaled request on a newly authorized connection without sending a Submit."""
        grant, transport = self._active(client_id, connection_id)
        approved = self._approved(grant, request)
        expected = self._attempt(grant, approved)
        if not isinstance(retained, dict) or type(retained.get("version")) is not int or retained != expected:
            raise SdkError("SDK.STALE_ARTIFACT", "Saved attempt does not match this route and approved request.")
        recover = transport.get("recover")
        if recover is None:
            raise SdkError("SDK.UNSUPPORTED_FORMAT", "Adapter does not support read-only restart recovery.")
        tracked = self._track(grant, approved)
        try:
            reply = await recover(approved)
        except Exception:
            self._active(client_id, connection_id)
            raise
        return self._accept(client_id, connection_id, approved["request_id"], tracked, reply)

    @staticmethod
    def _approved(grant: _Grant, request: _Request) -> _Request:
        if (not _text(request.get("request_id")) or request.get("scope_id") != grant["scope_id"]
                or request.get("operation") not in grant["operations"]
                or not isinstance(request.get("payload"), ByteSequence)):
            raise SdkError("SDK.INVALID_ARGUMENT", "Request is outside the approved connection scope.")
        if request["payload"].byte_length > grant["max_bytes"]:
            raise SdkError("SDK.RESOURCE_LIMIT", "Request exceeds the negotiated byte limit.")
        return _Request(request_id=request["request_id"], scope_id=request["scope_id"],
                        operation=request["operation"], payload=request["payload"])

    def _track(self, grant: _Grant, request: _Request) -> _TrackedJob:
        key = grant["client_id"], request["request_id"]
        if key in self._jobs:
            raise SdkError("SDK.IDEMPOTENCY_CONFLICT", "Request already recorded. Check the existing job.")
        tracked = _TrackedJob(grant, request["operation"])
        self._jobs[key] = tracked
        return tracked

    @staticmethod
    def _attempt(grant: _Grant, request: _Request) -> _Attempt:
        identity = request["payload"].identify()
        return _Attempt(version=1, client_id=grant["client_id"], provider_id=grant["provider_id"],
                        endpoint_id=grant["endpoint_id"], principal_id=grant["principal_id"], scope_id=grant["scope_id"],
                        request_id=request["request_id"], operation=request["operation"],
                        payload_identity={"sha256": identity.sha256, "byte_length": identity.byte_length})

    async def status(self, client_id: str, connection_id: str, request_id: str) -> _Job:
        """Check the recorded request through the same authorized provider route."""
        return await self._follow(client_id, connection_id, request_id, "status")

    async def cancel(self, client_id: str, connection_id: str, request_id: str) -> _Job:
        """Request cancellation. Only provider state 'cancelled' confirms it."""
        return await self._follow(client_id, connection_id, request_id, "cancel")

    async def _follow(self, client_id: str, connection_id: str, request_id: str, action: str) -> _Job:
        grant, transport = self._active(client_id, connection_id)
        tracked = self._jobs.get((client_id, request_id))
        if (tracked is None or any(tracked.owner[key] != grant[key] for key in _IDENTITY)
                or tracked.operation not in grant["operations"]):
            raise SdkError("SDK.STALE_ARTIFACT", "Job is unavailable on this connection.")
        lookup = transport.get(action)
        if not callable(lookup):
            raise SdkError("SDK.UNSUPPORTED_FORMAT", "Provider does not support this job operation.")
        try:
            reply = await lookup(request_id, tracked.latest["job_id"] if tracked.latest else None)
        except Exception:
            self._active(client_id, connection_id)
            raise
        return self._accept(client_id, connection_id, request_id, tracked, reply)

    def _accept(self, client_id: str, connection_id: str, request_id: str, job: _TrackedJob, reply: _Job) -> _Job:
        self._active(client_id, connection_id)
        if (not isinstance(reply, dict) or reply.get("request_id") != request_id or not _text(reply.get("job_id"))
                or type(reply.get("sequence")) is not int or not 0 <= reply["sequence"] <= MAX_SAFE_INTEGER
                or not _text(reply.get("state")) or reply["state"] not in _STATES
                or ("cancellation_requested" in reply and type(reply["cancellation_requested"]) is not bool)):
            raise SdkError("SDK.INVALID_STRUCTURE", "Provider reply does not match the recorded request.")
        prior = job.latest
        cancellation_requested = reply.get("cancellation_requested")
        previous_cancellation = prior.get("cancellation_requested") if prior else None
        same_sequence = prior is not None and prior["sequence"] == reply["sequence"]
        if prior and (prior["job_id"] != reply["job_id"] or prior["sequence"] > reply["sequence"]
                      or (same_sequence or prior["state"] in _TERMINAL) and prior["state"] != reply["state"]
                      or (cancellation_requested is not None and previous_cancellation is not None
                          and (same_sequence or previous_cancellation) and previous_cancellation != cancellation_requested)):
            raise SdkError("SDK.STALE_ARTIFACT", "Provider reply conflicts with the accepted job state.")
        snapshot = _Job(request_id=request_id, job_id=reply["job_id"], sequence=reply["sequence"], state=reply["state"])
        if cancellation_requested is None and (same_sequence or previous_cancellation is True):
            cancellation_requested = previous_cancellation
        if cancellation_requested is not None:
            snapshot["cancellation_requested"] = cancellation_requested
        job.latest = snapshot
        return job.latest.copy()

    def _require(self, client_id: str, connection_id: str) -> tuple[_Grant, _Transport]:
        connection = self._connections.get(connection_id)
        if connection is None or connection[0]["client_id"] != client_id:
            raise SdkError("SDK.STALE_ARTIFACT", "Connection is unavailable for this caller.")
        return connection

    def _active(self, client_id: str, connection_id: str) -> tuple[_Grant, _Transport]:
        connection = self._require(client_id, connection_id)
        if connection[0]["expires_at_ms"] <= _now_ms():
            del self._connections[connection_id]
            raise SdkError("SDK.STALE_ARTIFACT", "Connection authorization has expired.")
        return connection
