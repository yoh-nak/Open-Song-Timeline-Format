"""Exercise the Python host and replay delayed replies in a separate JS process."""

import json
from pathlib import Path
import subprocess

from ostf_sdk.project_sync import ProjectSession, ProjectView


def check_session(original, edited, note, encode, expect_error):
    stale, invalid = "SDK.STALE_ARTIFACT", "SDK.INVALID_ARGUMENT"

    def views(data):
        notes = json.loads(data.copy_bytes())["tracks"][0]["clips"][1]["notes"]
        ids = frozenset(item["id"] for item in notes)
        return {"score": ProjectView(data, ids | {"sync.scale"} if data == edited else ids),
                "notes": ProjectView(encode(notes), ids)}

    host = ProjectSession("managed", original, views)
    editor = host.subscribe("score")
    watcher = host.subscribe("score", (note,))
    first = watcher.snapshot
    base = editor.snapshot
    expect_error(lambda: host.commit(editor, first, edited), stale)
    assert host.commit(editor, base, edited) == 2
    second = watcher.snapshot
    assert second.view == edited and watcher.selection == (note,)
    limited = host.subscribe("score", ("sync.scale", note))
    previous = limited.snapshot
    old = limited
    expect_error(lambda: host.replace_grant(old, "missing"), invalid)
    assert old.snapshot is previous
    limited = host.replace_grant(old, "notes")
    assert old.snapshot is None and old.selection == ()
    expect_error(lambda: host.notice(old, 1), stale)
    assert limited.selection == (note,) and previous.subscription_id != limited.snapshot.subscription_id
    expect_error(lambda: host.undo(limited, previous), stale)
    restricted = limited.snapshot
    assert restricted.view == views(edited)["notes"].data
    assert host.undo(editor, editor.snapshot) == 3
    restored = watcher.snapshot
    assert host.project == restored.view == original and watcher.selection == (note,)
    assert limited.snapshot.view == restricted.view and limited.snapshot.project_revision == 3
    expect_error(lambda: host.commit(editor, base, edited), stale)
    assert host.commit(editor, editor.snapshot, encode(json.loads(original.copy_bytes()))) == 3

    def wire(snapshot):
        return dict(subscriptionId=snapshot.subscription_id, projectRevision=snapshot.project_revision,
                    view=list(snapshot.view.copy_bytes()))

    payload = dict(replies=list(map(wire, (first, second, restored, previous, restricted, limited.snapshot))),
                   notice=host.notice(watcher, 1))
    subprocess.run(["node", Path(__file__).with_name("managed-sync-client.mjs")],
                   input=json.dumps(payload).encode(), check=True)
    assert host.redo(editor, editor.snapshot) == 4 and host.project == edited
    chosen = host.subscribe("score", ("sync.scale", note))
    assert chosen.selection == ("sync.scale", note)
    assert host.undo(editor, editor.snapshot) == 5 and chosen.selection == (note,)
    assert host.commit(editor, editor.snapshot, edited) == 6 and chosen.selection == (note,)
    expect_error(lambda: host.redo(editor, editor.snapshot), invalid)
    host.revoke(limited)
    assert limited.snapshot is None and limited.selection == ()
    expect_error(lambda: host.notice(limited, 1), stale)
    host.close()
    assert editor.snapshot is watcher.snapshot is chosen.snapshot is None
    expect_error(lambda: host.undo(editor, base), stale)

    def incomplete(data):
        return views(data) if data == original else {"score": ProjectView(data)}

    failed = ProjectSession("incomplete", original, incomplete)
    reader = failed.subscribe("notes")
    before = reader.snapshot
    expect_error(lambda: failed.commit(reader, before, edited), invalid)
    assert failed.project == original and reader.snapshot is before and failed.notice(reader, 1) is None
    expect_error(lambda: failed.undo(reader, before), invalid)
    failed.close()

    # Simulate a grant change while the host is still preparing a publication.
    def interrupted(data):
        if data == edited:
            racing.revoke(writer)
        return views(data)

    racing = ProjectSession("interrupted", original, interrupted)
    writer = racing.subscribe("score")
    observer = racing.subscribe("notes")
    expect_error(lambda: racing.commit(writer, writer.snapshot, edited), stale)
    assert racing.project == original and racing.notice(observer, 1) is None
    expect_error(lambda: racing.undo(observer, observer.snapshot), invalid)
    racing.close()

    from stored_sync import check_storage
    check_storage(original, edited, views, note, expect_error)
