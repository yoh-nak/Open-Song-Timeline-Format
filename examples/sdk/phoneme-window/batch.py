"""Local, ordered pronunciation edits for a validated source and an optional current score."""
from copy import deepcopy

from candidates import fingerprint, locate, propose, recall


def _steps(source, edits):
    if not isinstance(edits, list) or not edits:
        raise ValueError("empty-edits")
    for edit in edits:
        if (not isinstance(edit, dict)
                or set(edit) not in ({"unitId", "language"}, {"unitId", "language", "manual"})
                or not isinstance(edit["unitId"], str)
                or ("manual" in edit and not isinstance(edit["manual"], dict))):
            raise ValueError("invalid-edit")
        result, audit, issues = propose(source, edit["unitId"], edit["language"],
                                        manual=edit.get("manual"))
        if not audit:
            raise ValueError(issues[0]["code"])
        yield source, result, audit, issues
        source = result


def record(source, edits):
    """Return an edited copy, a sidecar and review diagnostics. Save source separately."""
    warnings = []
    for _, result, _, issues in _steps(source, edits):
        warnings.extend(issues)
    data = dict(version=1, sourceSha256=fingerprint(source), edits=deepcopy(edits),
                resultSha256=fingerprint(result))
    return result, dict(data=data, sha256=fingerprint(data)), warnings


def _rebuild(source, journal):
    if (not isinstance(journal, dict) or set(journal) != {"data", "sha256"}
            or not isinstance(journal["data"], dict)
            or fingerprint(journal["data"]) != journal["sha256"]):
        raise ValueError("journal-mismatch")
    data = journal["data"]
    if (set(data) != {"version","sourceSha256","edits","resultSha256"}
            or type(data["version"]) is not int or data["version"] != 1):
        raise ValueError("unsupported-journal")
    if fingerprint(source) != data["sourceSha256"]:
        raise ValueError("source-mismatch")
    edits = data["edits"]
    variants = []
    for _, result, audit, _ in _steps(source, edits):
        uid = audit["unitId"]
        variant = locate(result, uid)["phonetics"][-1]
        variants.append((uid,variant))
    if fingerprint(result) != data["resultSha256"]:
        raise ValueError("result-mismatch")
    return result, variants


def restore(source, journal, selections, inventory, *, current=None):
    """Return the reconstructed score and receiver requests, or fail the entire batch.

    selections contains zero-based edit indices in the desired request order.
    current, if supplied, is used only for checking and selecting saved variants.
    """
    result, _ = _rebuild(source, journal)
    edits = journal["data"]["edits"]
    if (not isinstance(edits, list) or not isinstance(selections, list) or not selections
            or any(type(i) is not int or not 0 <= i < len(edits) for i in selections)
            or len(set(selections)) != len(selections)):
        raise ValueError("invalid-selection")

    target = result if current is None else current
    selected = set(selections)
    requests, errors, units = {}, [], set()
    for i, (before, _, audit, _) in enumerate(_steps(source, edits)):
        if i not in selected:
            continue
        uid = audit["unitId"]
        if uid in units:
            raise ValueError("duplicate-unit-selection")
        units.add(uid)
        request, issues = recall(before, target, audit, inventory)
        errors.extend(issues)
        requests[i] = request
    if errors:
        return None, [], errors
    return result, [requests[i] for i in selections], []
