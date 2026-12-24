# SPDX-License-Identifier: MIT
"""Replay the piano-roll wire contract between independent host and Tool processes."""

from hashlib import sha256
import json
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory


ROOT = Path(__file__).resolve().parents[3]
OPERATIONS = (
    ("read-piano-roll", "piano-roll-range"), ("place-notes", "empty-note-clip"),
    ("edit-note-gates", "note-selection"), ("edit-midi-event-values", "midi-event-selection"),
)
MIDI_FIELDS = {"controlChange": "value", "programChange": "program", "pitchBend": "value14",
               "channelPressure": "value", "polyPressure": "value"}


def run_tool():
    # This executable has no SDK dependency. It uses the documented JSON only.
    if sys.argv[1] == "--describe":
        print(json.dumps({"revisions": [1], "operations": [
            dict(operation=op, target=target, requiredHostFeatures=[] if op == "read-piano-roll"
                 else ["edit-transaction"]) for op, target in OPERATIONS
        ]}))
        return
    wire = sys.stdin.buffer.read()
    request = json.loads(wire)
    assert request["revision"] == 1
    data = request["input"]
    assert data["base"] and request["target"] == dict(OPERATIONS)[request["operation"]]
    if request["operation"] == "edit-note-gates":
        first, second = data["notes"]
        assert first["pitch"] == second["pitch"]
        changes = [dict(noteId=first["id"], startTick=first["startTick"] + 1, endTick=first["endTick"] + 2),
                   dict(noteId=second["id"], delete=True)]
    elif request["operation"] == "place-notes":
        assert data["notes"] == []
        changes = [dict(noteId=data["selection"]["ids"][0], startTick=9, endTick=13, pitch=60)]
    else:
        changes = [dict(eventId=event["id"], before=event[MIDI_FIELDS[event["type"]]],
                        after=event[MIDI_FIELDS[event["type"]]] + 1) for event in data["midiEvents"]]
    print(json.dumps(dict(requestSha256=sha256(wire).hexdigest(), changes=changes)))


def verify(directory, cli, operation, score, bounds, ids):
    directory.mkdir()
    source = directory / "original.ostf"
    original = json.dumps(score, indent=2).encode()
    source.write_bytes(original)
    workspace = directory / "score.sqlite"
    tool = [sys.executable, "-I", str(Path(__file__).resolve())]

    def host(action, *arguments):
        args = [*cli, action, *([] if action == "tool-describe" else [workspace]), *arguments]
        reply = subprocess.run(args, check=False, capture_output=True, timeout=45, cwd=directory)
        assert reply.returncode in (0, 1) and reply.stdout, (action, reply.stderr)
        result = json.loads(reply.stdout)
        assert (result.get("status") == "rejected") == bool(reply.returncode)
        return result

    descriptor = directory / "tool.json"
    descriptor.write_bytes(subprocess.check_output([*tool, "--describe"]))
    assert host("tool-describe")["revisions"] == [1]
    opened = host("init", source)
    assert opened["status"] == "opened", opened
    track, clip, start, end = bounds
    common = ["--base", opened["base"], "--track", track, "--clip", clip,
              "--ticks", str(start), str(end), "--tool-description", descriptor]
    selection_flag = {"place-notes": "--new-id", "edit-note-gates": "--note", "edit-midi-event-values": "--event"}
    select = [item for item_id in ids for item in (selection_flag[operation], item_id)]
    read = host("tool-request", "read-piano-roll", *common)
    assert read["status"] == "tool-request", read
    view = json.loads(read["request"])["input"]
    assert "notes" in view and "midiEvents" in view
    if operation == "edit-note-gates":
        assert [(row["id"], row["startTick"], row["endTick"]) for row in view["notes"]] == [
            ("first-a", 8, 12), ("second-a", 10, 14)]
    if operation == "edit-midi-event-values":
        assert [row["id"] for row in view["midiEvents"]] == ids + ["mode"]
    old_descriptor = descriptor.read_bytes()
    descriptor.write_text(json.dumps({"revisions": [2], "operations": []}), encoding="utf8")
    assert host("tool-request", operation, *common, *select)["diagnostic"] == "SDK.INVALID_ARGUMENT"
    descriptor.write_bytes(old_descriptor)
    request = host("tool-request", operation, *common, *select)
    assert request["status"] == "tool-request", request
    wire = request["request"].encode()
    assert request["requestSha256"] == sha256(wire).hexdigest()
    proposal = json.loads(subprocess.check_output([*tool, "--reply"], input=wire))
    path = directory / "proposal.json"
    args = [operation, path, *common, *select]

    def put(value):
        path.write_text(json.dumps(value), encoding="utf8")

    put({**proposal, "requestSha256": "0" * 64})
    assert host("preview", *args)["diagnostic"] == "SDK.STALE_ARTIFACT"
    key = "eventId" if operation == "edit-midi-event-values" else "noteId"
    changes = proposal["changes"]
    for invalid in ([*changes, changes[0]], [{**changes[0], key: "unselected"}]):
        put({**proposal, "changes": invalid})
        assert host("preview", *args)["diagnostic"] == "SDK.INVALID_ARGUMENT"
    if operation == "edit-midi-event-values":
        put({**proposal, "changes": [{**changes[0], "before": 127}]})
        assert host("preview", *args)["diagnostic"] == "SDK.STALE_ARTIFACT"
    else:
        put({**proposal, "changes": [{**changes[0], "startTick": end}]})
        assert host("preview", *args)["diagnostic"] == "SDK.INVALID_ARGUMENT"
    put(proposal)
    preview = host("preview", *args)
    assert preview["status"] == "preview", preview
    assert host("status")["base"] == opened["base"]
    assert host("apply", *args, "--approve", "incorrect")["diagnostic"] == "SDK.STALE_ARTIFACT"
    saved = host("apply", *args, "--approve", preview["approval"])
    assert saved["status"] == "saved" and saved["sha256"] == preview["outputSha256"], saved
    out = directory / "saved.ostf"
    assert host("export", out, "--base", saved["base"])["status"] == "exported"
    target = next(t for t in score["tracks"] if t["id"] == track)
    target = next(c for c in target["clips"] if c["id"] == clip)
    if operation == "edit-note-gates":
        target["notes"][0].update(start=1, duration=5)
        target["notes"].pop(1)
    elif operation == "place-notes":
        target["notes"] = [dict(id=ids[0], start=1, duration=4, pitch=60)]
    else:
        for event in target["midiEvents"][:-1]:
            event[MIDI_FIELDS[event["type"]]] += 1
        assert out.read_bytes() == json.dumps(score, indent=2).encode()
    assert json.loads(out.read_bytes()) == score
    assert host("apply", *args, "--approve", preview["approval"])["diagnostic"] == "SDK.STALE_ARTIFACT"
    undone = host("undo", "--base", saved["base"])
    restored = directory / "undo.ostf"
    assert host("export", restored, "--base", undone["base"])["status"] == "exported"
    assert restored.read_bytes() == source.read_bytes() == original
    print(operation, "negotiation, preview, separate-process save/reopen, exact Undo and refusals passed")


def main():
    path = Path(sys.argv[1]).resolve()
    os.environ["PYTHONPATH"] = str(path)
    cli = [sys.executable, "-B", "-m", "ostf_sdk._score_edit_cli"]
    original = json.loads((ROOT / "examples/sdk/stacked-notes.ostf").read_bytes())
    del original["performancePlans"]
    original["timeline"]["duration"] = 16
    clip = original["tracks"][0]["clips"][0]
    del clip["midiEvents"]
    clip["start"] = 8
    bounds = ("lead", "stacked", 8, 16)
    with TemporaryDirectory() as name:
        root = Path(name)
        verify(root / "gates", cli, "edit-note-gates", original, bounds, ["first-a", "second-a"])
        clip["notes"] = []
        verify(root / "place", cli, "place-notes", original, bounds, ["host.reserved"])
        fixture = json.loads((ROOT / "sdk/fixtures/core-midi-event-window.json").read_bytes())
        score = json.loads((ROOT / fixture["source"]).read_bytes())
        track, clip = fixture["trackId"], fixture["clipId"]
        selected = next(t for t in score["tracks"] if t["id"] == track)
        selected = next(c for c in selected["clips"] if c["id"] == clip)
        selected["midiEvents"] = [
            dict(id="bank", type="controlChange", controller=0, value=1, start=-120, order=-3),
            dict(id="patch", type="programChange", program=3, start=-120, order=-2),
            dict(id="bend", type="pitchBend", value14=8192, start=0),
            dict(id="hand", type="channelPressure", value=20, start=0),
            dict(id="key", type="polyPressure", pitch=62, value=21, start=0, targetNoteId="lite.note.2.1"),
        ]
        assert {row["type"] for row in selected["midiEvents"]} == MIDI_FIELDS.keys()
        ids = [row["id"] for row in selected["midiEvents"]]
        selected["midiEvents"].append(dict(id="mode", type="channelMode", controller=123, value=0, start=0))
        verify(root / "midi", cli, "edit-midi-event-values", score, (track, clip, 3700, 3841), ids)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without Python optimization.")
    if sys.argv[1] in ("--describe", "--reply"):
        run_tool()
    else:
        main()
