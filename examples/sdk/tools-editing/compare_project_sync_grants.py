"""Compare a native Project Sync capture with an independent serialized host replay."""

from argparse import ArgumentParser
from pathlib import Path
import json

from check_project_sync import (
    FIXTURE, GRANT_REPLACEMENT, NOTE_IDS, check_host_transactions, load_evidence_json,
    read_exports, require, sha256, verify_evidence,
)
from native_project_sync import notes_from_archive
from preflight_editing_profile import check_description_subset, sdk


PHASES = {"applied": "saved.ostfp", "undone": "undone.ostfp", "redone": "redone.ostfp", "reopened": "reopened.ostfp"}
LIVE_NEGOTIATION_FILES = (
    "live-tool.py", "live-tool-descriptor.json", "live-tool-reference.json", "live-withdrawn/initialize.json",
    *(f"live-{phase}/{name}" for phase in ("apply", "queued")
      for name in ("initialize.json", "request.json", "proposal.json", "shutdown.json")),
)


def check_live_negotiation(peer, receipt, exports, reference_trace):
    captured = receipt["liveNegotiation"]
    descriptor = load_evidence_json((peer / "live-tool-descriptor.json").read_bytes(), "installed Tool descriptor")
    saved = load_evidence_json((peer / "live-tool-reference.json").read_bytes(), "saved Tool reference")
    require(captured["transport"] == "framed-stdio" and
            captured["toolSha256"] == sha256((peer / "live-tool.py").read_bytes()),
            "The live Tool entry point differs from the capture")
    operation, target = "edit-note-velocity", "note-selection"
    require(saved["toolId"] == descriptor["toolId"] and saved["profileRevision"] == 1 and
            {"operation": operation, "target": target} in saved["requiredOperations"],
            "The saved Tool reference does not require the captured operation")
    offered = sdk.parse_draft_tool_description(json.dumps(descriptor["capabilities"]).encode())
    revisions = {row["stage"]: row["revision"] for row in reference_trace["stages"]}
    for phase, revision in (("apply", revisions["open"]), ("queued", revisions["undo"]),
                            ("withdrawn", revisions["undo"])):
        folder = peer / f"live-{phase}"
        init = load_evidence_json((folder / "initialize.json").read_bytes(), f"{phase} initialization")
        request, response = init["request"], init["response"]
        params = request["params"]
        require(request["method"] == "initialize" and request["id"] == response["id"] and response["status"] == "ok",
                f"{phase}: invalid initialization exchange")
        live = response["result"]
        require(live["toolId"] == descriptor["toolId"] and live["version"] == descriptor["version"] and
                live["transportVersion"] == params["transportVersion"] == 1,
                f"{phase}: initialized Tool differs from its package or transport version")
        actual = sdk.parse_draft_tool_description(json.dumps(live["capabilities"]).encode())
        require(check_description_subset(offered, actual)["compatible"] and
                saved["settings"]["schema"] in live["settingsSchemas"] and
                set(live["settingsSchemas"]) <= set(descriptor["settingsSchemas"]),
                f"{phase}: initialized operations or settings exceed the descriptor")
        host = {"revisions": params["hostRevisions"], "operations": [
            {**item, "requiredHostFeatures": []} for item in params["hostOperations"]
        ]}
        features = set(params["hostFeatures"])
        static = sdk.negotiate_draft_tool(host, offered, target, features)
        require(static is not None and operation in static["operations"], f"{phase}: static Tool offer was ineligible")
        agreement = sdk.negotiate_draft_tool(host, actual, target, features)
        if phase == "withdrawn":
            require((agreement is None or operation not in agreement["operations"]) and
                    captured[phase] == {"projectRevision": revision, "status": "refused-before-proposal"},
                    "The withdrawn Tool operation did not reproduce the recorded refusal")
            continue
        require(agreement is not None and agreement["revision"] == 1 and operation in agreement["operations"],
                f"{phase}: live Tool operation was not negotiated")
        wire_request = (folder / "request.json").read_bytes()
        wire_proposal = (folder / "proposal.json").read_bytes()
        require(wire_request == exports["vst3-request.json"] and wire_proposal == exports["vst3-proposal.json"] and
                captured[phase] == {"projectRevision": revision, "requestSha256": sha256(wire_request),
                                    "proposalSha256": sha256(wire_proposal)},
                f"{phase}: live proposal or selected notes differ from the reference")
        shutdown = load_evidence_json((folder / "shutdown.json").read_bytes(), f"{phase} shutdown")
        close_request, close_response = shutdown["request"], shutdown["response"]
        require(live.get("shutdownAcknowledgement") is True and close_request["method"] == "shutdown" and
                close_request["id"] == close_response["id"] and close_response["status"] == "ok",
                f"{phase}: Tool did not acknowledge shutdown")
    return {"transport": captured["transport"], "toolId": descriptor["toolId"], "toolVersion": descriptor["version"],
            "projectRevisions": {"apply": revisions["open"], "queued": revisions["undo"]},
            "withdrawn": "refused-before-proposal"}


def compare(source, peer):
    reference = load_evidence_json((source / "report.json").read_bytes(), "native Project Sync report")
    checks = {"require_native_wire": True, "require_storage_revisions": True}
    exports = read_exports(source / "exports", **checks)
    verify_evidence(reference, exports, FIXTURE.read_bytes(), **checks)
    audit = check_host_transactions(source / "transactions.json", reference["hostBuild"], reference["trace"],
                                    reference["hostTransactionLogSha256"])
    require(reference["hostTransactionAudit"] == audit, "The reference host transaction audit changed")
    grant = load_evidence_json(exports[GRANT_REPLACEMENT], GRANT_REPLACEMENT)
    receipt = load_evidence_json((peer / "report.json").read_bytes(), "peer grant replacement report")
    require(receipt.get("kind") == "OSTF-Tools-Native-Grant-Replacement" and receipt.get("version") == 1,
            "Unsupported peer grant replacement report")
    reference_host = reference["hostExecutableSha256"]
    peer_host = receipt["hostExecutableSha256"]
    require(len(peer_host) == 64 and all(c in "0123456789abcdef" for c in peer_host) and peer_host != reference_host,
            "Expected a distinct peer host executable identity")
    require(receipt["proposalSha256"] == sha256(exports["vst3-proposal.json"]),
            "The peer did not use the recorded Tool proposal")

    phases = receipt["phases"]
    for phase, name in PHASES.items():
        archive = (peer / f"{phase}.ostfp").read_bytes()
        require(archive == exports[name] and receipt["projectArchiveSha256"].get(phase) == sha256(archive),
                f"{phase}: OSTFP does not match the reference checkpoint")
        expected = [(note["pitch"], note["velocity"]) for note in notes_from_archive(archive, NOTE_IDS)]
        actual = [(note["pitch"], note["velocity"]) for note in phases[phase]]
        require(actual == expected, f"{phase}: native notes do not match the saved score")
    require(phases["applied"] == phases["redone"] == phases["reopened"],
            "The peer changed native note data after Redo or reopen")

    history = receipt["history"]
    applied_undo = history["applied"]["undo"]
    seed_undo = history["seeded"]["undo"]
    require(len(applied_undo) == len(seed_undo) + 1 and applied_undo[:-1] == seed_undo
            and history["undone"]["undo"] == seed_undo and history["undone"]["can_redo"] is True
            and history["redone"] == history["applied"] and history["redone"]["can_redo"] is False,
            "The peer did not restore the single native history entry")
    undone_project = sha256((peer / "undone.bin").read_bytes())
    require(receipt["redoneProjectSha256"] == sha256((peer / "redone.bin").read_bytes()),
            "The peer's native Redo project identity changed")
    for label in ("retiredWrite", "readOnlyWrite"):
        observed = receipt["refusals"][label]
        require(observed == {
            "diagnostic": grant[label], "projectRevision": grant["projectRevision"], "notes": phases["undone"],
            "history": history["undone"], "savedProjectSha256": undone_project,
        }, f"{label}: peer refusal does not match the Project Sync decision and native Undo state")
    result = {
        "status": "matched", "referenceHostExecutableSha256": reference_host, "peerHostExecutableSha256": peer_host,
        "proposalSha256": receipt["proposalSha256"], "projectRevision": grant["projectRevision"],
        "diagnostics": {name: grant[name] for name in ("retiredWrite", "readOnlyWrite")},
        "checkpointArchives": {name: receipt["projectArchiveSha256"][name] for name in PHASES},
    }
    if "liveNegotiation" in receipt or any((peer / name).exists() for name in LIVE_NEGOTIATION_FILES):
        require(all((peer / name).is_file() for name in LIVE_NEGOTIATION_FILES),
                "The independent live Tool capture is incomplete")
        result["liveNegotiation"] = check_live_negotiation(peer, receipt, exports, reference["trace"])
    return result


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("reference", type=Path)
    parser.add_argument("peer", type=Path)
    args = parser.parse_args()
    print(json.dumps(compare(args.reference, args.peer), indent=2))


if __name__ == "__main__":
    main()
