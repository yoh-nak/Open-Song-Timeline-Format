"""Replay authorized parameter projections of confirmed SQLite checkpoints."""

import json
from pathlib import Path
import subprocess

from ostf_sdk import ByteSequence, ProjectSyncClient, ProjectSyncHost, SdkError, inspect_edition_ostfp
from native_plugin_state_package import LIMITS, read_states

HERE = Path(__file__).resolve().parent


def _views(archive, observed):
    project = inspect_edition_ostfp(archive, LIMITS)
    devices = []
    for state in read_states(archive):
        receipt = state.receipt()
        key = f"{state.format}:{state.plugin_id}:{receipt['sha256']}"
        devices.append({"format": state.format, "gainPercent": observed[key]})
    score = json.loads(project.score.original.copy_bytes())
    view = {
        "all": {"devices": devices},
        "vst3": {"devices": devices[:1]},
        "score": {"title": score["song"]["title"]},
    }
    return {scope: ByteSequence.capture(json.dumps(data, separators=(",", ":")).encode(), 4096)
            for scope, data in view.items()}


def _require(condition, message):
    if not condition:
        raise RuntimeError(message)


def _replay(stages, observed):
    initial = stages["open"]
    host = ProjectSyncHost("native-state-project", _views(initial.bytes.copy_bytes(), observed))
    editor = ProjectSyncClient(host.subscribe("all"))
    watcher = ProjectSyncClient(host.subscribe("vst3"))
    retired = None
    # Selection is application state. The editor continues to display CLAP
    # while the authorized background view receives changes to VST3.
    selected_device = "clap"
    trace = []
    expected_devices = {
        "open": (25, 25), "apply": (62.5, 25), "undo": (25, 25),
        "external-clap": (25, 62.5), "stale-save": (25, 62.5),
        "rebased-vst3": (62.5, 62.5), "later-clap": (62.5, 25), "stale-undo": (62.5, 25),
    }
    for name, checkpoint in stages.items():
        revision = int(checkpoint.revision)
        if revision != host.project_revision:
            _require(revision == host.project_revision + 1, "reference log skipped a committed checkpoint")
            host.publish_committed(host.project_revision, _views(checkpoint.bytes.copy_bytes(), observed))
        refreshed = []
        for label, client in (("editor", editor), ("watcher", watcher)):
            prior = client.snapshot
            notice = host.notice(prior.subscription_id, prior.project_revision)
            if notice is None:
                continue
            _require(set(notice) == {"subscriptionId", "projectRevision"}, "notice exposed view data")
            _require(client.notify(notice) and client.snapshot is None, "notice left cached state readable")
            _require(not client.accept(prior), "Tool accepted obsolete state during refresh")
            if label == "editor" and retired is not None:
                _require(not client.accept(retired), "Tool accepted a delayed reply from a revoked grant during refresh")
            request = client.read_request()
            view = host.read(request["subscriptionId"], request["projectRevision"])
            _require(client.accept(view), "Tool did not accept its current authorized view")
            _require(not client.notify(notice), "a duplicate notice invalidated the refreshed view")
            refreshed.append(label)
        if name == "external-clap":
            former = editor.snapshot
            retired = former
            replacement = host.replace_subscription(former.subscription_id, "score")
            editor.disconnect()
            _require(editor.snapshot is None and not editor.accept(former), "retired client retained state")
            editor = ProjectSyncClient(replacement)
            _require(not editor.accept(former) and not editor.notify({
                "subscriptionId": former.subscription_id, "projectRevision": revision,
            }), "new grant accepted delivery under the retired grant")
            for lookup in (host.notice, host.read):
                try:
                    lookup(former.subscription_id, revision)
                except SdkError as error:
                    _require(error.diagnostic.code == "SDK.STALE_ARTIFACT", "retired grant gave an unexpected error")
                else:
                    raise RuntimeError("retired grant could still read")

        editor_view = json.loads(editor.snapshot.view.copy_bytes())
        watcher_view = json.loads(watcher.snapshot.view.copy_bytes())
        vst, clap = expected_devices[name]
        _require(watcher_view == {"devices": [{"format": "vst3", "gainPercent": vst}]}, "watcher view exceeded its grant")
        if revision < 4:
            _require(editor_view == {"devices": [
                {"format": "vst3", "gainPercent": vst}, {"format": "clap", "gainPercent": clap},
            ]}, "editor background view did not track committed values")
        else:
            _require(list(editor_view) == ["title"], "narrowed view leaked plug-in state")
        expected_refresh = [] if name in ("open", "stale-save", "stale-undo") else ["editor", "watcher"]
        _require(refreshed == expected_refresh, "committed and rejected edits notified the wrong Tools")
        trace.append({"stage": name, "revision": revision, "selection": selected_device, "refreshed": refreshed,
                      "editor": editor_view, "watcher": watcher_view})
    return trace


def check_parameter_sync(directory, stages, witnesses):
    observed = {f"{state.format}:{state.plugin_id}:{state.receipt()['sha256']}": value for state, value in witnesses}
    trace = _replay(stages, observed)
    inputs = []
    for name, checkpoint in stages.items():
        path = directory / f"sync-{name}.ostfp"
        path.write_bytes(checkpoint.bytes.copy_bytes())
        inputs.append({"name": name, "revision": int(checkpoint.revision), "path": str(path)})
    fixture = directory / "parameter-sync.json"
    fixture.write_text(json.dumps({"stages": inputs, "observed": observed, "expected": trace}), encoding="utf-8")
    js = subprocess.run(["node", str(HERE / "native-parameter-sync.mjs"), str(fixture)],
                        stdout=subprocess.PIPE, timeout=20, check=True)
    _require(json.loads(js.stdout) == trace, "the SDKs published different authorized Project Sync views")
    return trace
