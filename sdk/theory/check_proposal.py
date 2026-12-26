"""Verify the public add-only interchange against a standalone Core Score."""
import json
from pathlib import Path
import subprocess

from ostf_sdk import (
    SdkError, encode_draft_scale_context, read_draft_scale_context,
    write_draft_core_scale_additions,
)


def propose(source, start, end):
    context = read_draft_scale_context(source, len(source), start, end)
    raw = subprocess.check_output(
        ["node", str(Path(__file__).with_name("proposal.mjs"))],
        input=encode_draft_scale_context(context),
    )
    return context.original.identify(), raw


if __name__ == "__main__":
    path = Path("examples/6.0/a-path-into-the-chorus.ostf")
    original = path.read_bytes()
    identity, proposal = propose(original, 960, 4800)
    rows = json.loads(proposal)
    assert [(r["start"], r["duration"]) for r in rows] == [(960, 2880), (3840, 960)]
    limit = len(original) + 65536
    draft = write_draft_core_scale_additions(original, identity, limit, 960, 4800, proposal)
    updated = draft.output.copy_bytes()
    reopened = json.loads(updated)
    assert reopened["harmony"]["scales"] == rows
    reopened["harmony"]["scales"] = []
    assert reopened == json.loads(original)
    assert draft.original.copy_bytes() == original
    assert propose(updated, 960, 4800)[1] == b"[]"
    gaps = json.loads(propose(updated, 0, 7680)[1])
    assert [(r["start"], r["duration"]) for r in gaps] == [(0, 960), (4800, 2880)]
    try:
        write_draft_core_scale_additions(updated, identity, limit, 960, 4800, proposal)
    except SdkError as exc:
        assert exc.diagnostic.code == "SDK.STALE_ARTIFACT"
    else:
        raise AssertionError("stale context accepted")
    assert path.read_bytes() == original
    print("Core context, additions, reopen, gap fill and stale refusal OK")
