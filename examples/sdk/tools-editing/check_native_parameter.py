"""Replay a common OSTF Tools request with live VST3 and optional CLAP gain."""

import json
from concurrent.futures import FIRST_COMPLETED, ThreadPoolExecutor, wait
from contextlib import contextmanager
import hashlib
import math
from pathlib import Path
from queue import Empty, Queue
import struct
import subprocess
import sys
from tempfile import TemporaryDirectory
from threading import Barrier, Event, Thread
from unittest.mock import Mock, patch

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "sdk" / "python" / "src"))

from ostf_sdk import (
    ByteSequence, ProjectSyncHost, SdkError, encode_draft_tool_proposal_request, inspect_edition_ostfp,
    parse_draft_tool_parameter_catalog, replace_ostfp_plugin_state,
)
from native_plugin_state_package import (
    LIMITS, SOURCE_WAV, NativeState, build_package, check_rejections, read_states, with_shared_vst3_state,
)
from native_parameter_sync import check_parameter_sync
from native_state_checkpoint import check_checkpoint
from parameter_attachment import ParameterAttachment, PluginSessionAttachment
from immediate_parameter_replay import make_typed_request, replay_immediate_gain
from plugin_parameter_host import (
    OPERATION, TARGET, TYPED_OPERATION, ReferenceParameterClient, ReferenceParameterHost, ReferencePluginSession,
)


class NativeGain:
    def __init__(self, process, *, metadata_session=False):
        self.process = process
        self.lines = Queue()
        self.applications = []
        Thread(target=self._receive, daemon=True).start()
        ready = self._reply()
        require(len(ready) == 4 and ready[0] == "ready" and ready[1].isascii() and ready[1].isdecimal(),
                f"invalid readiness reply: {ready}")
        self.native_parameter_id = ready[1]
        self.format, self.plugin_id = ready[2:]
        self.parameter_id = "gain"
        self.catalog_revision = 1
        self._metadata_session = metadata_session
        self._info_notices = 0
        self._parameter_name = "Gain"

    def remap_gain(self, parameter_id="output-gain"):
        """Simulate an adapter remap while keeping the live control attached."""
        self.parameter_id = parameter_id
        self.catalog_revision += 1

    def _receive(self):
        try:
            for line in self.process.stdout:
                if line.startswith("parameter "):
                    self.lines.put(line.split()[1:])
        finally:
            self.lines.put(None)

    def _reply(self):
        try:
            reply = self.lines.get(timeout=10)
        except Empty as error:
            raise RuntimeError("native gain fixture timed out") from error
        if reply is None:
            raise RuntimeError("native gain fixture closed before replying")
        return reply

    def _send(self, text):
        self.process.stdin.write(text + "\n")
        self.process.stdin.flush()
        return self._reply()

    def _refresh_info(self):
        if not self._metadata_session:
            return
        status, count, encoded_name = self._send("parameter-info")
        require(status == "info" and count.isascii() and count.isdecimal(), "invalid native parameter info reply")
        notices = int(count)
        name = bytes.fromhex(encoded_name).decode("utf-8")
        require(name and (notices > self._info_notices or
                          (notices == self._info_notices and name == self._parameter_name)),
                "native metadata changed without a notification")
        self.catalog_revision += notices - self._info_notices
        self._info_notices = notices
        self._parameter_name = name

    def snapshot(self):
        self._refresh_info()
        status, value, sample = self._send("read")
        value = float(value)
        require(status == "value" and float(sample) == audio_gain(value), "native readback differs from audio")
        return {"catalogRevision": self.catalog_revision, "parameters": [
            {"id": self.parameter_id, "name": self._parameter_name, "type": "number", "unit": "percent",
             "description": "Linear gain applied to both audio channels.",
             "semantic": {"id": "gain.linearMultiplier", "source": "adapter"},
             "minimum": 0, "maximum": 100, "writable": True, "value": value,
             "conversion": {"kind": "linear", "nativeMinimum": 0, "nativeMaximum": 1,
                            "nativeUnit": "normalized" if self.format == "vst3" else "ratio"}},
        ]}

    def compare_and_set(self, revision, parameter_id, before, after):
        self._refresh_info()
        if revision != self.catalog_revision:
            return {"status": "catalog-changed"}
        if parameter_id != self.parameter_id:
            return {"status": "unsupported"}
        reply = self._send(f"set {before:.17g} {after:.17g}")
        if reply == ["stale"]:
            return {"status": "stale"}
        if reply == ["invalid"]:
            return {"status": "invalid-value"}
        status, value, sample = reply
        value, sample = float(value), float(sample)
        require(status == "applied" and value == after and sample == audio_gain(value),
                f"unexpected native applied reply: {reply}")
        self.applications.append(value)
        return {"status": "applied", "value": value}

    def capture_state(self):
        status, state = self._send("state")
        require(status == "state", f"native state capture failed: {status}")
        return bytes.fromhex(state)

    def render_pcm(self):
        return self._read_pcm("render-pcm")

    def process_pcm(self, frames_by_channel):
        channels = 2 if self.format == "clap" else 1
        require(len(frames_by_channel) == channels and all(len(frames) == 4 for frames in frames_by_channel),
                "native input must have four samples per channel")
        samples = [value for frames in frames_by_channel for value in frames]
        require(all(map(math.isfinite, samples)), "native input contains a non-finite sample")
        return self._read_pcm(" ".join(["process-pcm", str(channels), *(format(value, ".9g") for value in samples)]))

    def _read_pcm(self, command):
        status, channel_count, frame_count, *values = self._send(command)
        channels = 2 if self.format == "clap" else 1
        require((status, channel_count, frame_count) == ("pcm", str(channels), "4") and len(values) == channels * 4,
                "native PCM block has an unexpected layout")
        # The probe prints round-trip decimal digits for Float32, so round once on input.
        samples = [struct.unpack("<f", struct.pack("<f", float(value)))[0] for value in values]
        require(all(map(math.isfinite, samples)), "native PCM block contains a non-finite sample")
        return [samples[start:start + 4] for start in range(0, len(samples), 4)]

    def restore_state(self, state):
        return self._send(f"restore {state.hex()}") == ["restored"]

    def value_notices(self):
        status, count = self._send("value-notices")
        require(status == "value-notices" and count.isascii() and count.isdecimal(), "invalid CLAP value notice count")
        return int(count)


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def audio_gain(percent):
    return struct.unpack("<f", struct.pack("<f", percent / 100))[0]


def check_live_catalog(host):
    catalog = host.typed_catalog()
    wire = json.dumps(catalog, separators=(",", ":")).encode()
    python = parse_draft_tool_parameter_catalog(wire)
    javascript = subprocess.run(["node", str(HERE / "plugin-parameter-request.mjs"), "--catalog"],
                                input=wire, stdout=subprocess.PIPE, check=True, timeout=10)
    require(json.loads(javascript.stdout) == python == catalog, "catalog decoders disagree on the live native gain")
    return python


def apply_with_concurrent_retries(host, backend, source, conflict, request_id):
    written = Event()
    resume = Event()
    ready = Barrier(3, timeout=10)
    native_write = backend.compare_and_set

    def pause_after_write(*args):
        result = native_write(*args)
        written.set()
        require(resume.wait(timeout=10), "could not finish the first parameter transaction")
        return result

    def resend(wire):
        ready.wait()
        return host.typed_proposal(wire, True, request_id=request_id)

    with patch.object(backend, "compare_and_set", pause_after_write), ThreadPoolExecutor(max_workers=3) as pool:
        first = pool.submit(host.typed_proposal, source, True, request_id=request_id)
        try:
            require(written.wait(timeout=10), "first request never reached the processor")
            same = pool.submit(resend, source)
            changed = pool.submit(resend, conflict)
            ready.wait()
            completed, _ = wait((same, changed), timeout=0.1, return_when=FIRST_COMPLETED)
            require(not completed, "a retry returned before the first receipt could be committed")
        finally:
            resume.set()
        applied = first.result(timeout=10)
        require(same.result(timeout=10) == applied, "concurrent retry missed the first receipt")
        require(changed.result(timeout=10) == {"status": "request-id-conflict"},
                "concurrent delivery reused the request ID with different bytes")
    return applied


def replay(backend, initial, edited):
    authorized = True
    host = ReferenceParameterHost("song-session", "vocal-gain", backend,
                                  lambda access, key: key == backend.parameter_id and (access == "read" or authorized))
    catalog = check_live_catalog(host)
    parameter = catalog["parameters"][0]
    feature = "parameter-edit"
    capabilities = {"revisions": [1], "operations": [
        {"operation": OPERATION, "target": TARGET, "requiredHostFeatures": [feature]},
    ]}
    edit = {
        "projectId": "song-session", "instanceId": "vocal-gain", "parameterId": parameter["id"],
        "baseRevision": 1, "catalogRevision": 1, "before": initial, "after": edited, "unit": "percent",
    }
    initial_state = backend.capture_state()

    def input_bytes(value):
        return json.dumps(value, separators=(",", ":")).encode()

    def python_request(value):
        return encode_draft_tool_proposal_request(capabilities, capabilities, TARGET, {feature}, OPERATION,
                                                  input_bytes(value))

    require(parameter["value"] == initial, f"unexpected initial fixture gain: {parameter['value']}")
    request = subprocess.run(["node", str(HERE / "plugin-parameter-request.mjs")], input=input_bytes(edit),
                             stdout=subprocess.PIPE, check=True, timeout=10).stdout
    require(request == python_request(edit), "JavaScript and Python requests differ")
    require(host.proposal(request)["status"] == "checked" and not backend.applications, "checking wrote to the plug-in")
    wrong_instance = python_request({**edit, "instanceId": "guitar-gain"})
    require(host.proposal(wrong_instance, True)["status"] == "wrong-target" and not backend.applications,
            "another instance's proposal reached the plug-in")
    typed_capabilities = {"revisions": [1], "operations": [
        {"operation": TYPED_OPERATION, "target": TARGET, "requiredHostFeatures": [feature]},
    ]}
    typed_edit = {key: value for key, value in edit.items() if key != "baseRevision"}
    typed_edit["projectRevision"] = edit["baseRevision"]

    def typed_wire(value):
        return encode_draft_tool_proposal_request(typed_capabilities, typed_capabilities, TARGET, {feature},
                                                  TYPED_OPERATION, input_bytes(value))

    typed_request = subprocess.run(["node", str(HERE / "plugin-parameter-request.mjs"), "--typed"],
                                   input=input_bytes(typed_edit), stdout=subprocess.PIPE, check=True, timeout=10).stdout
    require(typed_request == typed_wire(typed_edit), "JavaScript and Python typed requests differ")
    request_id = "confirmed-gain-edit"
    require(host.typed_proposal(typed_request, True, request_id="") == {"status": "invalid-request-id"},
            "an empty request ID reached the native route")
    require(host.typed_proposal(typed_request, request_id=request_id)["status"] == "checked",
            "typed preview was not accepted")
    require(host.typed_proposal(typed_wire({**typed_edit, "parameterId": "undisclosed"}), True)["status"] == "denied",
            "an undisclosed parameter reached the native route")
    require(host.typed_proposal(typed_wire({**typed_edit, "unit": "ratio"}), True)["status"] == "invalid-value",
            "wrong typed unit reached the native route")
    authorized = False
    require(host.proposal(request, True)["status"] == "denied" and not backend.applications,
            "revoked grant reached the plug-in")
    require(host.typed_proposal(typed_request, True)["status"] == "denied" and not backend.applications,
            "revoked typed grant reached the plug-in")
    require(backend.capture_state() == initial_state and backend.snapshot()["parameters"][0]["value"] == initial,
            "a rejected typed proposal changed gain or native state")
    authorized = True
    conflicting = typed_wire({**typed_edit, "after": 50})
    applied = apply_with_concurrent_retries(host, backend, typed_request, conflicting, request_id)
    require(applied == {"status": "applied", "revision": 2, "value": edited}, "confirmed request was not applied")
    require(check_live_catalog(host)["parameters"][0]["value"] == edited,
            "catalog did not report the applied gain")
    edited_state = backend.capture_state()
    require(initial_state != edited_state, "native state did not record the confirmed edit")
    recovered = host.typed_proposal(typed_request, True, request_id=request_id)
    require(recovered == applied and recovered is not applied and backend.applications == [edited],
            "retry after a lost response did not return the original receipt without a second write")
    recovered["value"] = 0
    require(host.typed_proposal(typed_request, True, request_id=request_id) == applied,
            "changing a returned result modified the stored receipt")
    require(host.typed_proposal(conflicting, True, request_id=request_id) == {"status": "request-id-conflict"},
            "reused request ID did not reject changed proposal bytes")
    authorized = False
    for replay_wire in (typed_request, conflicting):
        require(host.typed_proposal(replay_wire, True, request_id=request_id) == {"status": "denied"},
                "revoked write grant exposed a receipt or its conflict status")
    authorized = True
    if backend.format == "clap":
        rounded_edit = {**typed_edit, "projectRevision": applied["revision"], "before": edited, "after": 25.5}
        rounded_request = typed_wire(rounded_edit)
        require(host.typed_proposal(rounded_request)["status"] == "checked",
                "the exposed percent catalog did not accept an in-range value")
        require(host.typed_proposal(rounded_request, True) == {"status": "invalid-value"},
                "CLAP accepted a value it cannot round-trip exactly")
        current = check_live_catalog(host)
        require(current["projectRevision"] == applied["revision"] and current["parameters"][0]["value"] == edited
                and backend.capture_state() == edited_state and backend.applications == [edited],
                "a failed native conversion changed revision, gain, state bytes, or the write log")
    require(host.proposal(request, True)["status"] == "stale", "replayed request was not rejected")
    require(host.typed_proposal(typed_request, True)["status"] == "stale", "replayed typed request was not rejected")
    undone = host.undo(True)
    require(undone == {"status": "applied", "revision": 3, "value": initial}, "Undo failed")
    require(host.undo(True) == {"status": "no-undo"}, "concurrent retry created another Undo entry")
    require(check_live_catalog(host)["parameters"][0]["value"] == initial,
            "catalog did not report restored gain")
    require(backend.applications == [edited, initial], "native write count or ordering differs")
    require(backend.capture_state() == initial_state, "Undo changed the original native state bytes")
    require(host.typed_proposal(typed_request, True, request_id=request_id) == applied
            and host.catalog()["revision"] == 3 and backend.applications == [edited, initial],
            "historical Apply receipt changed the undone project")

    follow_up = python_request({**edit, "baseRevision": 3, "after": 62.5})
    require(host.proposal(follow_up, True) == {"status": "applied", "revision": 4, "value": 62.5},
            "Python follow-up was not applied")
    follow_up_state = backend.capture_state()
    require(backend.compare_and_set(1, parameter["id"], 62.5, 50)["status"] == "applied", "fixture manual edit failed")
    require(backend.compare_and_set(1, parameter["id"], 62.5, initial)["status"] == "stale",
            "native compare-and-set did not report a stale expected value")
    stale_undo = host.undo(True)
    require(stale_undo["status"] == "stale" and host.catalog()["parameters"][0]["value"] == 50,
            "stale Undo changed the manual edit")
    return (typed_request, applied, undone, stale_undo), edited_state, follow_up_state


def check_caller_scopes(backend):
    parameter = backend.parameter_id
    writes = len(backend.applications)
    initial_state = backend.capture_state()
    host = ReferenceParameterHost("song-session", "vocal-gain", backend, lambda access, key: key == parameter)
    sync = ProjectSyncHost("song-session", {"device": ByteSequence.capture(b'{"device":"vocal-gain"}', 4096),
                                          "score": ByteSequence.capture(b'{"title":"Vocal demo"}', 4096)})
    editor = ParameterAttachment(sync, host, "device", lambda access, key: True)
    second = ParameterAttachment(sync, host, "device", lambda access, key: True)
    reader = ParameterAttachment(sync, host, "device", lambda access, key: access == "read")
    capabilities = {"revisions": [1], "operations": [
        {"operation": TYPED_OPERATION, "target": TARGET, "requiredHostFeatures": []},
    ]}

    def submit(attachment, source):
        if attachment is None:
            return host.typed_proposal(source, True, request_id="same-local-id")
        return attachment.proposal(source, True, request_id="same-local-id")

    def proposal(revision, after, before=50):
        fields = {
            "projectId": "song-session", "instanceId": "vocal-gain", "parameterId": parameter,
            "projectRevision": revision, "catalogRevision": 1, "before": before, "after": after, "unit": "percent",
        }
        return encode_draft_tool_proposal_request(capabilities, capabilities, TARGET, set(), TYPED_OPERATION,
                                                  json.dumps(fields, separators=(",", ":")).encode())

    initial = editor.catalog()
    require(initial["parameters"][0]["value"] == 50, "unexpected start of the scoped replay")
    first_source = proposal(1, 25)
    first = submit(editor, first_source)
    require(first == {"status": "applied", "revision": 2, "value": 25}, "first scope could not apply")
    for other in (second, None):
        require(submit(other, first_source) == {"status": "stale"}, "another scope recovered the first receipt")
    require(submit(reader, first_source) == {"status": "denied"}, "a read-only scope acquired an Apply receipt")
    require(host.undo(True) == {"status": "applied", "revision": 3, "value": 50}, "first scoped edit could not be undone")
    second_source = proposal(3, 37.5)
    result = submit(second, second_source)
    require(result == {"status": "applied", "revision": 4, "value": 37.5}, "second scope could not reuse the ID")
    require(submit(editor, first_source) == first and submit(second, second_source) == result,
            "the same request ID shared results across scopes")
    editor.disconnect()
    try:
        sync.read(editor.snapshot.subscription_id, editor.snapshot.project_revision)
    except SdkError as error:
        require(error.diagnostic.code == "SDK.STALE_ARTIFACT", "detached sync view gave an unexpected diagnostic")
    else:
        raise RuntimeError("detached client retained its Project Sync subscription")
    require(editor.catalog() is None and submit(editor, first_source) == {"status": "denied"},
            "detached client could still read a catalog or receipt")
    require(submit(editor, proposal(4, 25, before=37.5)) == {"status": "denied"},
            "detached client could still apply a current proposal")
    renewed = ParameterAttachment(sync, host, "device", lambda access, key: True)
    require(submit(renewed, first_source) == {"status": "stale"}, "new scope recovered a revoked scope's result")
    require(submit(second, second_source) == result, "revoking one scope affected another scope")
    require(sync.read(second.snapshot.subscription_id, 1) == second.snapshot,
            "disconnecting the first client changed the second Project Sync view")
    narrowed = sync.replace_subscription(second.snapshot.subscription_id, "score")
    require(narrowed.view.copy_bytes() == b'{"title":"Vocal demo"}' and second.catalog() is None
            and submit(second, second_source) == {"status": "denied"},
            "replacing a Project Sync subscription left the old parameter scope active")
    sync.close()
    require(renewed.catalog() is None and submit(renewed, first_source) == {"status": "denied"},
            "closing Project Sync left a parameter scope active")
    require(host.undo(True) == {"status": "applied", "revision": 5, "value": 50}
            and backend.capture_state() == initial_state
            and backend.applications[writes:] == [25, 50, 37.5, 50],
            "scoped reads or retries changed the plug-in outside the two edits and their Undos")


@contextmanager
def open_native(paths, *, clap, session="parameter"):
    executable, module = (str(Path(arg).resolve(strict=True)) for arg in paths)
    options = [f"--{session}-session"]
    if not clap:
        options.insert(0, "--fixture")
    with subprocess.Popen([executable, module, *options], text=True, encoding="utf-8",
                          stdin=subprocess.PIPE, stdout=subprocess.PIPE) as process:
        try:
            backend = NativeGain(process, metadata_session=session == "metadata")
            require(backend.format == ("clap" if clap else "vst3"), "fixture reported a different plug-in format")
            yield backend
            process.stdin.write("quit\n")
            process.stdin.flush()
            require(process.wait(timeout=10) == 0, "native gain fixture did not close cleanly")
        finally:
            if process.poll() is None:
                process.kill()


def run_reference(paths, initial, edited, *, clap=False, seed=False):
    with open_native(paths, clap=clap) as backend:
        if seed:
            before = backend.snapshot()["parameters"][0]["value"]
            require(backend.compare_and_set(1, backend.parameter_id, before, initial)["status"] == "applied",
                    "could not seed reference gain")
            backend.applications.clear()
        result, state, follow_up = replay(backend, initial, edited)
        check_caller_scopes(backend)
        return (backend.native_parameter_id, result, NativeState(backend.format, backend.plugin_id, state),
                NativeState(backend.format, backend.plugin_id, follow_up))


def check_confirmed_client(vst_paths, clap_paths):
    with open_native(vst_paths, clap=False) as vst, open_native(clap_paths, clap=True) as clap:
        backends = {"vocal": vst, "bass": clap}
        original = {key: backend.capture_state() for key, backend in backends.items()}
        replay_session = ReferencePluginSession("mix", backends, lambda _: True, lambda *_: True)
        replay_client = ReferenceParameterClient(replay_session, lambda _: True, lambda *_: True, lambda *_: True)
        for target, peer in (("vocal", "bass"), ("bass", "vocal")):
            backend = backends[target]
            write_count = len(backend.applications)

            def observe(value):
                assert backend.snapshot()["parameters"][0]["value"] == value
                assert backends[peer].capture_state() == original[peer]

            replay_immediate_gain(replay_client, target, peer, backend.parameter_id, observe)
            assert backend.capture_state() == original[target]
            assert len(backend.applications) == write_count + 2
        replay_client.close()

        session = ReferencePluginSession("mix", backends, lambda _: True, lambda *_: True)
        publish = Mock(return_value={"score": ByteSequence.capture(b'{"title":"Mix"}', 4096)})
        session.enable_project_sync(publish)
        confirm = Mock()
        writable = set(backends)
        client = ReferenceParameterClient(session, lambda _: True,
                                          lambda key, access, _: access == "read" or key in writable, confirm)
        peer = ReferenceParameterClient(session, lambda _: True, lambda *_: True, confirm)
        reader = ReferenceParameterClient(session, lambda key: key == "vocal",
                                          lambda _key, access, _parameter: access == "read", confirm)
        require([item["instanceId"] for item in client.list_instances()] == ["vocal", "bass"]
                and reader.read_catalog("bass") is None, "the bound client escaped its discovery grant")
        for key, backend in backends.items():
            catalog = client.read_catalog(key)
            proposal = make_typed_request(catalog, 25)
            request_id = "gain-edit"
            require(client.read_change_receipt(key, request_id) == {"status": "not-found"},
                    "an unused request ID recovered a receipt")
            require(client.preview_change(key, proposal) == {"status": "checked"}
                    and backend.capture_state() == original[key], "client preview mutated the device")
            confirm.return_value = False
            require(client.apply_change(key, proposal, request_id=request_id) == {"status": "confirmation-declined"}
                    and client.read_change_receipt(key, request_id) == {"status": "not-found"}
                    and backend.capture_state() == original[key], "declined host prompt reached the processor")
            confirm.return_value = True
            publish.side_effect = OSError("view capture interrupted")
            client.apply_change(key, proposal, request_id=request_id)
            calls = (confirm.call_count, publish.call_count, len(backend.applications))
            receipt = {"status": "applied", "revision": catalog["projectRevision"] + 1, "value": 25}
            require(client.read_change_receipt(key, request_id) == {**receipt, "sync": "pending"}
                    and peer.read_change_receipt(key, request_id) == {"status": "not-found"}
                    and client.apply_change(key, proposal, request_id=request_id) == {**receipt, "sync": "pending"}
                    and client.apply_change(key, make_typed_request(catalog, 50), request_id=request_id) ==
                    {"status": "request-id-conflict"}
                    and calls == (confirm.call_count, publish.call_count, len(backend.applications)),
                    "receipt recovery prompted, wrote, published, or exposed another client's result")
            writable.remove(key)
            require(client.read_change_receipt(key, request_id) == {"status": "denied"},
                    "a revoked write grant retained receipt access")
            writable.add(key)
            publish.side_effect = None
            require(session.flush_project_sync() and client.read_change_receipt(key, request_id) == receipt,
                    "the receipt did not reflect recovered publication")
            require(client.undo_change(key)["status"] == "applied" and backend.capture_state() == original[key],
                    "confirmed client Undo did not restore native bytes")
            require(client.read_change_receipt(key, request_id) == receipt,
                    "Undo erased the historical Apply result")

        proposal = make_typed_request(client.read_catalog("vocal"), 25)
        confirm.reset_mock()
        require(reader.apply_change("vocal", proposal) == {"status": "denied"}
                and reader.apply_change("bass", proposal) == {"status": "denied"},
                "a caller escaped its parameter or instance grant")
        confirm.assert_not_called()
        require(client.apply_change("vocal", proposal)["status"] == "applied", "Undo conflict setup failed")

        def intervene(action, instance_id, details):
            require((action, instance_id, details["before"]) == ("undo", "vocal", 25),
                    "the host reviewed a different Undo")
            other = make_typed_request(session.catalog("bass"), 25)
            require(session.propose("bass", other, confirmed=True)["status"] == "applied", "peer write failed")
            return True

        confirm.side_effect = intervene
        require(client.undo_change("vocal") == {"status": "stale"}
                and client.read_catalog("vocal")["parameters"][0]["value"] == 25,
                "the client applied an Undo after the reviewed revision changed")

        mutable = bytearray(make_typed_request(client.read_catalog("vocal"), 50))
        approved = bytes(mutable)

        def disconnect(action, instance_id, reviewed):
            require((action, instance_id, reviewed) == ("apply", "vocal", approved),
                    "the confirmation did not receive the immutable proposal")
            mutable.clear()
            client.close()
            return True

        confirm.side_effect = disconnect
        require(client.apply_change("vocal", mutable) == {"status": "denied"}
                and client.list_instances() == [] and vst.applications[-1] == 25
                and client.read_change_receipt("vocal", "gain-edit") == {"status": "denied"},
                "a disconnected client still applied the confirmed edit")
        reader.close()
        peer.close()
    print("One host-confirmed client applied and undid both formats; stale Undo and revoked clients were refused.")
    print("Shared immediate gain replay passed on native VST3 and CLAP.")
    print("Scope-bound receipt lookup recovered lost Apply responses without another prompt, write, or sync attempt.")


def check_multi_plugin_session(vst_paths, clap_paths):
    with open_native(vst_paths, clap=False) as first, open_native(clap_paths, clap=True) as second:
        instances = {"device-a": first, "device-b": second}
        visible = {"device-a"}
        writable = {"device-a", "device-b"}
        session = ReferencePluginSession(
            "mix", instances, visible.__contains__,
            lambda key, access, _parameter: access == "read" or key in writable,
        )
        require([row["instanceId"] for row in session.list_instances()] == ["device-a"],
                "instance discovery exposed a hidden device")
        require(session.catalog("device-b") is None and session.propose("device-b", b"") == {"status": "denied"}
                and session.undo("device-b", confirmed=True) == {"status": "denied"},
                "a hidden instance exposed an operation")
        visible.add("device-b")
        discovered = session.list_instances()
        require(discovered == [{"instanceId": key, "plugin": {"format": backend.format, "pluginId": backend.plugin_id}}
                               for key, backend in instances.items()], "catalog discovery changed native identity")
        original_states = {key: backend.capture_state() for key, backend in instances.items()}

        def gain_matches(*, caller_scope=None, instance_id=None):
            matches = []
            for row in session.list_instances(caller_scope=caller_scope):
                key = row["instanceId"]
                if instance_id is not None and key != instance_id:
                    continue
                catalog = session.catalog(key, caller_scope=caller_scope)
                if catalog is None:
                    continue
                matches.extend((catalog, item) for item in catalog["parameters"]
                               if item.get("semantic") == {"id": "gain.linearMultiplier", "source": "adapter"}
                               and item["unit"] == "percent" and item["access"]["write"])
            return matches

        def make_proposal(instance_id, value, *, caller_scope=None):
            matches = gain_matches(caller_scope=caller_scope, instance_id=instance_id)
            if len(matches) != 1:
                return None
            (catalog, parameter), = matches
            require(parameter["description"] == "Linear gain applied to both audio channels."
                    and parameter["unit"] == "percent", "authorized gain metadata did not match the adapter")
            edit = {key: catalog[key] for key in ("projectId", "instanceId", "projectRevision", "catalogRevision")}
            edit.update(parameterId=parameter["id"], before=parameter["value"], after=value, unit=parameter["unit"])
            return subprocess.run(["node", str(HERE / "plugin-parameter-request.mjs"), "--typed"],
                                  input=json.dumps(edit).encode(), stdout=subprocess.PIPE, check=True, timeout=10).stdout

        visible_matches = gain_matches()
        require({catalog["instanceId"] for catalog, _ in visible_matches} == set(instances)
                and make_proposal(None, 25) is None
                and all(backend.capture_state() == original_states[key] for key, backend in instances.items())
                and all(session.catalog(key)["projectRevision"] == 1 for key in instances),
                "ambiguous gain discovery selected a device or changed the project")

        old_second = make_proposal("device-b", 25)
        for key in (row["instanceId"] for row in discovered):
            before = session.catalog(key)
            proposal = make_proposal(key, 25)
            other = next(instance_id for instance_id in instances if instance_id != key)
            require(session.propose(other, proposal, confirmed=True) == {"status": "wrong-target"},
                    "a request addressed to another instance reached the native backend")
            require(session.propose(key, proposal) == {"status": "checked"}
                    and instances[key].capture_state() == original_states[key],
                    "preview modified native state")
            instances[key].catalog_revision += 1
            require(session.propose(key, proposal, confirmed=True, request_id="gain") == {"status": "catalog-changed"}
                    and instances[key].applications == [], "an older catalog revision reached native dispatch")
            instances[key].remap_gain()
            require(session.propose(key, proposal, confirmed=True, request_id="gain") == {"status": "denied"}
                    and session.catalog(key)["projectRevision"] == before["projectRevision"]
                    and session.undo(key, confirmed=True) == {"status": "no-undo"}
                    and instances[key].applications == []
                    and instances[key].capture_state() == original_states[key],
                    "an older catalog proposal affected the remapped native control")
            refreshed = session.catalog(key)
            require(refreshed["catalogRevision"] == before["catalogRevision"] + 2
                    and refreshed["parameters"][0]["id"] == "output-gain", "catalog did not expose the remapped ID")
            proposal = make_proposal(key, 25)
            backend = instances[key]
            native_write = backend.compare_and_set

            def advance_at_dispatch(revision, parameter_id, before_value, after_value):
                backend.catalog_revision += 1
                return native_write(revision, parameter_id, before_value, after_value)

            with patch.object(backend, "compare_and_set", side_effect=advance_at_dispatch) as dispatch:
                require(session.propose(key, proposal, confirmed=True, request_id="gain") == {"status": "catalog-changed"}
                        and dispatch.call_count == 1 and backend.applications == [],
                        "adapter accepted a mapping changed after host validation")
            require(session.catalog(key)["projectRevision"] == before["projectRevision"]
                    and backend.capture_state() == original_states[key]
                    and session.undo(key, confirmed=True) == {"status": "no-undo"},
                    "late catalog change altered the project, device state, or Undo")
            proposal = make_proposal(key, 25)
            applied = session.propose(key, proposal, confirmed=True, request_id="gain")
            require(applied == {"status": "applied", "revision": before["projectRevision"] + 1, "value": 25},
                    "confirmed gain did not reach the selected instance")
            require(session.catalog(key)["parameters"][0]["value"] == 25
                    and session.catalog(other)["projectRevision"] == applied["revision"]
                    and instances[other].capture_state() == original_states[other],
                    "readback changed the other device or omitted the shared project revision")
            writable.remove(key)
            require(session.undo(key, confirmed=True) == {"status": "denied"}
                    and session.catalog(key)["parameters"][0]["value"] == 25,
                    "revoked write access still allowed Undo")
            writable.add(key)
            require(session.undo(key, confirmed=True) == {
                "status": "applied", "revision": applied["revision"] + 1, "value": before["parameters"][0]["value"],
            } and instances[key].capture_state() == original_states[key], "Undo did not restore the original device state")
            require(key == "device-b" or session.propose("device-b", old_second, confirmed=True) == {"status": "stale"},
                    "a shared-project edit failed to invalidate the earlier proposal")
        require(first.applications == [25, 35] and second.applications == [25, 100],
                "native state changed outside confirmed Apply or Undo")

        editor = session.open_client(lambda key: key == "device-a", lambda _key, _access, _parameter: True)
        mixer = session.open_client(lambda _key: True, lambda _key, _access, _parameter: True)
        reader = session.open_client(lambda _key: True, lambda _key, access, _parameter: access == "read")
        require(make_proposal(None, 25, caller_scope=reader) is None
                and make_proposal("device-b", 25, caller_scope=editor) is None,
                "semantic discovery produced a proposal for an unauthorized target")
        require([row["instanceId"] for row in session.list_instances(caller_scope=editor)] == ["device-a"]
                and session.list_instances(caller_scope=mixer) == discovered, "clients did not get distinct directories")
        require(session.catalog("device-b", caller_scope=editor) is None
                and session.propose("device-b", old_second, confirmed=True, caller_scope=editor) == {"status": "denied"},
                "restricted client read or proposed to the hidden CLAP instance")

        first_source = make_proposal("device-a", 25, caller_scope=editor)
        stale_other = make_proposal("device-b", 25, caller_scope=mixer)

        def send(instance, source, scope):
            return session.propose(instance, source, confirmed=True, request_id="same-id", caller_scope=scope)

        require(send("device-a", first_source, reader) == {"status": "denied"}, "read-only client dispatched an edit")
        applied = send("device-a", first_source, editor)
        require(applied == {"status": "applied", "revision": 6, "value": 25}
                and send("device-a", first_source, editor) == applied
                and send("device-a", first_source, mixer) == {"status": "stale"},
                "another client recovered the originating client's receipt")
        require(session.undo("device-a", confirmed=True, caller_scope=mixer) == {"status": "no-undo"},
                "non-owner acquired Undo from another client")
        require(session.catalog("device-b", caller_scope=mixer)["projectRevision"] == 6
                and send("device-b", stale_other, mixer) == {"status": "stale"},
                "clients on different devices did not share a revision")
        mixer_source = make_proposal("device-a", 50, caller_scope=mixer)
        mixed = send("device-a", mixer_source, mixer)
        require(mixed == {"status": "applied", "revision": 7, "value": 50},
                "second client could not reuse the request ID on the same device")
        require(send("device-a", first_source, editor) == applied and send("device-a", mixer_source, mixer) == mixed,
                "clients' replay receipts were not isolated")
        session.close_client(editor)
        require(session.list_instances(caller_scope=editor) == [] and session.catalog("device-a", caller_scope=editor) is None
                and send("device-a", first_source, editor) == {"status": "denied"}
                and session.undo("device-a", confirmed=True, caller_scope=editor) == {"status": "denied"},
                "a disconnected client could still discover, read, recover or Undo")
        require(send("device-a", mixer_source, mixer) == mixed
                and session.catalog("device-a", caller_scope=reader)["parameters"][0]["value"] == 50,
                "disconnecting a client changed another client's receipt or readback")
        require(session.undo("device-a", confirmed=True, caller_scope=mixer) ==
                {"status": "applied", "revision": 8, "value": 25}, "the second client could not Undo its own edit")
        fresh_other = make_proposal("device-b", 25, caller_scope=mixer)
        require(send("device-b", fresh_other, mixer) == {"status": "applied", "revision": 9, "value": 25}
                and session.undo("device-b", confirmed=True, caller_scope=mixer) ==
                {"status": "applied", "revision": 10, "value": 100}
                and second.capture_state() == original_states["device-b"],
                "the still-authorized client could not edit or restore the other format")
        require(first.applications == [25, 35, 25, 50, 25] and second.applications == [25, 100, 25, 100],
                "unexpected native mutation during the multi-client replay")
        check_multi_plugin_attachments(instances)
        for backend in instances.values():
            check_disconnect_during_parameter_capture(backend)

        for key, backend in instances.items():
            before_revision = session.catalog(key)["projectRevision"]
            applied = session.propose(key, make_proposal(key, 62.5), confirmed=True, request_id="before-remap-undo")
            require(applied == {"status": "applied", "revision": before_revision + 1, "value": 62.5},
                    "the edit before the Undo remap did not reach the native backend")
            committed = backend.capture_state()
            writes = list(backend.applications)
            backend.remap_gain("channel-gain")
            require(session.undo(key, confirmed=True) == {"status": "catalog-changed"}
                    and session.catalog(key)["projectRevision"] == applied["revision"]
                    and session.catalog(key)["parameters"][0]["value"] == 62.5
                    and backend.applications == writes and backend.capture_state() == committed,
                    "stale Undo changed the project or wrote through a remapped catalog")
            proposal = make_proposal(key, 12.5)
            fresh = session.propose(key, proposal, confirmed=True, request_id="after-remap-undo")
            require(fresh == {"status": "applied", "revision": before_revision + 2, "value": 12.5}
                    and session.undo(key, confirmed=True) == {
                        "status": "applied", "revision": before_revision + 3, "value": 62.5,
                    }
                    and backend.applications == [*writes, 12.5, 62.5]
                    and backend.capture_state() == committed,
                    "fresh Undo did not restore the exact state before the fresh edit")
    print("VST3 and CLAP rejected stale Undo after a catalog remap and restored the fresh edit's baseline.")
    print("VST3 and CLAP shared one project across scoped clients; discovery, receipts, Undo and disconnect stayed isolated.")


def check_disconnect_during_parameter_capture(backend):
    session = ReferencePluginSession("disconnect-test", {"device": backend}, lambda _key: True,
                                     lambda _key, _access, _parameter: True)
    native_snapshot = backend.snapshot

    def disconnect_on_snapshot(client, index, action):
        remaining = index

        def snapshot():
            nonlocal remaining
            result = native_snapshot()
            remaining -= 1
            if remaining == 0:
                session.close_client(client)
            return result

        backend.snapshot = snapshot
        try:
            result = action()
            require(remaining == 0, "the test did not disconnect during the intended capture")
            return result
        finally:
            del backend.snapshot

    def open_client():
        return session.open_client(lambda _key: True, lambda _key, _access, _parameter: True)

    def request(client):
        catalog = session.catalog("device", caller_scope=client)
        return make_typed_request(catalog, 62.5)

    client = open_client()
    require(disconnect_on_snapshot(client, 1, lambda: session.catalog("device", caller_scope=client)) is None,
            "a disconnected client obtained a catalog read")
    for confirmed, index in ((False, 1), (True, 2)):
        client = open_client()
        source = request(client)
        before = backend.capture_state()
        require(disconnect_on_snapshot(client, index, lambda: session.propose(
            "device", source, confirmed=confirmed, caller_scope=client,
        )) == {"status": "denied"} and backend.capture_state() == before,
                "disconnect failed to stop a preview or write")
        require(session.catalog("device")["projectRevision"] == 1, "a denied edit advanced the project")

    for replay in (True, False):
        client = open_client()
        source = request(client)
        original = backend.capture_state()

        def send():
            return session.propose("device", source, confirmed=True, request_id="receipt", caller_scope=client)

        applied = send()
        after = backend.capture_state()
        require(applied["status"] == "applied", "test setup failed to apply")
        action = send if replay else lambda: session.undo("device", confirmed=True, caller_scope=client)
        require(disconnect_on_snapshot(client, 1, action) == {"status": "denied"}
                and backend.capture_state() == after
                and session.catalog("device")["projectRevision"] == applied["revision"],
                "a disconnected client recovered a receipt or changed the committed state")
        require(session.undo("device", confirmed=True)["status"] == "applied"
                and backend.capture_state() == original, "the trusted host lost its Undo")
    print(f"{backend.format}: disconnect during capture blocked read, preview, Apply, receipt replay and Undo.")


def check_multi_plugin_attachments(instances):
    session = ReferencePluginSession("attached-mix", instances, lambda _key: True,
                                     lambda _key, _access, _parameter: True)
    title = ByteSequence.capture(b'{"title":"Mix"}', 4096)
    captures = []
    capture_unavailable = False

    def views():
        catalogs = {key: session.catalog(key) for key in instances}
        captures.append(catalogs["device-a"]["projectRevision"])
        if capture_unavailable:
            raise OSError("view capture temporarily unavailable")
        gain = {key: catalog["parameters"][0]["value"] for key, catalog in catalogs.items()}
        return {
            "devices": ByteSequence.capture(json.dumps(gain).encode(), 4096),
            "vst3": ByteSequence.capture(json.dumps({"device-a": gain["device-a"]}).encode(), 4096),
            "title": title,
        }

    sync = session.enable_project_sync(views)

    def attach(view, allows_instance):
        return PluginSessionAttachment(sync, session, view, allows_instance, lambda _key, _access, _parameter: True)

    editor = attach("vst3", lambda key: key == "device-a")
    mixer = attach("devices", lambda _key: True)

    def proposal(attachment, key, after):
        return make_typed_request(attachment.catalog(key), after)

    def send(attachment, key, source):
        return attachment.propose(key, source, confirmed=True, request_id="gain")

    def denied(attachment, source):
        return (attachment.list_instances() == [] and attachment.catalog("device-a") is None
                and send(attachment, "device-a", source) == {"status": "denied"}
                and attachment.undo("device-a", confirmed=True) == {"status": "denied"})

    def check_published(receipt, expected):
        revision = receipt["revision"]
        subscription_id = mixer.snapshot.subscription_id
        require(receipt["status"] == "applied" and sync.project_revision == revision,
                "the route returned before publishing the committed revision")
        updated = sync.read(subscription_id, revision)
        require(sync.notice(subscription_id, revision - 1) == {
            "subscriptionId": subscription_id, "projectRevision": revision,
        } and json.loads(updated.view.copy_bytes()) == expected, "attached peer saw the wrong committed gains")

    source = proposal(editor, "device-a", 50)
    require(editor.propose("device-a", source) == {"status": "checked"} and captures == [1],
            "preview built a committed view")
    applied = send(editor, "device-a", source)
    check_published(applied, {"device-a": 50, "device-b": 100})
    editor_view = sync.read(editor.snapshot.subscription_id, applied["revision"])
    require(json.loads(editor_view.view.copy_bytes()) == {"device-a": 50}
            and send(editor, "device-a", source) == applied, "attached editor lost its scoped view or receipt")

    narrow = sync.replace_subscription(editor.snapshot.subscription_id, "title")
    require(narrow.view.copy_bytes() == title.copy_bytes() and denied(editor, source),
            "replacing the subscription exposed the former device operations")
    fresh = attach("vst3", lambda key: key == "device-a")
    require(send(fresh, "device-a", source) == {"status": "stale"}
            and fresh.undo("device-a", confirmed=True) == {"status": "no-undo"},
            "a new attachment inherited the retired client's receipt or Undo")
    fresh.disconnect()
    require(denied(fresh, source), "disconnect left the reconnect handle active")
    editor.disconnect()
    require(sync.read(narrow.subscription_id, 2) == narrow, "retiring the former handle removed the new scope")
    require(sync.notice(mixer.snapshot.subscription_id, 2) is None and captures == [1, 2],
            "a replay, rejected request or lifecycle change published an edit")

    other_source = proposal(mixer, "device-b", 25)
    capture_unavailable = True
    other_receipt = send(mixer, "device-b", other_source)
    require(other_receipt == {"status": "applied", "revision": 3, "value": 25, "sync": "pending"}
            and sync.project_revision == 2 and session.catalog("device-b")["parameters"][0]["value"] == 25,
            "failed publication hid the live commit or changed the published view")
    uncommitted = proposal(mixer, "device-a", 25)
    require(send(mixer, "device-b", other_source) == other_receipt
            and send(mixer, "device-b", proposal(mixer, "device-b", 50)) == {"status": "request-id-conflict"}
            and send(mixer, "device-a", uncommitted) == {"status": "sync-pending", "revision": 3}
            and send(editor, "device-a", source) == {"status": "denied"}
            and mixer.undo("device-b", confirmed=True) == {"status": "sync-pending", "revision": 3}
            and captures == [1, 2, 3],
            "further edits or retries overwrote the unpublished revision")
    capture_unavailable = False
    require(session.flush_project_sync(), "the host could not recover the pending view")
    recovered = send(mixer, "device-b", other_source)
    require(recovered == {"status": "applied", "revision": 3, "value": 25},
            "receipt replay did not recover the already published edit")
    check_published(recovered, {"device-a": 50, "device-b": 25})
    check_published(mixer.undo("device-b", confirmed=True), {"device-a": 50, "device-b": 100})
    require(captures == [1, 2, 3, 3, 4], "publication replay captured an extra view")
    sync.close()
    require(denied(mixer, source) and send(mixer, "device-b", other_source) == {"status": "denied"},
            "closing Project Sync retained a route or historical receipt")
    require(instances["device-a"].applications[-2:] == [25, 50]
            and instances["device-b"].applications[-2:] == [25, 100],
            "attachment lifecycle mutated native state outside Apply or Undo")
    print("Multi-device Apply and Undo published once; failed capture recovered without a second native write.")


def check_reopen(paths, state, expected, wrong_format=None, *, clap=False):
    with open_native(paths, clap=clap) as backend:
        require((backend.format, backend.plugin_id) == (state.format, state.plugin_id),
                "loaded plug-in identity differs from saved state binding")
        fresh = backend.snapshot()["parameters"][0]["value"]
        require(fresh == (100 if clap else 35) and fresh != expected, "reopened instance is not fresh")
        saved = state.data
        require(backend.restore_state(saved), "native state could not be restored")
        require(backend.snapshot()["parameters"][0]["value"] == expected, "restored gain differs from saved gain")
        require(backend.capture_state() == saved, "recaptured state bytes differ")
        rejected = [saved[:-1], saved + b"\x00", bytes([saved[0] ^ 1]) + saved[1:]]
        if wrong_format is not None:
            rejected.append(wrong_format)
        for invalid in rejected:
            require(not backend.restore_state(invalid), "invalid or foreign native state was accepted")
            require(backend.snapshot()["parameters"][0]["value"] == expected and backend.capture_state() == saved,
                    "rejected state changed gain, audio or captured bytes")
    return hashlib.sha256(saved).hexdigest()


def check_package_edit(package_path, package, replacement, clap_state):
    original = inspect_edition_ostfp(package, LIMITS)
    before = original.original.identify()

    def edit(source, expected, state, plugin_id=replacement.plugin_id):
        return replace_ostfp_plugin_state(source, expected, LIMITS, "vst3", "vst3-gain", "vst3", plugin_id, state)

    staged = edit(package, before, replacement.data)
    shared = with_shared_vst3_state(package)
    shared_id = inspect_edition_ostfp(shared, LIMITS).original.identify()
    for args, reason in (
        ((staged.copy_bytes(), before, replacement.data), "SDK.STALE_ARTIFACT"),
        ((package, before, replacement.data, "different-class"), "SDK.INVALID_ARGUMENT"),
        ((shared, shared_id, replacement.data), "SDK.UNSUPPORTED_FORMAT"),
    ):
        try:
            edit(*args)
        except SdkError as error:
            require(error.diagnostic.code == reason, f"unexpected state write error: {error.diagnostic.code}")
        else:
            raise RuntimeError(f"state write should fail with {reason}")
    require(edit(staged.copy_bytes(), staged.identify(), replacement.data).copy_bytes() == staged.copy_bytes(),
            "unchanged plug-in state rewrote the archive")
    different_size = replacement.data + b"\x00"
    require(read_states(edit(package, before, different_size).copy_bytes())[0].data == different_size,
            "opaque state with a different length did not round-trip")
    directory = package_path.parent
    native_state = directory / "changed-state.bin"
    output = directory / "javascript-edited.ostfp"
    shared_path = directory / "shared.ostfp"
    native_state.write_bytes(replacement.data)
    shared_path.write_bytes(shared)
    javascript = subprocess.run(["node", str(HERE / "read-native-state-package.mjs"), str(package_path),
                                 str(native_state), str(output), str(shared_path)], stdout=subprocess.PIPE, check=True, timeout=10)
    require(json.loads(javascript.stdout) == [replacement.receipt(), clap_state.receipt()],
            "JS readback did not find the updated device and untouched state")
    require(output.read_bytes() == staged.copy_bytes(), "JavaScript and Python staged different package bytes")
    updated = inspect_edition_ostfp(output.read_bytes(), LIMITS)
    require(updated.member_paths == original.member_paths, "member order differs after replacement")
    mutable = {"manifest.json", "production.json", "assets/vst3-state.bin"}
    for path in original.member_paths:
        if path not in mutable:
            require(updated.read_member(path).copy_bytes() == original.read_member(path).copy_bytes(),
                    f"unrelated member changed: {path}")
    require(updated.resolve_resource("production.json", "productionAsset", "reference-audio").copy_bytes() ==
            original.read_member(SOURCE_WAV).copy_bytes(), "unrelated audio binding changed")
    return read_states(output.read_bytes())


def native_catalog_proposal(catalog):
    parameter, = catalog["parameters"]
    edit = {key: catalog[key] for key in ("projectId", "instanceId", "projectRevision", "catalogRevision")}
    edit.update(parameterId=parameter["id"], before=parameter["value"], after=50, unit=parameter["unit"])
    return subprocess.run(["node", str(HERE / "plugin-parameter-request.mjs"), "--typed"],
                          input=json.dumps(edit).encode(), stdout=subprocess.PIPE, check=True, timeout=10).stdout


def check_clap_value_rescan(paths):
    with open_native(paths, clap=True) as backend:
        host = ReferenceParameterHost("rescan", "gain", backend, lambda _access, _key: True)
        initial = check_live_catalog(host)
        original = backend.capture_state()
        initial_gain = initial["parameters"][0]["value"]
        require(initial_gain != 25 and backend.compare_and_set(1, backend.parameter_id, initial_gain, 25)["status"] == "applied",
                "could not prepare an external gain state")
        replacement = backend.capture_state()
        require(backend.value_notices() == 0 and backend.restore_state(original) and backend.value_notices() == 1,
                "successful state recall did not deliver one value notification")

        older = native_catalog_proposal(check_live_catalog(host))
        require(host.typed_proposal(older) == {"status": "checked"}, "proposal did not preview before recall")
        require(not backend.restore_state(b"invalid") and backend.value_notices() == 1
                and backend.capture_state() == original, "invalid state recall emitted a notice or changed the device")
        require(backend.restore_state(replacement) and backend.value_notices() == 2,
                "external state recall did not report the new value")
        current = check_live_catalog(host)
        require(current["projectRevision"] == initial["projectRevision"]
                and current["catalogRevision"] == initial["catalogRevision"]
                and current["parameters"][0]["value"] == 25, "value-only recall changed a revision or missed the new value")
        require(host.typed_proposal(older, True) == {"status": "stale"} and backend.applications == [25]
                and backend.capture_state() == replacement, "stale proposal wrote after a real CLAP value notice")
        require(host.typed_proposal(native_catalog_proposal(current), True) == {"status": "applied", "revision": 2, "value": 50}
                and host.undo(True) == {"status": "applied", "revision": 3, "value": 25}
                and backend.capture_state() == replacement and backend.value_notices() == 2,
                "fresh Apply and Undo failed to preserve the external state and notification count")
    print("Real CLAP value rescans refreshed the authorized gain; stale edit rejected and Undo restored the recalled bytes.")


def check_metadata_rescan(paths, *, clap):
    with open_native(paths, clap=clap, session="metadata") as backend:
        host = ReferenceParameterHost("metadata", "gain", backend, lambda _access, _key: True)
        initial = check_live_catalog(host)
        parameter, = initial["parameters"]
        saved = backend.capture_state()
        require(parameter["name"] == "Gain" and (not clap or backend.value_notices() == 0), "unexpected initial metadata")
        older = native_catalog_proposal(initial)
        require(host.typed_proposal(older) == {"status": "checked"}, "proposal did not preview before metadata recall")
        require(not backend.restore_state(b"invalid") and check_live_catalog(host) == initial
                and (not clap or backend.value_notices() == 0), "invalid recall changed metadata or emitted a callback")
        require(backend.restore_state(saved) and (not clap or backend.value_notices() == 1),
                "could not recall state or receive the CLAP value notice")
        expected = {**initial, "catalogRevision": initial["catalogRevision"] + 1,
                    "parameters": [{**parameter, "name": "Recalled gain"}]}
        require(check_live_catalog(host) == expected and backend.capture_state() == saved,
                "metadata notification did not publish exactly one catalog revision and the new display name")
        require(host.typed_proposal(older, True) == {"status": "catalog-changed"} and not backend.applications,
                "older catalog reached the native write")
        require(backend.restore_state(saved) and (not clap or backend.value_notices() == 2)
                and check_live_catalog(host) == expected, "recall without a title change advanced the catalog revision")
        require(host.typed_proposal(native_catalog_proposal(expected), True) == {"status": "applied", "revision": 2, "value": 50}
                and host.undo(True) == {"status": "applied", "revision": 3, "value": parameter["value"]}
                and backend.capture_state() == saved, "fresh proposal or Undo failed after the metadata change")
    print(f"Native {'CLAP' if clap else 'VST3'} metadata callback changed the name and catalog revision; Apply and Undo passed.")


def check_multi_metadata_rescan(vst_paths, clap_paths):
    for changed, peer in (("vst3", "clap"), ("clap", "vst3")):
        with open_native(vst_paths, clap=False, session="metadata") as vst, \
                open_native(clap_paths, clap=True, session="metadata") as clap:
            by_format = {"vst3": vst, "clap": clap}
            devices = {key: by_format[key] for key in (changed, peer)}
            session = ReferencePluginSession("mix-metadata", devices, lambda _key: True,
                                             lambda _key, _access, _parameter: True)
            client = session.open_client(lambda key: key == peer, lambda _key, _access, _parameter: True)
            catalogs = {key: session.catalog(key) for key in devices}
            sync = session.enable_project_sync(lambda: {
                "devices": ByteSequence.capture(b'{"devices":["vst3","clap"]}', 4096),
                "title": ByteSequence.capture(b'{"title":"Metadata mix"}', 4096),
            })
            observer = PluginSessionAttachment(sync, session, "devices", lambda _key: True,
                                               lambda _key, _access, _parameter: True)
            peer_observer = PluginSessionAttachment(sync, session, "devices", lambda key: key == peer,
                                                    lambda _key, _access, _parameter: True)
            blind = PluginSessionAttachment(sync, session, "devices", lambda _key: True,
                                            lambda _key, _access, _parameter: False)
            retiring = PluginSessionAttachment(sync, session, "devices", lambda _key: True,
                                               lambda _key, _access, _parameter: True)
            quiet = {"status": "active", "updated": [], "removed": []}
            baseline = observer.poll_catalog_changes()
            require(baseline == {**quiet, "updated": list(catalogs.values())}
                    and peer_observer.poll_catalog_changes() == {**quiet, "updated": [catalogs[peer]]}
                    and retiring.poll_catalog_changes() == baseline
                    and blind.poll_catalog_changes() == quiet, "initial poll did not honor read and instance grants")
            baseline["updated"][0]["parameters"].clear()
            require(observer.poll_catalog_changes() == quiet, "client mutated the stored poll baseline")
            states = {key: backend.capture_state() for key, backend in devices.items()}
            proposals = {key: native_catalog_proposal(catalog) for key, catalog in catalogs.items()}
            require(session.propose(changed, proposals[changed]) == {"status": "checked"}
                    and session.propose(peer, proposals[peer], caller_scope=client) == {"status": "checked"},
                    "proposals did not preview before the title update")
            require(devices[changed].restore_state(states[changed]), "could not recall state for the title callback")

            refreshed = session.catalog(changed)
            expected = {**catalogs[changed], "catalogRevision": catalogs[changed]["catalogRevision"] + 1,
                        "parameters": [{**catalogs[changed]["parameters"][0], "name": "Recalled gain"}]}
            with patch.object(devices[changed], "snapshot", wraps=devices[changed].snapshot) as captured, \
                    patch.object(devices[peer], "snapshot", side_effect=OSError("device temporarily unavailable")):
                require(observer.poll_catalog_changes() == {"status": "unavailable"} and captured.call_count == 1,
                        "partial capture returned data or did not read the changed device before failing")
            require(observer.poll_catalog_changes() == {**quiet, "updated": [expected]}
                    and observer.poll_catalog_changes() == quiet and peer_observer.poll_catalog_changes() == quiet
                    and blind.poll_catalog_changes() == quiet
                    and sync.notice(observer.snapshot.subscription_id, 1) is None,
                    "a title callback leaked through a grant, repeated, or published a project edit")
            peer_snapshot = devices[peer].snapshot

            def narrow_during_read():
                narrow = sync.replace_subscription(retiring.snapshot.subscription_id, "title")
                require(narrow.view.copy_bytes() == b'{"title":"Metadata mix"}', "wrong view after narrowing")
                if changed == "clap":
                    raise OSError("device unavailable after narrowing")
                return peer_snapshot()

            with patch.object(devices[changed], "snapshot", wraps=devices[changed].snapshot) as captured, \
                    patch.object(devices[peer], "snapshot", side_effect=narrow_during_read):
                require(retiring.poll_catalog_changes() == {"status": "closed"} and captured.call_count == 1,
                        "narrowing during the second read exposed the first device's update")
            require(retiring.poll_catalog_changes() == {"status": "closed"}
                    and observer.poll_catalog_changes() == quiet, "retired scope retained data or disturbed its peer")
            visible = set(devices)
            reconnected = PluginSessionAttachment(sync, session, "devices", visible.__contains__,
                                                  lambda _key, _access, _parameter: True)
            latest = {**catalogs, changed: expected}
            require(reconnected.poll_catalog_changes() == {**quiet, "updated": list(latest.values())},
                    "reconnect did not start from the current authorized catalogs")
            visible.remove(changed)
            require(reconnected.poll_catalog_changes() == {**quiet, "removed": [changed]}
                    and reconnected.poll_catalog_changes() == quiet, "visibility loss leaked or retained catalog data")
            reconnected.disconnect()
            require(reconnected.poll_catalog_changes() == {"status": "closed"}, "disconnect retained catalog polling")
            require(refreshed == expected and session.catalog(peer, caller_scope=client) == catalogs[peer]
                    and session.catalog(changed, caller_scope=client) is None,
                    "title callback changed the peer catalog, project revision, or access scope")
            require(session.propose(changed, proposals[changed], confirmed=True) == {"status": "catalog-changed"}
                    and not any(backend.applications for backend in devices.values())
                    and all(backend.capture_state() == states[key] for key, backend in devices.items()),
                    "rejecting the changed device's old catalog modified native state")

            applied = session.propose(peer, proposals[peer], confirmed=True, caller_scope=client, request_id="peer-edit")
            require(applied == {"status": "applied", "revision": 2, "value": 50}
                    and devices[peer].applications == [50] and not devices[changed].applications
                    and devices[changed].capture_state() == states[changed],
                    "the unaffected device could not apply its original proposal independently")
            require(peer_observer.poll_catalog_changes() == {**quiet, "updated": [session.catalog(peer)]}
                    and blind.poll_catalog_changes() == quiet, "a confirmed change did not refresh only the readable value")
            require(session.propose(changed, native_catalog_proposal(refreshed), confirmed=True) == {"status": "stale"},
                    "a committed peer edit did not invalidate the shared project revision")
            require(session.undo(peer, confirmed=True, caller_scope=client) == {
                "status": "applied", "revision": 3, "value": catalogs[peer]["parameters"][0]["value"],
            } and all(backend.capture_state() == states[key] for key, backend in devices.items())
                and session.catalog(changed)["catalogRevision"] == expected["catalogRevision"]
                and session.catalog(peer)["catalogRevision"] == catalogs[peer]["catalogRevision"],
                "Undo did not restore state while preserving the independent catalogs")
    print("VST3 and CLAP title callbacks updated authorized catalog polls independently of project edits.")


def main():
    if len(sys.argv) == 6 and sys.argv[1] == "--multi-metadata-rescan":
        check_multi_metadata_rescan(sys.argv[2:4], sys.argv[4:6])
        return
    if len(sys.argv) == 4 and sys.argv[1] in ("--clap-metadata-rescan", "--vst3-metadata-rescan"):
        check_metadata_rescan(sys.argv[2:4], clap=sys.argv[1] == "--clap-metadata-rescan")
        return
    if len(sys.argv) == 4 and sys.argv[1] == "--clap-value-rescan":
        check_clap_value_rescan(sys.argv[2:4])
        return
    if len(sys.argv) == 3:
        paths = sys.argv[1:3]
        _, _, state, _ = run_reference(paths, 35, 25.5)
        with TemporaryDirectory(prefix="ostf-native-gain-") as directory:
            saved_file = Path(directory) / "gain.vst3-state"
            saved_file.write_bytes(state.data)
            digest = check_reopen(paths, NativeState(state.format, state.plugin_id, saved_file.read_bytes()), 25.5)
        print(f"VST3 applied 25.5%, survived a fresh instance, and recaptured state SHA-256 {digest}.")
        return
    if (len(sys.argv) not in (6, 9) or sys.argv[3] != "--clap"
            or (len(sys.argv) == 9 and sys.argv[6] != "--vst3-sync")):
        raise SystemExit("Usage: check_native_parameter.py LOADER VST3_MODULE "
                         "[--clap HOST CLAP_MODULE [--vst3-sync PROBE SYNC_MODULE]]\n"
                         "       check_native_parameter.py --clap-value-rescan HOST CLAP_MODULE\n"
                         "       check_native_parameter.py --clap-metadata-rescan HOST CLAP_MODULE\n"
                         "       check_native_parameter.py --vst3-metadata-rescan LOADER VST3_MODULE\n"
                         "       check_native_parameter.py --multi-metadata-rescan LOADER VST3_MODULE HOST CLAP_MODULE")
    vst_paths, clap_paths = sys.argv[1:3], sys.argv[4:6]
    native_sync = tuple(str(Path(path).resolve(strict=True)) for path in sys.argv[7:9])
    vst_id, vst, vst_state, replacement = run_reference(vst_paths, 37.5, 25, seed=True)
    clap_id, clap, clap_state, changed_clap = run_reference(clap_paths, 37.5, 25, clap=True, seed=True)
    require(vst == clap, "VST3 and CLAP requests or receipts differ")
    check_confirmed_client(vst_paths, clap_paths)
    check_multi_plugin_session(vst_paths, clap_paths)
    print(f"VST3 (native ID {vst_id}) and CLAP (native ID {clap_id}) matched requests and receipts.")
    print("Audio gain: 37.5 -> 25 -> 37.5; stale Undo preserved 50 in both.")
    print("Both formats serialized simultaneous Apply retries and recovered the receipt, including after Undo.")
    print("Two caller scopes applied the same local request ID independently. A revoked scope lost access.")
    print("Project Sync detach, subscription replacement and close revoked the attached parameter routes.")
    print("CLAP rejected 25.5% without changing its 25% gain, revision, bytes, or pending Undo.")
    with TemporaryDirectory(prefix="ostf-native-gain-") as directory:
        package_path = Path(directory) / "native-gain-state.ostfp"
        package_path.write_bytes(build_package((vst_state, clap_state)))
        package = package_path.read_bytes()
        loaded = read_states(package)
        require(loaded == (vst_state, clap_state), "OSTFP state bindings did not recover original bytes")
        javascript = subprocess.run(["node", str(HERE / "read-native-state-package.mjs"), str(package_path)],
                                    stdout=subprocess.PIPE, check=True, timeout=10)
        require(json.loads(javascript.stdout) == [state.receipt() for state in loaded],
                "JavaScript and Python disagree on reopened state identity")
        check_rejections(package)
        vst_digest = check_reopen(vst_paths, loaded[0], 25, loaded[1].data)
        clap_digest = check_reopen(clap_paths, loaded[1], 25, loaded[0].data, clap=True)
        updated_vst, untouched_clap = check_package_edit(package_path, package, replacement, clap_state)
        check_reopen(vst_paths, updated_vst, 62.5, untouched_clap.data)
        check_reopen(clap_paths, untouched_clap, 25, updated_vst.data, clap=True)
        snapshots = []
        for mode in ("rollback", "wal"):
            checkpoint_dir = package_path.parent / mode
            checkpoint_dir.mkdir()
            snapshots.append(check_checkpoint(checkpoint_dir, package, replacement, changed_clap, clap_state,
                                              wal=mode == "wal"))
        require(snapshots[0] == snapshots[1], "SQLite journal modes reopened different bytes")
        undone, winning, sync_stages = snapshots[1]
        undone_vst, undone_clap = read_states(undone)
        winning_vst, winning_clap = read_states(winning)
        require((undone_vst, undone_clap) == loaded, "persistent Undo restored different device states")
        require((winning_vst, winning_clap) == (replacement, clap_state), "later checkpoint lost a device edit")
        check_reopen(vst_paths, undone_vst, 25, undone_clap.data)
        check_reopen(clap_paths, undone_clap, 25, undone_vst.data, clap=True)
        check_reopen(vst_paths, winning_vst, 62.5, winning_clap.data)
        check_reopen(clap_paths, winning_clap, 25, winning_vst.data, clap=True)
        trace = check_parameter_sync(package_path.parent, sync_stages,
                                     [(vst_state, 25), (clap_state, 25), (replacement, 62.5), (changed_clap, 62.5)],
                                     native_sync)
    print("OSTFP device bindings reopened in JavaScript and Python; invalid bindings and digests were rejected.")
    print(f"Fresh instances restored 25% and rejected each other's state. VST3 {len(vst_state.data)} bytes {vst_digest}.")
    print(f"CLAP {len(clap_state.data)} bytes {clap_digest}.")
    print("Both SDKs staged identical replacement ZIPs. VST3 reopened at 62.5%, CLAP at 25%; Score and WAV were unchanged.")
    print("Both SDKs agreed on live VST3 and CLAP gain catalogs before Apply, after Apply and after Undo.")
    print("SQLite rollback journal and WAL reopened identical ZIPs. Undo restored revision 3; later saves preserved revision 6.")
    print(f"Both Project Sync hosts matched {len(trace)} stages, including grant narrowing and late-delivery rejection.")
    if native_sync:
        print("Both projection sets passed the VST3 Project Sync ABI replay with two live Tool instances.")


if __name__ == "__main__":
    main()
