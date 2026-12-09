"""Exercise effect-chain writes from a separate MCP client."""

import asyncio
from copy import deepcopy
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

from check_parameter_mcp_saved import connect
from parameter_mcp import serve_parameter_mcp
from test_global_mix_inventory import reference_session, reorder_client, reorder_fixture


async def serve():
    layout, _ = reorder_fixture()
    original = deepcopy(layout)
    commits = []
    approvals = []

    def replace(expected, candidate):
        assert expected == layout
        commits.append(candidate)
        layout.update(candidate)
        return True

    def confirm(action, track, _details):
        approvals.append((action, track))
        return len(approvals) > 1

    session = reference_session(layout=layout, replace_effect_layout=replace)
    client = reorder_client(session, confirm=confirm)
    await serve_parameter_mcp(client)
    assert approvals == [("reorder-effect-chain", "keys"), ("reorder-effect-chain", "keys"), ("undo-effect-chain", "keys")]
    assert len(commits) == 2 and layout == original
    assert client.read_effect_chain_receipt("undo") == {"status": "denied"}


async def check():
    process = await asyncio.create_subprocess_exec(
        sys.executable, str(Path(__file__).resolve()), "--serve",
        stdin=asyncio.subprocess.PIPE, stdout=asyncio.subprocess.PIPE,
    )
    try:
        with TemporaryDirectory() as directory:
            call, _ = await connect(process, Path(directory))
            chain = (await call("read_effect_chain", trackId="keys", projectRevision=1))["chain"]
            assert chain["supportedOperations"] == ["reorder"]
            _, request = reorder_fixture()
            args = {"proposal": request.decode(), "requestId": "apply"}
            assert await call("apply_effect_chain", **args) == {"status": "confirmation-declined"}
            assert await call("read_effect_chain_receipt", requestId="apply") == {"status": "not-found"}
            applied = {"status": "applied", "revision": 2}
            assert await call("apply_effect_chain", **args) == applied
            assert await call("apply_effect_chain", **args) == applied
            assert await call("read_effect_chain_receipt", requestId="apply") == applied
            changed = (await call("read_effect_chain", trackId="keys", projectRevision=2))["chain"]
            assert changed["effects"] == chain["effects"][::-1]
            undone = {"status": "applied", "revision": 3}
            assert await call("undo_effect_chain", projectRevision=2, requestId="undo") == undone
            assert await call("undo_effect_chain", projectRevision=2, requestId="undo") == undone
            assert await call("read_effect_chain_receipt", requestId="undo") == undone
            restored = (await call("read_effect_chain", trackId="keys", projectRevision=3))["chain"]
            assert restored["effects"] == chain["effects"]
        process.stdin.close()
        assert await asyncio.wait_for(process.wait(), timeout=10) == 0
    finally:
        if process.returncode is None:
            process.kill()
            await process.wait()
    print("Effect-chain MCP: confirmation, one reorder, one Undo and scoped retries verified")


if __name__ == "__main__":
    asyncio.run(serve() if sys.argv[1:] == ["--serve"] else check())
