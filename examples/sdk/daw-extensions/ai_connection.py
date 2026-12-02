"""Exercise the shared AI connection lifecycle using a mock local provider."""

import asyncio
import time

from ostf_sdk import AiConnectionManager, ByteSequence, SdkError


async def rejects(expected, pending):
    try:
        await pending
    except SdkError as error:
        assert error.diagnostic.code == expected, error
    else:
        raise AssertionError(f"Expected {expected}")


async def check():
    manager = AiConnectionManager()
    client = "vocal-plugin"
    grant = {
        "client_id": client, "provider_id": "mock-provider", "endpoint_id": "local",
        "principal_id": "listener", "scope_id": "song/chorus/bass", "operations": ["arrange"],
        "max_bytes": 50, "expires_at_ms": time.time_ns() // 1_000_000 + 60_000,
    }
    request = {
        "request_id": "chorus-1", "scope_id": grant["scope_id"], "operation": "arrange",
        "payload": ByteSequence.capture(b"bass notes only", 200),
    }
    sequence = 1
    state = "running"
    job_id = "job-1"
    cancellation_requested = None
    sent = asyncio.Event()
    release = asyncio.Event()
    submitted = []

    def result(request_id):
        snapshot = {"request_id": request_id, "job_id": job_id, "sequence": sequence, "state": state}
        if cancellation_requested is not None:
            snapshot["cancellation_requested"] = cancellation_requested
        return snapshot

    async def submit(approved):
        submitted.append(approved)
        sent.set()
        await release.wait()
        return result(approved["request_id"])

    async def lookup(request_id, known_job_id):
        assert request_id == request["request_id"] and known_job_id in (None, "job-1")
        return result(request_id)

    adapter = {"submit": submit, "status": lookup, "cancel": lookup}
    first = manager.connect(grant, adapter)
    peer = manager.connect({**grant, "client_id": "effect-plugin"}, adapter)
    await rejects("SDK.INVALID_ARGUMENT", manager.submit(client, first, {**request, "scope_id": "entire-song"}))
    await rejects("SDK.RESOURCE_LIMIT", manager.submit(client, first, {
        **request, "payload": ByteSequence.capture(b"x" * 51, 200),
    }))
    assert not submitted
    pending = asyncio.create_task(manager.submit(client, first, {**request, "private_metadata": "discard"}))
    await sent.wait()
    assert set(submitted[0]) == set(request)
    await rejects("SDK.STALE_ARTIFACT", manager.status("effect-plugin", peer, request["request_id"]))
    manager.disconnect(client, first)
    release.set()
    await rejects("SDK.STALE_ARTIFACT", pending)

    second = manager.connect(grant, adapter)
    assert first != second
    await rejects("SDK.IDEMPOTENCY_CONFLICT", manager.submit(client, second, request))
    wrong_route = manager.connect({**grant, "provider_id": "other-provider"}, adapter)
    await rejects("SDK.STALE_ARTIFACT", manager.status(client, wrong_route, request["request_id"]))
    no_lookup = manager.connect(grant, {"submit": submit})
    await rejects("SDK.UNSUPPORTED_FORMAT", manager.status(client, no_lookup, request["request_id"]))
    async def status():
        return await manager.status(client, second, request["request_id"])

    legacy = await status()
    assert legacy["state"] == "running"
    assert "cancellation_requested" not in legacy
    job_id = "foreign-job"
    await rejects("SDK.STALE_ARTIFACT", manager.status(client, second, request["request_id"]))
    job_id = "job-1"
    assert (await manager.cancel(client, second, request["request_id"]))["state"] == "running"
    cancellation_requested = "true"
    await rejects("SDK.INVALID_STRUCTURE", status())
    cancellation_requested = False
    assert (await status())["cancellation_requested"] is False
    cancellation_requested = True
    await rejects("SDK.STALE_ARTIFACT", status())
    sequence += 1
    assert (await status())["cancellation_requested"] is True
    cancellation_requested = None
    assert (await status())["cancellation_requested"] is True
    sequence += 1
    cancellation_requested = False
    await rejects("SDK.STALE_ARTIFACT", status())
    cancellation_requested = True
    sequence, state = sequence + 1, "cancelled"
    assert (await manager.status(client, second, request["request_id"]))["state"] == "cancelled"
    sequence, state = sequence + 1, "running"
    await rejects("SDK.STALE_ARTIFACT", manager.status(client, second, request["request_id"]))
    assert len(submitted) == 1


if __name__ == "__main__":
    asyncio.run(check())
    print("PASS: AI scope, caller isolation, disconnect, reconnect and cancellation confirmation")
