# SPDX-License-Identifier: MIT
"""Replay the scoped OSTF MPE fixture in a separately supplied FluidSynth library."""

import argparse
from contextlib import contextmanager, nullcontext
import ctypes as c
from hashlib import sha256
from importlib import import_module
from io import BytesIO
import json
from math import isfinite, sin, tau
import os
from pathlib import Path
import platform
from struct import pack
from zipfile import ZipFile, ZipInfo

from ostf_sdk import inspect_edition_ostfp, preflight_edition_ostfp, read_core_source_frame_positions

planner = import_module("check-mpe-adoption")
RATE = 48000
STRETCH = 1024
FRAMES = 10240


def chunk(tag, data):
    return tag + pack("<I", len(data)) + data + b"\0" * (len(data) % 2)


def test_soundfont(*, bank=0, program=0):
    """One looping sine preset with Channel Pressure mapped to attenuation."""
    length = 2400
    pcm = [round(12000 * sin(tau * 440 * frame / RATE)) for frame in range(length)]
    info = chunk(b"ifil", pack("<HH", 2, 4)) + chunk(b"isng", b"EMU8000\0") + chunk(b"INAM", b"OSTF sine\0")
    preset = pack("<20sHHHIII", b"Sine", program, bank, 0, 0, 0, 0)
    end_preset = pack("<20sHHHIII", b"EOP", 0, 0, 1, 0, 0, 0)
    generators = [(34, -12000), (38, -12000), (54, 1), (53, 0)]
    sample = pack("<20sIIIIIBbHH", b"A4", 0, length, 600, 1800, RATE, 69, 0, 0, 1)
    end_sample = pack("<20sIIIIIBbHH", b"EOS", length, length, length, length, RATE, 0, 0, 0, 1)
    tables = (
        (b"phdr", preset + end_preset),
        (b"pbag", pack("<4H", 0, 0, 1, 0)),
        (b"pmod", bytes(10)),
        (b"pgen", pack("<4H", 41, 0, 0, 0)),
        (b"inst", pack("<20sH20sH", b"Sine", 0, b"EOI", 1)),
        (b"ibag", pack("<4H", 0, 0, len(generators), 1)),
        (b"imod", pack("<HHhHH", 13, 48, 240, 0, 0) + bytes(10)),
        (b"igen", b"".join(pack("<Hh", *item) for item in generators) + bytes(4)),
        (b"shdr", sample + end_sample),
    )
    return chunk(b"RIFF", b"sfbk" + chunk(b"LIST", b"INFO" + info)
                 + chunk(b"LIST", b"sdta" + chunk(b"smpl", pack(f"<{length}h", *pcm) + bytes(92)))
                 + chunk(b"LIST", b"pdta" + b"".join(chunk(tag, payload) for tag, payload in tables)))


class FluidSynth:
    def __init__(self, library):
        dependencies = os.add_dll_directory(str(library.parent)) if os.name == "nt" else nullcontext()
        with dependencies:
            self.lib = c.CDLL(str(library))
        ptr, integer = c.c_void_p, c.c_int
        signatures = {
            "fluid_version_str": (c.c_char_p,),
            "new_fluid_settings": (ptr,),
            "delete_fluid_settings": (None, ptr),
            "fluid_settings_setnum": (integer, ptr, c.c_char_p, c.c_double),
            "fluid_settings_setint": (integer, ptr, c.c_char_p, integer),
            "new_fluid_synth": (ptr, ptr),
            "delete_fluid_synth": (None, ptr),
            "fluid_synth_sfload": (integer, ptr, c.c_char_p, integer),
            "fluid_synth_program_select": (integer, ptr, integer, integer, integer, integer),
            "fluid_synth_cc": (integer, ptr, integer, integer, integer),
            "fluid_synth_channel_pressure": (integer, ptr, integer, integer),
            "fluid_synth_noteon": (integer, ptr, integer, integer, integer),
            "fluid_synth_noteoff": (integer, ptr, integer, integer),
            "fluid_synth_write_float": (integer, ptr, integer, ptr, integer, integer, ptr, integer, integer),
        }
        for name, (result, *arguments) in signatures.items():
            function = getattr(self.lib, name)
            function.restype = result
            function.argtypes = arguments

    def call(self, name, *args):
        result = getattr(self.lib, name)(*args)
        if result < 0:
            raise RuntimeError(f"{name} refused the fixture.")
        return result

    @contextmanager
    def open(self, soundfont, bank=0, program=0):
        settings = self.lib.new_fluid_settings()
        if not settings:
            raise RuntimeError("FluidSynth settings allocation failed.")
        try:
            self.call("fluid_settings_setnum", settings, b"synth.sample-rate", RATE)
            for setting in (b"synth.reverb.active", b"synth.chorus.active", b"synth.min-note-length"):
                self.call("fluid_settings_setint", settings, setting, 0)
            synth = self.lib.new_fluid_synth(settings)
            if not synth:
                raise RuntimeError("FluidSynth creation failed.")
            try:
                font = self.call("fluid_synth_sfload", synth, str(soundfont).encode("utf-8"), 0)
                for channel, pan in ((1, 0), (2, 127)):
                    self.call("fluid_synth_program_select", synth, channel, font, bank, program)
                    self.call("fluid_synth_cc", synth, channel, 10, pan)
                yield synth
            finally:
                self.lib.delete_fluid_synth(synth)
        finally:
            self.lib.delete_fluid_settings(settings)

    def render(self, soundfont, trace, *, bank=0, program=0):
        left, right = (c.c_float * FRAMES)(), (c.c_float * FRAMES)()
        with self.open(soundfont, bank, program) as synth:
            previous = 0
            for frame, message in [*trace, (FRAMES, ())]:
                if frame > previous:
                    self.call("fluid_synth_write_float", synth, frame - previous, left, previous, 1, right, previous, 1)
                previous = frame
                if not message:
                    continue
                status, *data = message
                operation = {8: "noteoff", 9: "noteon", 11: "cc", 13: "channel_pressure"}[status >> 4]
                self.call(f"fluid_synth_{operation}", synth, status & 15, *(data[:1] if operation == "noteoff" else data))
        return left[:], right[:]


def peak(values):
    if not all(map(isfinite, values)):
        raise AssertionError("Non-finite PCM.")
    return max(map(abs, values))


def authorize_soundfont(archive, soundfont):
    asset_id = "mpe-external-soundfont"
    project = inspect_edition_ostfp(archive, planner.LIMITS)
    manifest = json.loads(project.read_member("manifest.json").copy_bytes())
    manifest["externalAssets"] = [{
        "id": asset_id, "uri": "https://example.invalid/mpe-external.sf2", "purpose": "instrumentSoundFont",
        "authorizationRequired": True, "onMissing": "fail", "sha256": sha256(soundfont).hexdigest(),
    }]
    output = BytesIO()
    with ZipFile(output, "w") as package:
        for path in project.member_paths:
            entry = ZipInfo(path)
            entry.create_system = 0
            package.writestr(entry, json.dumps(manifest, ensure_ascii=False).encode("utf-8")
                             if path == "manifest.json" else project.read_member(path).copy_bytes())
    source = output.getvalue()
    missing = preflight_edition_ostfp(source, planner.LIMITS)
    wrong = preflight_edition_ostfp(source, planner.LIMITS, external_assets={asset_id: b"wrong SoundFont"})
    for refusal, code in ((missing, "SDK.UNRESOLVED_RESOURCE"), (wrong, "SDK.STALE_ARTIFACT")):
        finding, = refusal["findings"]
        if refusal["operations"]["read"]["status"] != "blocked" or (finding["targetId"], finding["code"]) != (asset_id, code):
            raise AssertionError("OSTFP preflight did not reject a missing or mismatched SoundFont.")
    reopened = inspect_edition_ostfp(source, planner.LIMITS, external_assets={asset_id: soundfont})
    if (reopened.original.copy_bytes() != source or reopened.member_paths != project.member_paths or
            reopened.score.original.copy_bytes() != project.score.original.copy_bytes() or
            reopened.unresolved_external_asset_ids):
        raise AssertionError("Authorizing the external SoundFont changed the score, archive or member inventory.")
    return source, {"assetId": asset_id, "inputArchiveSha256": sha256(archive).hexdigest(),
                    "declaredSha256": manifest["externalAssets"][0]["sha256"],
                    "missing": missing["findings"][0], "mismatch": wrong["findings"][0]}


def check(synth, score, soundfont, rows):
    ticks = sorted({5, *(row[0] for row in rows)})
    positions = read_core_source_frame_positions(score, ticks, RATE, len(score), 2000)
    frames = {pos.source_tick: pos.sample_frame * STRETCH for pos in positions}
    trace = [(frames[tick], raw) for tick, _, _, raw in rows]
    left, right = synth.render(soundfont, trace)
    unpressed = [(frame, raw) for (frame, raw), row in zip(trace, rows) if row[2] != "pressure"]
    plain_left, plain_right = synth.render(soundfont, unpressed)
    pressure_frame, reuse_frame = frames[3], frames[4]
    if left[:pressure_frame] != plain_left[:pressure_frame] or right != plain_right:
        raise AssertionError("Channel Pressure affected the wrong channel or an earlier frame.")
    interval = slice(pressure_frame + 128, reuse_frame)
    pressed_peak, plain_peak = peak(left[interval]), peak(plain_left[interval])
    if not 0 < pressed_peak < plain_peak * 0.8 or not peak(right[interval]) > 0:
        raise AssertionError("Channel Pressure did not attenuate just the first note.")
    fresh = [(frame, raw) for (frame, raw), row in zip(trace, rows) if row[1] != "first-a"]
    fresh_left, _ = synth.render(soundfont, fresh)
    # The SoundFont envelopes have release tails. Compare once the first
    # note's tail has ended, using the same second member in both runs.
    settled = reuse_frame + 768
    reuse_error = peak([a - b for a, b in zip(left[settled:], fresh_left[settled:])])
    if reuse_error > 1e-7 or peak(fresh_left[settled:frames[8]]) <= 0:
        raise AssertionError(f"The reused member did not match a fresh third note (peak error {reuse_error}).")
    if peak(right[reuse_frame:frames[5]]) <= 0 or peak(right[frames[6] + 768:]) > 1e-7:
        raise AssertionError("The second channel did not keep its own release.")
    without_clear = [(frame, raw) for (frame, raw), row in zip(trace, rows)
                     if (row[1], row[2]) != ("third-a", "initial-pressure")]
    stale_left, stale_right = synth.render(soundfont, without_clear)
    if stale_right != right or peak(stale_left[settled:frames[6]]) >= peak(left[settled:frames[6]]) * 0.8:
        raise AssertionError("The stale pressure control did not affect only the reused member.")
    reset_frame = frames[5]
    reset_trace = [(frame, raw) for frame, raw in trace if frame < reset_frame]
    reset_trace += [(reset_frame, [0xb1, 120, 0]), (reset_frame, [0xb2, 120, 0])]
    reset_left, reset_right = synth.render(soundfont, reset_trace)
    if (reset_left[:reset_frame] != left[:reset_frame] or reset_right[:reset_frame] != right[:reset_frame]
            or peak(reset_left[reset_frame:]) > 1e-7 or peak(reset_right[reset_frame:]) > 1e-7):
        raise AssertionError("All Sound Off did not silence both active voices at the reset frame.")
    return {"sourceTickFrames": frames, "pressedPeak": pressed_peak, "unpressedPeak": plain_peak,
            "reusedVoicePeakError": reuse_error, "releaseGuardFrames": 768, "unaddressedChannelExact": True,
            "stalePressureControl": True, "resetFrame": reset_frame,
            "resetSilent": True, "pcmSha256": sha256(pack(f"<{FRAMES * 2}f", *left, *right)).hexdigest()}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("plan", type=Path)
    parser.add_argument("library", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--require-external-soundfont", action="store_true",
                        help="Authorize the generated SoundFont through a required OSTFP external asset declaration")
    args = parser.parse_args()
    archive, score, result = planner.read_replay_plan(args.plan)
    library = args.library.resolve(strict=True)
    args.output.mkdir()
    font = args.output.resolve() / "test.sf2"
    font.write_bytes(test_soundfont())
    external = None
    if args.require_external_soundfont:
        archive, external = authorize_soundfont(archive, font.read_bytes())
        (args.output / "external-soundfont.ostfp").write_bytes(archive)
    synth = FluidSynth(library)
    report = {
        "sdkVersion": planner.SDK_VERSION,
        "receiverVersion": synth.lib.fluid_version_str().decode("ascii"),
        "os": platform.system(), "architecture": platform.machine(),
        "receiverSha256": sha256(library.read_bytes()).hexdigest(),
        "soundfontSha256": sha256(font.read_bytes()).hexdigest(),
        "scoreSha256": result["scoreSha256"], "archiveSha256": sha256(archive).hexdigest(),
        "sampleRate": RATE, "frames": FRAMES, "stretch": STRETCH,
        **check(synth, score, font, result["messages"]),
        **({"externalSoundFont": external} if external is not None else {}),
    }
    encoded = json.dumps(report, indent=2) + "\n"
    (args.output / "report.json").write_text(encoded, encoding="utf-8")
    print(encoded, end="")


if __name__ == "__main__":
    main()
