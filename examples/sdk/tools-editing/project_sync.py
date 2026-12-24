"""Repeat the background harmony and Undo exchange with the Python SDK."""

from dataclasses import replace
import json
import sys
from pathlib import Path

from preflight_editing_profile import SdkError, sdk
from ostf_sdk.tools import ProjectSyncClient, ProjectSyncHost


def encode(data):
    return sdk.ByteSequence.capture(json.dumps(data, ensure_ascii=False).encode(), 1_000_000)


def expect_error(action, code):
    try:
        action()
    except SdkError as error:
        assert error.diagnostic.code == code
    else:
        raise AssertionError(f"Expected {code}")


def check_publication():
    from itertools import permutations
    from collections import UserDict

    host = ProjectSyncHost("test", {"score": encode(1)})
    initial = host.subscribe("score")
    key = initial.subscription_id

    class RacingViews(UserDict):
        def __getitem__(self, scope):
            host.publish_committed(1, {"score": encode(2)})
            return super().__getitem__(scope)

    expect_error(lambda: host.publish_committed(1, RacingViews(score=encode(99))), "SDK.STALE_ARTIFACT")
    assert host.project_revision == 2 and host.read(key, 2).view.copy_bytes() == b"2"
    expect_error(lambda: host.publish_committed(2, {"other": encode(9)}), "SDK.INVALID_ARGUMENT")
    assert host.notice(key, 2) is None
    replies = [host.read(key, 2)]
    for revision in range(3, 6):
        host.publish_committed(revision - 1, {"score": encode(revision)})
        replies.append(host.read(key, revision))
    for order in permutations(replies):
        client = ProjectSyncClient(initial)
        latest = 1
        for reply in order:
            current = reply.project_revision
            assert client.notify(dict(subscriptionId=key, projectRevision=current)) == (current > latest)
            latest = max(latest, current)
        assert client.snapshot is None
        for reply in reversed(order):
            assert client.accept(reply) == (reply.project_revision == 5)
        assert client.snapshot.view.copy_bytes() == b"5"
    assert host.notice(key, 1) == host.notice(key, 1) == dict(subscriptionId=key, projectRevision=5)


def main():
    check_publication()
    score_path = Path(__file__).resolve().parents[2] / "6.0/a-path-into-the-chorus.ostf"
    score = json.loads(score_path.read_bytes())
    del score["song"]["primaryLyricDocumentId"]
    score["lyrics"] = {key: [] for key in score["lyrics"]}
    original = encode(score)
    narrow = encode(score["tracks"][0]["clips"][1]["notes"])

    def views(full):
        return {"score": full, "notes": narrow}

    host = ProjectSyncHost("open-a", views(original))
    other = ProjectSyncHost("open-b", views(original))
    harmony_tool = host.subscribe("score")
    note_tool = host.subscribe("score")
    client = ProjectSyncClient(note_tool)
    limited_tool = host.subscribe("notes")
    unrelated = other.subscribe("score")
    selected_note = score["tracks"][0]["clips"][1]["notes"][0]["id"]
    proposal = encode([{"id": "sync.scale", "start": 480, "duration": 480,
                        "tonic": {"step": "A", "alter": 0}, "intervals": [0, 2, 3, 5, 7, 8, 10]}])
    output = sdk.write_draft_core_scale_additions(original.copy_bytes(), original.identify(),
                                                 1_000_000, 480, 960, proposal.copy_bytes()).output
    if "--managed" in sys.argv:
        from managed_sync import check_session
        check_session(original, output, selected_note, encode, expect_error)
    session = sdk.ExternalOstfSession("open-external", original, views)
    grant = session.join("score", {"edit-scale": lambda _current, _payload: output})
    for invalid_scope in ("unknown-scope", {}, []):
        expect_error(lambda: host.replace_subscription(note_tool.subscription_id, invalid_scope), "SDK.INVALID_ARGUMENT")
        expect_error(lambda: session.replace_subscription(grant.subscription_id, invalid_scope), "SDK.INVALID_ARGUMENT")
    assert host.read(note_tool.subscription_id, 1).view.copy_bytes() == original.copy_bytes()
    assert session.revision == session.saved_revision == 1
    assert session.notice(grant.subscription_id, 1) is None
    assert session.apply(grant.subscription_id, 1, "scope-recovery", "edit-scale", proposal) == 2
    assert session.undo() == 3
    old_reply = session.read(grant.subscription_id, 3)
    assert old_reply.view.copy_bytes() == original.copy_bytes()
    old_client = ProjectSyncClient(old_reply)
    read_grant = session.replace_subscription(grant.subscription_id, "notes")
    old_client.disconnect()
    assert old_client.snapshot is None and not old_client.accept(old_reply)
    assert read_grant.subscription_id != grant.subscription_id and read_grant.project_revision == 3
    assert read_grant.view.copy_bytes() == narrow.copy_bytes()
    expect_error(lambda: session.read(grant.subscription_id, 3), "SDK.STALE_ARTIFACT")
    expect_error(lambda: session.apply(grant.subscription_id, 3, "queued-edit", "edit-scale", proposal),
                 "SDK.STALE_ARTIFACT")
    expect_error(lambda: session.apply(read_grant.subscription_id, 3, "queued-edit", "edit-scale", proposal),
                 "SDK.INVALID_ARGUMENT")
    assert session.revision == 3 and session.saved_revision == 1
    assert session.export_snapshot()[1].copy_bytes() == original.copy_bytes()
    assert session.notice(read_grant.subscription_id, 3) is None
    assert session.redo() == 4
    assert session.export_snapshot()[1].copy_bytes() == output.copy_bytes()
    assert session.read(read_grant.subscription_id, 4).view.copy_bytes() == narrow.copy_bytes()
    session.close()
    assert host.publish_committed(harmony_tool.project_revision, views(output)) == 2
    expect_error(lambda: host.publish_committed(note_tool.project_revision, views(original)), "SDK.STALE_ARTIFACT")
    expect_error(lambda: other.read(note_tool.subscription_id, 1), "SDK.STALE_ARTIFACT")
    assert other.notice(unrelated.subscription_id, 1) is None
    assert host.notice(harmony_tool.subscription_id, 1)["projectRevision"] == 2
    update = host.notice(note_tool.subscription_id, 1)
    assert client.notify(update)
    assert not client.notify(update) and client.snapshot is None
    request = client.read_request()
    assert request == update
    for notice in (None, [], {}, {"subscriptionId": "", "projectRevision": 2},
                   {"subscriptionId": note_tool.subscription_id, "projectRevision": "2"}):
        expect_error(lambda: client.notify(notice), "SDK.INVALID_ARGUMENT")
    assert not client.notify({"subscriptionId": limited_tool.subscription_id, "projectRevision": "2"})
    assert client.read_request() == request and client.snapshot is None
    refreshed = host.read(request["subscriptionId"], request["projectRevision"])
    for reply in (None, [], {}, replace(refreshed, subscription_id=""),
                  replace(refreshed, project_revision="2"), replace(refreshed, view=b"")):
        expect_error(lambda: client.accept(reply), "SDK.INVALID_ARGUMENT")
        assert client.read_request() == request and client.snapshot is None
    assert not client.accept(host.read(limited_tool.subscription_id, 2))
    assert not client.accept(replace(refreshed, subscription_id=limited_tool.subscription_id,
                                     project_revision="bad", view=None))
    assert client.accept(refreshed)
    assert not client.accept(refreshed)
    assert not client.accept(None)
    assert client.read_request() is None
    background = json.loads(client.snapshot.view.copy_bytes())
    assert background["harmony"]["scales"][0]["id"] == "sync.scale"
    assert background["tracks"][0]["clips"][1]["notes"][0]["id"] == selected_note
    assert host.notice(limited_tool.subscription_id, 1)["projectRevision"] == 2
    assert host.read(limited_tool.subscription_id, 2).view.copy_bytes() == narrow.copy_bytes()
    assert json.loads(note_tool.view.copy_bytes())["harmony"]["scales"] == []
    expect_error(lambda: host.publish_committed(2, {"notes": narrow}), "SDK.INVALID_ARGUMENT")
    assert host.project_revision == 2
    assert host.publish_committed(2, views(original)) == 3
    undo_notice = host.notice(note_tool.subscription_id, 1)
    assert undo_notice["projectRevision"] == 3
    assert client.notify(undo_notice)
    assert not client.notify(update)
    assert not client.accept(refreshed) and client.snapshot is None
    after_undo = host.read(note_tool.subscription_id, 3)
    assert client.accept(after_undo)
    assert client.snapshot.view.copy_bytes() == original.copy_bytes()
    client.disconnect()
    assert not client.accept(after_undo)
    assert not client.accept(None)
    assert not client.notify(undo_notice)
    assert not client.notify(None)
    assert client.read_request() is None and client.snapshot is None
    assert host.read(note_tool.subscription_id, 2).view.copy_bytes() == original.copy_bytes()
    assert host.notice(note_tool.subscription_id, 3) is None
    reopened = host.replace_subscription(note_tool.subscription_id, "notes")
    expect_error(lambda: host.read(note_tool.subscription_id, 3), "SDK.STALE_ARTIFACT")
    assert reopened.subscription_id != note_tool.subscription_id and reopened.project_revision == 3
    assert reopened.view.copy_bytes() == narrow.copy_bytes()
    assert not ProjectSyncClient(reopened).notify(undo_notice)
    host.close()
    expect_error(lambda: host.read(reopened.subscription_id, 3), "SDK.STALE_ARTIFACT")
    print(json.dumps({"editRevision": 2, "undoRevision": 3, "visibleNote": selected_note, "backgroundScale": "sync.scale",
                      "grantReplacement": {"revision": 3, "retiredWrite": "SDK.STALE_ARTIFACT",
                                           "readOnlyWrite": "SDK.INVALID_ARGUMENT", "redoRevision": 4}},
                     separators=(",", ":")))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run the example without Python optimization.")
    main()
