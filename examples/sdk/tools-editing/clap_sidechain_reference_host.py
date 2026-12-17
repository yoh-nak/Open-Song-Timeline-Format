# SPDX-License-Identifier: MIT
"""Stdio client for the native CLAP sidechain reference host."""

from contextlib import contextmanager
from math import isclose
from queue import Empty, Queue
import subprocess
from threading import Thread

from ostf_sdk import OstfpNativeSidechainPort

from native_plugin_state_package import NativeState


class SidechainBackend:
    format = "clap"
    catalog_revision = 1
    controls = {"threshold": (0, "dBFS", 256), "ratio": (1, ":1", 64)}

    def __init__(self, process):
        self.process = process
        self.lines = Queue()
        Thread(target=self._receive, daemon=True).start()
        status, self.plugin_id = self._reply()
        assert status == "ready"
        self.metadata = {}
        for control, (native_id, unit, _) in self.controls.items():
            status, identifier, minimum, maximum, name = self._reply()
            assert status == "info" and int(identifier) == native_id
            self.metadata[control] = {"id": control, "name": bytes.fromhex(name).decode("utf-8"),
                                      "type": "number", "unit": unit, "writable": True,
                                      "minimum": float(minimum), "maximum": float(maximum)}
        status, port_id, channels = self._reply()
        assert status == "detector" and int(channels) == 1
        self.detector_id = f"clap-port.{int(port_id)}"
        self.detector_channels = int(channels)

    def detector_port(self, device_id):
        return OstfpNativeSidechainPort(device_id, "clap", self.plugin_id, self.detector_id, self.detector_channels)

    def _receive(self):
        try:
            for line in self.process.stdout:
                self.lines.put(line.split())
        finally:
            self.lines.put(None)

    def _reply(self):
        try:
            reply = self.lines.get(timeout=10)
        except Empty as error:
            raise RuntimeError("sidechain reference host timed out") from error
        if reply is None:
            raise RuntimeError("sidechain reference host closed before replying")
        return reply

    def _send(self, command):
        print(command, file=self.process.stdin, flush=True)
        return self._reply()

    def snapshot(self):
        status, *values = self._send("read")
        assert status == "values"
        return {"catalogRevision": self.catalog_revision, "parameters": [
            {**definition, "value": float(value)}
            for definition, value in zip(self.metadata.values(), values, strict=True)
        ]}

    def compare_and_set(self, revision, parameter_id, before, after):
        if revision != self.catalog_revision:
            return {"status": "catalog-changed"}
        native_id, _, steps = self.controls[parameter_id]
        if not (float(after) * steps).is_integer():
            return {"status": "invalid-value"}
        reply = self._send(f"set {native_id} {before:.17g} {after:.17g}")
        if reply == ["stale"]:
            return {"status": "stale"}
        status, value = reply
        if status != "value" or float(value) != after:
            raise RuntimeError(f"CLAP did not accept exact fixture value {after}: {reply}")
        return {"status": "applied", "value": float(value)}

    def check_pcm(self, attenuation_db, key=1):
        assert self._send("render 0") == ["pcm", "0.5", "-0.25"]
        status, left, right = self._send(f"render {key:.17g}")
        gain = 10 ** (-attenuation_db / 20)
        assert status == "pcm" and isclose(float(left), 0.5 * gain, rel_tol=1e-7)
        assert isclose(float(right), -0.25 * gain, rel_tol=1e-7)

    def render_blocks(self, blocks, *, curves=None, reset=True):
        if reset and self._send("reset") != ["reset"]:
            raise RuntimeError("The CLAP reference host did not acknowledge the processor reset.")
        pcm = []
        sequence = ((block, None) for block in blocks) if curves is None else zip(blocks, curves, strict=True)
        for frames, curve in sequence:
            values = " ".join(f"{sample:.17g}" for frame in frames for sample in frame)
            if curve is None:
                request = f"render-block {len(frames)} {values}"
            else:
                events = " ".join(f"{offset} {threshold:.17g} {ratio:.17g}" for offset, threshold, ratio in curve)
                request = f"render-curve {len(frames)} {values} {len(curve)} {events}"
            status, *output = self._send(request)
            assert status == "pcm" and len(output) == len(frames) * 2
            samples = iter(map(float, output))
            pcm.extend(zip(samples, samples, strict=True))
        return pcm

    def capture_state(self):
        status, data = self._send("state")
        assert status == "state"
        return NativeState(self.format, self.plugin_id, bytes.fromhex(data))

    def restore_state(self, state):
        if (state.format, state.plugin_id) != (self.format, self.plugin_id):
            raise RuntimeError("The supplied state targets a different CLAP plug-in.")
        if self._send(f"restore {state.data.hex()}") != ["restored"]:
            raise RuntimeError("The CLAP reference host refused the supplied state.")


@contextmanager
def open_sidechain(command):
    with subprocess.Popen(command, stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True, encoding="utf-8") as process:
        try:
            yield SidechainBackend(process)
            print("quit", file=process.stdin, flush=True)
            assert process.wait(timeout=10) == 0
        finally:
            if process.poll() is None:
                process.kill()
