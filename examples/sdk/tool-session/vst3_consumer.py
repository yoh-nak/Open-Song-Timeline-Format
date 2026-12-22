# SPDX-License-Identifier: MIT
"""Run the same independent acceptance against an instantiated Mac VST3 Tool."""
import json
import math
import select
import struct
import time
from dataclasses import replace
from pathlib import Path
import subprocess
import sys
import unittest

import consumer
from instrument import InstrumentHost
from session import EDIT, LISTEN, Session


class NativeTool:
    def __init__(self, test):
        self.host = subprocess.Popen(command, stdin=subprocess.PIPE, stdout=subprocess.PIPE)
        test.addCleanup(self.close)
        self.description = self.read()

    def read(self):
        line = self.host.stdout.readline(65538)
        if not line.endswith(b"\n") or len(line) > 65537:
            raise ValueError("missing or oversized VST3 response")
        return line[:-1]

    def describe(self):
        return self.description

    def propose(self, wire):
        if b"\n" in wire or len(wire) > 65536:
            raise ValueError("expected compact Tools request")
        self.host.stdin.write(wire + b"\n")
        self.host.stdin.flush()
        return self.read()

    def close(self):
        try:
            self.host.stdin.write(b"quit\n")
            self.host.stdin.close()
            if self.host.wait(timeout=10):
                raise RuntimeError("VST3 termination failed")
        finally:
            if self.host.poll() is None:
                self.host.kill()
                self.host.wait()
            self.host.stdout.close()


class NativeAcceptance(consumer.Acceptance):
    def setUp(self):
        super().setUp()
        self.tool = NativeTool(self)
        self.session = Session(self.host, self.tool)

    def test_core_audio_pull(self):
        # The Generic Output unit runs even when the Mac has no default device.
        for rate in (44100, 48000, 96000):
            with self.subTest(rate=rate):
                self.compare_callback(rate, "--pull")

    def test_default_output(self):
        self.compare_callback(48000, "--play" if play else "--device-check")

    def test_pull_stop(self):
        for rate in (44100, 48000, 96000):
            with self.subTest(rate=rate):
                self.compare_callback(rate, "--pull-stop")

    def test_device_stop(self):
        self.compare_callback(48000, "--play-control" if play_stop else "--device-control")

    def test_device_disconnect(self):
        self.compare_callback(48000, "--device-control", disconnect=True)

    def test_chain_generic(self):
        for rate in (44100, 48000, 96000):
            with self.subTest(rate=rate):
                self.check_chain(rate, "--pull-chain")

    def test_chain_output(self):
        self.check_chain(48000, "--play-chain" if play_chain else "--device-chain")

    def check_chain(self, rate, mode):
        # Stop once in the first note and once in the second. The last range finishes.
        plans = [(240, 720, 4097), (0, 960, rate // 2 + 147), (0, 480, -1)]
        request = [str(len(plans))]
        expected = []
        for start, end, cut in plans:
            host = InstrumentHost("melody", instrument_command, rate)
            self.addCleanup(host.close)
            host.scope = replace(consumer.TRACK, start=start, end=end)
            original = host.snapshot()
            session = Session(host, self.tool)
            self.addCleanup(session.disconnect)
            session.apply(session.prepare(LISTEN, host.scope))
            events = list(host.pending)
            frames = events[-1][0] + host.tail + 32
            request.append(f"{cut} {frames} {len(events)}")
            request.extend("%d %d %d %d" % event for event in events)
            rendered = host.render(frames if cut < 0 else cut, 257)
            session.stop()
            if cut > 0:
                self.assertTrue(any(host.release[:host.tail]))
                rendered.extend(host.release[:host.tail + 32])
            self.assertTrue(any(rendered) and not any(rendered[-32:]))
            expected.extend(rendered)
            self.assertEqual(original, host.snapshot())
            self.assertFalse(host.history)
        result = subprocess.run([*instrument_command[:-1], mode, str(rate)],
                                input=("\n".join(request) + "\n").encode(),
                                stdout=subprocess.PIPE, check=True, timeout=25)
        if mode == "--device-chain" and result.stdout == b"unavailable\n":
            self.skipTest("no Core Audio default output device")
        self.assertTrue(result.stdout == struct.pack(f"<{len(expected)}f", *expected) * 2,
                        "continuous output differs from three independently rendered ranges")

    def test_invalid_chain(self):
        plan = b"1024 2\n0 1 60 90\n500 1 60 0\n"
        for request in (b"9\n", b"2\n513 " + plan, b"2\n100 " + plan + b"10 " + plan,
                        b"2\n100 " + plan + b"-1 1024 2\n0 1 60 90\n500 2 60 0\n"):
            result = subprocess.run([*instrument_command[:-1], "--pull-chain", "48000"],
                                    input=request, stdout=subprocess.PIPE, timeout=10)
            self.assertEqual(result.returncode, 4)
            self.assertEqual(result.stdout, b"")

    def test_replay_generic(self):
        for rate in (44100, 48000, 96000):
            with self.subTest(rate=rate):
                self.compare_callback(rate, "--pull-replay")

    def test_replay_default(self):
        self.compare_callback(48000, "--device-replay")

    def controlled_output(self, command_line, request, disconnect, followup=b""):
        with subprocess.Popen(command_line, stdin=subprocess.PIPE, stdout=subprocess.PIPE) as device:
            try:
                device.stdin.write(request)
                device.stdin.flush()
                self.assertTrue(select.select([device.stdout], [], [], 15)[0], "no playback handshake")
                ready = device.stdout.readline(64)
                if ready == b"unavailable\n" and command_line[-2] in ("--device-control", "--device-replay"):
                    self.skipTest("no Core Audio default output device")
                self.assertEqual(ready, b"playing\n")
                time.sleep(0.08)
                pcm, _ = device.communicate(b"" if disconnect else b"S" + followup, timeout=30)
                self.assertEqual(device.returncode, 0)
                return pcm
            finally:
                if device.poll() is None:
                    device.kill()

    def compare_callback(self, rate, mode, disconnect=False):
        host = InstrumentHost("melody", instrument_command, rate)
        self.addCleanup(host.close)
        host.scope = replace(consumer.TRACK, start=240, end=720)
        score = json.loads(consumer.ORIGINAL)
        score["timeline"]["tempoChanges"] = [dict(at=0, bpm=120), dict(at=360, bpm=60)]
        host.now = replace(host.now, score=json.dumps(score).encode())
        original = host.snapshot()
        session = Session(host, self.tool)
        self.addCleanup(session.disconnect)
        session.apply(session.prepare(LISTEN, host.scope))
        events = list(host.pending)
        frames = events[-1][0] + host.tail + 32
        request = f"{frames} {len(events)}\n" + "".join("%d %d %d %d\n" % e for e in events)
        command_line = [*instrument_command[:-1], mode, str(rate)]
        replay = mode.endswith("-replay")
        followup = b""
        if replay:
            # A fresh instance is the independent oracle for the changed selection.
            fresh = InstrumentHost("melody", instrument_command, rate)
            self.addCleanup(fresh.close)
            fresh.now = original
            fresh.scope = replace(host.scope, start=0, end=480)
            reference = Session(fresh, self.tool)
            self.addCleanup(reference.disconnect)
            reference.apply(reference.prepare(LISTEN, fresh.scope))
            second = list(fresh.pending)
            self.assertNotEqual(events, second)
            length = second[-1][0] + fresh.tail + 32
            followup = (f"{length} {len(second)}\n" + "".join("%d %d %d %d\n" % e for e in second)).encode()
            clean = fresh.render(length, 257)
            reference.stop()
            self.assertTrue(any(clean) and not any(clean[-32:]))
        if mode.endswith("-control") or mode == "--device-replay":
            pcm = self.controlled_output(command_line, request.encode("ascii"), disconnect, followup)
        else:
            pcm = subprocess.run(command_line, input=request.encode("ascii") + followup,
                                 stdout=subprocess.PIPE, check=True, timeout=25).stdout
            if mode == "--device-check" and pcm == b"unavailable\n":
                self.skipTest("no Core Audio default output device")
        if mode.endswith("-control") or mode == "--pull-stop" or replay:
            position, pcm = pcm.split(b"\n", 1)
            at = int(position)
            if mode in ("--pull-stop", "--pull-replay"):
                self.assertEqual(at, 5 * 769)
            self.assertTrue(0 < at < events[1][0])
            expected = host.render(at, 257)
            session.stop()
            self.assertTrue(any(host.release[:host.tail]))
            self.assertFalse(any(host.release[host.tail:]))
            if replay:
                frames = at + host.tail + 32
                expected.extend(host.release[:host.tail + 32])
                pcm, restarted = pcm[:frames * 8], pcm[frames * 8:]
                self.assertTrue(restarted == struct.pack(f"<{length}f", *clean) * 2,
                                "restarted processor differs from a fresh VST3 instance")
            else:
                expected.extend(host.release)
                expected.extend([0.0] * (frames - len(expected)))
        else:
            expected = host.render(frames, 257)
            session.stop()
        self.assertTrue(any(expected) and not any(expected[-32:]))
        self.assertEqual(len(pcm), frames * 8)
        self.assertTrue(pcm == struct.pack(f"<{frames}f", *expected) * 2,
                        "Core Audio callback PCM differs from offline VST3")
        self.assertEqual(original, host.snapshot())
        self.assertFalse(host.history)

    def test_invalid_output_plan(self):
        for request in (b"1024 129\n", b"1024 2\n0 1 60 90\n100 2 60 0\n",
                        b"1024 2\n0 1 60 90\n1000 1 60 0\n"):
            result = subprocess.run([*instrument_command[:-1], "--pull", "48000"], input=request,
                                    stdout=subprocess.PIPE, timeout=10)
            self.assertEqual(result.returncode, 4)
            self.assertEqual(result.stdout, b"")

    def test_tempo_map_audio(self):
        # Ticks 240..480 last 1/8 + 1/4 s, 480..720 last 1/6 + 1/8 s.
        # A fractional pre-roll must not change rounding inside the selection.
        score = json.loads(consumer.ORIGINAL)
        score["timeline"]["tempoChanges"] = [
            dict(at=t, bpm=b) for t, b in [(0, 123.5), (240, 120), (360, 60), (480, 90), (600, 120)]]
        for rate, split, end in ((44100, 16538, 29400), (48000, 18000, 32000), (96000, 36000, 64000)):
            with self.subTest(rate=rate):
                host = InstrumentHost("melody", instrument_command, rate)
                self.addCleanup(host.close)
                host.scope = replace(consumer.TRACK, start=240, end=720)
                host.now = replace(host.now, score=json.dumps(score).encode())
                base = host.snapshot()
                session = Session(host, self.tool)
                self.addCleanup(session.disconnect)
                plan = session.prepare(LISTEN, host.scope)
                session.apply(plan)
                self.assertEqual([e[0] for e in host.pending], [0, split, split, end])
                audio = host.render(end + host.tail + 32, 257)
                session.stop()
                self.assertTrue(any(audio[end:end+host.tail]))
                self.assertFalse(any(audio[end+host.tail:]))

                # Drive the processor directly at the independent frame boundaries.
                reference = []
                for length, events in ((split, [(0, 1, 64, 90)]),
                                       (end-split, [(0, 1, 64, 0), (0, 2, 71, 84)]),
                                       (host.tail+32, [(0, 2, 71, 0)])):
                    while length:
                        size = min(512, length)
                        reference.extend(host.block(size, events))
                        length -= size
                        events = []
                self.assertTrue(audio == reference, "tempo-mapped PCM differs from direct frame input")
                session.apply(plan)
                self.assertTrue(any(host.render(split)))
                session.stop()
                self.assertTrue(any(host.release[:host.tail]))
                self.assertFalse(any(host.release[host.tail:]))
                self.assertFalse(any(host.block(512, [])))
                self.assertEqual(host.snapshot(), base)
                self.assertFalse(host.history)
                print(f"{rate} Hz: direct PCM matched {len(audio)} frames, switch {split}, end {end}, "
                      f"stop tail {host.tail}", flush=True)

    def test_track_audio(self):
        host = InstrumentHost("melody", instrument_command)
        self.addCleanup(host.close)
        host.scope = replace(consumer.TRACK, start=240, end=720)
        base = host.snapshot()
        session = Session(host, self.tool)
        self.addCleanup(session.disconnect)
        plan = session.prepare(LISTEN, host.scope)
        session.apply(plan)
        pcm = host.render(24512)
        session.stop()
        self.assertTrue(all(math.isfinite(x) for x in pcm))
        self.assertTrue(any(pcm[:100]))
        self.assertTrue(any(pcm[24000:24480]))
        self.assertFalse(any(pcm[24480:]))
        for midi, start in ((64, 0), (71, 12000)):
            body = pcm[start+1000:start+11000]
            crossings = [i for i in range(1, len(body)) if body[i-1] <= 0 < body[i]]
            self.assertGreater(len(crossings), 50)
            hz = 48000 * (len(crossings)-1) / (crossings[-1]-crossings[0])
            self.assertAlmostEqual(hz, 440 * 2 ** ((midi-69)/12), delta=.15)
            print(f"VST3 audition MIDI {midi} at {start} frames: {hz:.3f} Hz", flush=True)
        session.apply(plan)
        self.assertEqual(host.render(24512, 480), pcm)
        session.stop()
        self.assertEqual(host.snapshot(), base)
        self.assertFalse(host.history)

    def test_stop_before_second_note(self):
        host = InstrumentHost("melody", instrument_command)
        self.addCleanup(host.close)
        host.scope = consumer.TRACK
        session = Session(host, self.tool)
        self.assertNotIn(LISTEN, session.available(replace(host.scope, track="other")))
        session.apply(session.prepare(LISTEN, host.scope))
        with self.assertRaises(ValueError):
            host.output(host.voice, "other", [])
        self.assertTrue(any(host.render(4097)))
        session.disconnect()
        self.assertTrue(any(host.release[:480]))
        self.assertFalse(any(host.release[480:]))
        self.assertFalse(host.pending or host.active)
        for _ in range(90):
            self.assertFalse(any(host.block(512, [])))
        self.assertEqual(host.snapshot().score, consumer.ORIGINAL)
        self.assertFalse(host.history)

    def test_native_refusal(self):
        context = dict(trackId="melody", revision=7, startTick=0, endTick=961)
        request = dict(operation=LISTEN, target="track-tick-range", revision=1, input=context)
        for change in (dict(revision=True), dict(target="other"), dict(operation=EDIT),
                       dict(input=dict(context, startTick=960)), dict(input=dict(context, endTick=False))):
            self.assertEqual(self.tool.propose(json.dumps(dict(request, **change)).encode()), b"declined")
        proposal = json.loads(self.tool.propose(json.dumps(request).encode()))
        self.assertEqual([note["duration"] for note in proposal["notes"]], [480, 481])


if __name__ == "__main__":
    root = Path(sys.argv[1]).resolve()
    play_chain = sys.argv[2:] == ["--play-chain"]
    play_stop = sys.argv[2:] == ["--play-stop"]
    play = sys.argv[2:] == ["--play"]
    prefix = ["arch", "-x86_64"] if sys.argv[2:] == ["--intel"] else []
    command = [*prefix, root / "ostf_mac_host", root / "plugins/ToolsGain.vst3", "--midi-session"]
    instrument_command = [*prefix, root / "ostf_mac_host", root / "plugins/NoteInstrument.vst3", "--audition"]
    selected = ["NativeAcceptance.test_default_output"] if play else []
    if play_chain:
        selected = ["NativeAcceptance.test_chain_output"]
    if play_stop:
        selected = ["NativeAcceptance.test_device_stop"]
    unittest.main(argv=sys.argv[:1] + selected, verbosity=2)
