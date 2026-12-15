"""Python reference command for the draft framed Editing Profile connection."""

from argparse import ArgumentParser
import asyncio
import json
from pathlib import Path
from shutil import copyfile

from draft_stdio import close_tool, initialize_tool, json_bytes, propose_edit
from host import FEATURE, HOST, PRE_COMMIT_REFUSALS, SqliteProject, inspect_project_source, replace, run, sdk
from resolve_approved_tool_startup import ToolStartupError, resolve_approved_entry_point
from scan_discovery_layout import scan_roots
from select_discovered_tool import select_tool


async def run_adapter(project, selection, output, observation, *, sqlite=False):
    source = project.read_bytes()
    _, refusal, _ = inspect_project_source(project, source, selection, observation)
    if refusal:
        return refusal
    existing = selection.get("reopenSqlite") if sqlite else None
    database = SqliteProject(Path(existing).parent if existing else output) if sqlite else None
    reopen_revision = None
    if existing:
        if Path(existing) != database.database or not database.database.is_file():
            raise ValueError("expected an existing host-local SQLite checkpoint")
        checkpoint = database.read()
        if checkpoint.bytes.copy_bytes() != source:
            observation.update(diagnostic="SDK.STALE_ARTIFACT", pointer="/project/sha256",
                               cause="The working export differs from the SQLite checkpoint.")
            return "stale-before-proposal"
        reopen_revision = checkpoint.revision
    framed = selection["framedTool"]
    reference = framed["reference"]
    features = set() if selection["mode"] == "unavailable" else {FEATURE}
    discovery = selection.get("toolDiscovery")
    if discovery is not None:
        roots = [Path(root) for root in discovery["roots"]]
        inventory = scan_roots(roots, target=tuple(discovery["target"]))
        selected = select_tool(inventory["candidates"], reference, HOST, features,
                               preferred_descriptor=discovery.get("preferredDescriptor"))
        if selected["status"] != "selected":
            observation["discoveryResolution"] = {
                "instanceId": selected["instanceId"], "status": selected["status"],
                "candidateCount": len(inventory["candidates"]),
            }
            raise ToolStartupError(selected["status"], "saved Tool reference could not be resolved")
        candidate = selected["candidate"]
        observation["discoverySelection"] = {
            **{key: candidate[key] for key in ("toolId", "version", "rootRank")},
            "candidateCount": len(inventory["candidates"]),
        }
    else:
        candidate = framed["candidate"]
    entry = resolve_approved_entry_point(candidate, reference, HOST, features, framed.get("approval"))
    child = await asyncio.create_subprocess_exec(
        framed["interpreter"], str(entry), *framed.get("fixtureArgs", []),
        stdin=asyncio.subprocess.PIPE, stdout=asyncio.subprocess.PIPE,
    )
    finished = False

    async def finish_tool():
        nonlocal finished
        if finished:
            return
        await close_tool(child, live["shutdownAcknowledgement"])
        finished = True

    async def request_proposal(request):
        proposal = await propose_edit(child.stdout, child.stdin, request, reference.get("settings"))
        await finish_tool()
        return proposal

    try:
        live = await initialize_tool(child.stdout, child.stdin, candidate, reference, HOST, features)
        loop = asyncio.get_running_loop()

        def exchange(method, _selection, _output, request=None):
            if method == "describe":
                return json_bytes(live["capabilities"])
            return asyncio.run_coroutine_threadsafe(request_proposal(request), loop).result()

        status = await asyncio.to_thread(
            run, project, selection, output, observation, database, exchange=exchange, reopen=bool(existing),
            expected_source=source, expected_revision=reopen_revision,
        )
        await finish_tool()
        if database is not None and status not in PRE_COMMIT_REFUSALS:
            final_project = database.read().bytes.copy_bytes()
            if project.read_bytes() != final_project:
                replace(project, final_project)
            if existing:
                copyfile(database.database, output / database.database.name)
        return status
    finally:
        if child.returncode is None:
            child.kill()
            await child.wait()


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--sqlite", action="store_true", help="Save and Undo through the host-local project database")
    parser.add_argument("working_file", type=Path)
    parser.add_argument("case_file", type=Path)
    parser.add_argument("output_dir", type=Path)
    args = parser.parse_args()
    selection = json.loads(args.case_file.read_bytes())
    observation = {"undoDepth": [0, 0, 0]}
    try:
        observation["status"] = asyncio.run(run_adapter(
            args.working_file, selection, args.output_dir, observation, sqlite=args.sqlite,
        ))
    except ToolStartupError as error:
        observation.update(status="connection-failed", reason=str(error), diagnostic=error.diagnostic)
    except sdk.SdkError as error:
        observation.update(status="rejected", diagnostic=error.diagnostic.code)
    except (OSError, TimeoutError, ValueError) as error:
        observation.update(status="connection-failed", reason=str(error))
    print(json.dumps(observation))


if __name__ == "__main__":
    main()
