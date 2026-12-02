"""Verify restart recovery using a client journal and local provider checkpoint."""

import asyncio
from contextlib import closing
from itertools import count
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import time

import ostf_sdk as sdk

BASELINE = Path(__file__).resolve().parents[3] / "reference" / "ostf-5.4.0" / "examples"
MAX_MSG = 100_000
MAX_STORE = 1_000_000
LIMITS = sdk.OstfpLimits(max_archive_bytes=MAX_STORE, max_expanded_bytes=MAX_STORE, max_members=100)


def encode(value):
    return sdk.ByteSequence.capture(json.dumps(value).encode(), MAX_MSG)


def decode(value):
    return json.loads(value.copy_bytes())


async def rejects(code, pending):
    try:
        await pending
    except sdk.SdkError as error:
        assert error.diagnostic.code == code, error
    else:
        raise AssertionError(f"Expected {code}")


async def run(phase, store):
    binding = sdk.inspect_generation_submit_binding(
        (BASELINE / "11-generation-submit.json").read_bytes(), MAX_MSG, MAX_MSG,
        (BASELINE / "10-generative-portable-project.ostfp").read_bytes(), LIMITS, "resources/request.json",
    )
    request = {"request_id": decode(binding.request_bytes)["id"], "scope_id": "approved-score",
               "operation": "generate", "payload": binding.original}
    grant = {"client_id": "daw", "provider_id": "mock", "endpoint_id": "local", "principal_id": "alice",
             "scope_id": request["scope_id"], "operations": ["generate"], "max_bytes": MAX_MSG,
             "expires_at_ms": time.time_ns() // 1_000_000 + 60_000}
    serial = count(1)
    submits = 0
    cancels = 0
    can_cancel = True

    def next_id():
        return f"{phase}-{next(serial)}"

    async def exchange(message):
        nonlocal submits, cancels
        operation = decode(message)["operation"]
        if operation == "submit":
            submits += 1
            assert phase == "send"
            assert store.read("attempt") is not None, "Journal must be written before provider submission"
            committed = sdk.commit_generation_provider_submit(
                store, "provider", None, "service", "alice", binding, "resources/request.json",
                "job-1", next_id(), MAX_STORE, MAX_MSG, LIMITS,
            )
            assert committed.response is not None
            raise ConnectionError("Lost acknowledgement")
        reply = sdk.respond_generation_provider_job(
            store, "provider", store.read("provider").revision, "service", "alice", message.copy_bytes(),
            next_id(), can_cancel, MAX_STORE, MAX_MSG, LIMITS,
        )
        if operation == "cancel":
            cancels += 1
            assert reply.state == "saved"
            raise ConnectionError("Lost cancellation acknowledgement")
        return reply.response

    async def recover(original, authorize=lambda: True):
        return sdk.read_generation_provider_submission(
            store, "provider", "service", "alice", original.copy_bytes(), next_id(), MAX_STORE, MAX_MSG, LIMITS,
            authorize=authorize,
        )

    async def reserve(attempt):
        return store.replace("attempt", None, encode(attempt)).state == "saved"

    transport = sdk.create_generation_exchange_ai_adapter(binding, request["scope_id"], MAX_MSG, exchange, next_id, recover)
    manager = sdk.AiConnectionManager()
    connection = manager.connect(grant, transport)
    if phase == "send":
        try:
            await manager.submit("daw", connection, request, reserve)
        except ConnectionError:
            pass
        else:
            raise AssertionError("Expected lost acknowledgement")
        assert submits == 1
    else:
        stored = store.read("attempt")
        attempt = decode(stored.bytes)
        assert set(attempt) == {
            "client_id", "endpoint_id", "operation", "payload_identity", "principal_id",
            "provider_id", "request_id", "scope_id", "version",
        }
        provider_before = store.read("provider").revision
        await rejects("SDK.STALE_ARTIFACT", recover(binding.original, lambda: False))
        checks = iter((True, False))
        await rejects("SDK.STALE_ARTIFACT", recover(binding.original, lambda: next(checks)))
        wrong = manager.connect({**grant, "principal_id": "bob"}, transport)
        await rejects("SDK.STALE_ARTIFACT", manager.resume("daw", wrong, request, attempt))
        await rejects("SDK.STALE_ARTIFACT", manager.resume("daw", connection, {**request, "payload": encode("changed")}, attempt))
        duplicate = sdk.AiConnectionManager()
        duplicate_connection = duplicate.connect(grant, transport)
        await rejects("SDK.IDEMPOTENCY_CONFLICT", duplicate.submit("daw", duplicate_connection, request, reserve))
        recovered = await manager.resume("daw", connection, request, attempt)
        assert recovered["job_id"] == "job-1"
        assert recovered["cancellation_requested"] is False
        assert await manager.status("daw", connection, request["request_id"]) == recovered
        assert store.read("provider").revision == provider_before
        try:
            await manager.cancel("daw", connection, request["request_id"])
        except ConnectionError as error:
            assert str(error) == "Lost cancellation acknowledgement"
        else:
            raise AssertionError("Expected lost cancellation acknowledgement")
        after_cancel = store.read("provider").revision
        assert after_cancel != provider_before
        manager.disconnect("daw", connection)
        can_cancel = False
        renewed = manager.connect(grant, transport)
        requested = await manager.status("daw", renewed, request["request_id"])
        assert requested["cancellation_requested"] is True
        assert requested["state"] == recovered["state"]
        assert requested["sequence"] == recovered["sequence"] + 1
        assert store.read("provider").revision == after_cancel
        assert cancels == 1
        assert store.read("attempt").revision == stored.revision
        assert submits == 0


if __name__ == "__main__":
    if len(sys.argv) == 3:
        with closing(sdk.SqliteEfficientCheckpointStorage(sys.argv[2], MAX_STORE)) as storage:
            asyncio.run(run(sys.argv[1], storage))
    else:
        with TemporaryDirectory(prefix="ostf-ai-restart-") as folder:
            database = Path(folder) / "state.sqlite"
            for step in ("send", "resume"):
                subprocess.run([sys.executable, __file__, step, str(database)], check=True)
        print("PASS: two client processes, revoked authorization and read-only recovery of lost cancellation acknowledgement")
