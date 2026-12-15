"""Compare a DAW-authored editing transaction log with checked startup artifacts."""

import hashlib
import json


LOG_FORMAT = "OSTF-Tools-Editing-Host-Transactions"
LOG_LIMIT = 65_536
AUDITED_CASES = {"preview-apply", "discover-and-apply", "discover-identical-copies"}


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"Duplicate member in DAW transaction log: {key}")
        result[key] = value
    return result


def expected_transactions(report):
    if report.get("initializeTrace") is not True or report.get("discoveryCases") is not True:
        raise ValueError("Host transaction audit requires Tool discovery and initialize traces.")
    cases = []
    for row in report["cases"]:
        scenario = row["case"]
        if scenario not in AUDITED_CASES:
            continue
        extension = row["format"]
        observed = row["adapter"]
        if observed["status"] != "committed-and-undone":
            raise ValueError(f"{extension}/{scenario}: expected a committed and undone edit.")
        files = observed["outputFiles"]
        cases.append({
            "format": extension,
            "case": scenario,
            "initializeSha256": observed["toolInitializeSha256"],
            "events": [
                {
                    "stage": "preview", "requestSha256": files["request.json"],
                    "proposalSha256": files["proposal.json"], "candidateSha256": files[f"preview.{extension}"],
                    "workingSha256": files[f"preview-working.{extension}"], "undoDepth": observed["previewUndoDepth"],
                },
                {"stage": "save", "projectSha256": files[f"saved.{extension}"], "undoDepth": observed["undoDepth"][1]},
                {"stage": "reopen", "scoreSha256": files["reopened.ostf"]},
                {"stage": "undo", "workingSha256": observed["workingSha256"], "undoDepth": observed["undoDepth"][2]},
            ],
        })
    required = {(extension, case) for extension in ("ostf", "ostfp")
                for case in ("preview-apply", "discover-and-apply")}
    identities = {(row["format"], row["case"]) for row in cases}
    if not required <= identities or len(identities) != len(cases):
        raise ValueError("Host transaction audit requires unique preview and discovery cases for Core and OSTFP.")
    return cases


def check_host_transactions(path, report, expected_digest):
    with path.open("rb") as source:
        data = source.read(LOG_LIMIT + 1)
    if not data or len(data) > LOG_LIMIT:
        raise ValueError("DAW transaction log is empty or exceeds its byte limit.")
    if hashlib.sha256(data).hexdigest() != expected_digest:
        raise ValueError("The DAW transaction log changed during verification.")
    log = json.loads(data, object_pairs_hook=unique_object)
    if (not isinstance(log, dict) or set(log) != {"format", "version", "hostBuild", "cases"}
            or log["format"] != LOG_FORMAT or type(log["version"]) is not int or log["version"] != 1):
        raise ValueError("Unsupported DAW editing transaction log.")
    if log["hostBuild"] != report["hostBuild"]:
        raise ValueError("The transaction log identifies a different host build.")
    expected = expected_transactions(report)
    captured = log["cases"]
    if not isinstance(captured, list) or len(captured) != len(expected):
        raise ValueError("DAW transaction log has missing or extra cases.")
    for actual, reference in zip(captured, expected, strict=True):
        # Exact JSON value types also distinguish booleans from Undo depths.
        if json.dumps(actual, sort_keys=True) != json.dumps(reference, sort_keys=True):
            raise ValueError(f"{reference['format']}/{reference['case']}: DAW transaction differs from the retained artifacts.")
    return {"formatVersion": 1, "casesChecked": len(expected), "eventsChecked": len(expected) * 4}
