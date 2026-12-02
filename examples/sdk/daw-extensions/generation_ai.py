"""Connect the AI lifecycle to a local Generation Exchange 1.1 provider."""

import asyncio
from contextlib import closing
from itertools import count
import json
from pathlib import Path
import time

import ostf_sdk as sdk

BASELINE = Path(__file__).resolve().parents[3] / "reference" / "ostf-5.4.0" / "examples"
MAX_MSG = 100_000
MAX_STORE = 1_000_000
LIMITS = sdk.OstfpLimits(max_archive_bytes=MAX_STORE, max_expanded_bytes=MAX_STORE, max_members=100)


def encode(value):
    return json.dumps(value, separators=(",", ":")).encode()


def decode(artifact):
    return json.loads(artifact.copy_bytes())


async def rejects(code, pending):
    try:
        await pending
    except sdk.SdkError as error:
        assert error.diagnostic.code == code, error
    else:
        raise AssertionError(f"Expected {code}")


async def exercise(store):
    request_path = "resources/request.json"
    binding = sdk.inspect_generation_submit_binding(
        (BASELINE / "11-generation-submit.json").read_bytes(), MAX_MSG, MAX_MSG,
        (BASELINE / "10-generative-portable-project.ostfp").read_bytes(), LIMITS, request_path,
    )
    request = {"request_id": decode(binding.request_bytes)["id"], "scope_id": "approved-score",
               "operation": "generate", "payload": binding.original}
    sequence = count(1)
    requester = "alice"
    allow_cancel = forged_reply = False
    steps = []
    cancellation = None

    def next_id():
        return f"wire-{next(sequence)}"

    async def exchange(message):
        nonlocal cancellation
        operation = decode(message)["operation"]
        steps.append(operation)
        snapshot = store.read("provider")
        if operation == "submit":
            result = sdk.commit_generation_provider_submit(
                store, "provider", snapshot.revision if snapshot else None, "service", requester,
                binding, request_path, "job-1", next_id(), MAX_STORE, MAX_MSG, LIMITS,
            )
        else:
            result = sdk.respond_generation_provider_job(
                store, "provider", snapshot.revision, "service", requester, message.copy_bytes(),
                next_id(), allow_cancel, MAX_STORE, MAX_MSG, LIMITS,
            )
        assert result.response is not None
        if operation == "submit":
            raise ConnectionError("simulated loss after provider commit")
        reply = decode(result.response)
        if operation == "cancel" and reply["payload"].get("disposition") == "requested":
            cancellation = reply["payload"]["job"]
        if forged_reply:
            reply["inReplyTo"] = "unrelated-message"
            return sdk.ByteSequence.capture(encode(reply), MAX_MSG)
        return result.response

    def recover(who, original):
        return sdk.read_generation_provider_submission(
            store, "provider", "service", who, original, next_id(), MAX_STORE, MAX_MSG, LIMITS,
        )

    async def recover_submission(original):
        receipt = recover(requester, original.copy_bytes())
        if receipt is not None and forged_reply:
            forged = {**decode(receipt), "inReplyTo": "unrelated-submit"}
            return sdk.ByteSequence.capture(encode(forged), MAX_MSG)
        return receipt

    adapter = sdk.create_generation_exchange_ai_adapter(
        binding, request["scope_id"], MAX_MSG, exchange, next_id, recover_submission,
    )
    altered = bytearray(binding.original.copy_bytes())
    altered[0] ^= 1
    await rejects("SDK.STALE_ARTIFACT", adapter["submit"]({
        **request, "payload": sdk.ByteSequence.capture(altered, MAX_MSG),
    }))
    assert not steps

    manager = sdk.AiConnectionManager()
    grant = {"client_id": "daw", "provider_id": "mock", "endpoint_id": "local", "principal_id": "alice",
             "scope_id": request["scope_id"], "operations": ["generate"], "max_bytes": MAX_MSG,
             "expires_at_ms": time.time_ns() // 1_000_000 + 60_000}
    first = manager.connect(grant, adapter)
    assert recover("alice", binding.original.copy_bytes()) is None
    try:
        await manager.submit("daw", first, request)
    except ConnectionError:
        pass
    else:
        raise AssertionError("Expected a lost acknowledgement")
    retained_revision = store.read("provider").revision
    manager.disconnect("daw", first)
    reopened = manager.connect(grant, adapter)
    await rejects("SDK.IDEMPOTENCY_CONFLICT", manager.submit("daw", reopened, request))
    await rejects("SDK.STALE_ARTIFACT", manager.cancel("daw", reopened, request["request_id"]))
    assert recover("alice", encode({**decode(binding.original), "messageId": "different-submit"})) is None
    requester = "bob"
    await rejects("SDK.UNRESOLVED_RESOURCE", manager.status("daw", reopened, request["request_id"]))
    requester = "alice"
    forged_reply = True
    await rejects("SDK.STALE_ARTIFACT", manager.status("daw", reopened, request["request_id"]))
    forged_reply = False
    queued = await manager.status("daw", reopened, request["request_id"])
    assert queued["job_id"] == "job-1"
    assert store.read("provider").revision == retained_revision
    forged_reply = True
    await rejects("SDK.STALE_ARTIFACT", manager.status("daw", reopened, request["request_id"]))
    forged_reply = False
    requester = "bob"
    await rejects("SDK.UNRESOLVED_RESOURCE", manager.status("daw", reopened, request["request_id"]))
    requester = "alice"
    assert await manager.status("daw", reopened, request["request_id"]) == queued
    await rejects("SDK.INVALID_ARGUMENT", manager.cancel("daw", reopened, request["request_id"]))
    allow_cancel = True
    pending = await manager.cancel("daw", reopened, request["request_id"])
    assert pending["state"] == "queued"
    assert cancellation is not None and cancellation["cancellationRequested"] is True
    worker = {"protocol": "OSTF-Generation-Exchange", "protocolVersion": "1.1.0",
              "messageId": next_id(), "operation": "jobState",
              "payload": {**cancellation, "sequence": pending["sequence"] + 1, "state": "cancelled"}}
    final = sdk.commit_generation_provider_job_state(
        store, "provider", store.read("provider").revision, "service", "alice", queued["job_id"],
        encode(worker), MAX_STORE, MAX_MSG, LIMITS,
    )
    assert final.state == "saved"
    assert (await manager.status("daw", reopened, request["request_id"]))["state"] == "cancelled"
    assert steps.count("submit") == 1
    stored = store.read("provider")
    restored = sdk.restore_generation_provider_checkpoint(
        "service", stored.bytes.copy_bytes(), MAX_STORE, MAX_MSG, LIMITS,
    )
    restored.ledger.expire(queued["job_id"])
    expired = sdk.save_generation_provider_checkpoint(
        store, "provider", stored.revision, restored.ledger, (), MAX_STORE, MAX_MSG, LIMITS,
    )
    assert expired.state == "saved"
    assert recover("alice", binding.original.copy_bytes()) is None
    assert store.read("provider").revision == expired.revision


if __name__ == "__main__":
    with closing(sdk.SqliteEfficientCheckpointStorage(":memory:", MAX_STORE)) as storage:
        asyncio.run(exercise(storage))
    print("PASS: lost Submit acknowledgement, read-only recovery, requester isolation and cancellation")
