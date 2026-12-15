# SPDX-License-Identifier: MIT
"""Verify the two-port selector in REAPER at two observed WASAPI block sizes."""

from argparse import ArgumentParser
from base64 import b64decode
from importlib import import_module
import json
from pathlib import Path, PureWindowsPath
import re
from struct import pack

from ostf_sdk import SDK_VERSION, SdkError

active = import_module("check-frozen-transit-active-switch")
routes, seek, audio = active.routes, active.seek, active.audio
STAGES = ("before", "after")
PARTITIONS = (("128", 144), ("1024", 1024))
REAPER_PROJECT_LIMIT = 262_144
REAPER_VST3_CLASS = "E309C04994154378915904AA932DE192"
VST3_MODULE = "portable_dsp_vst3_source_selector.vst3"
VST3_NAME = "VST3: Portable DSP Source Selector (OSTF contributors)"


def check_vst3_slot(mixer, fixture_state):
    match = re.search(
        r'(?m)^\s+<VST "' + re.escape(VST3_NAME) + r'" ' + re.escape(VST3_MODULE)
        + r' 0 "" \d+\{' + REAPER_VST3_CLASS + r'\} ""\n'
        + r'\s+([A-Za-z0-9+/=]+)\n\s+([A-Za-z0-9+/=]+)\n\s+([A-Za-z0-9+/=]+)\n\s+>$',
        mixer,
    )
    # These sections are REAPER's saved VST3 component and controller records.
    expected = pack("<II", len(fixture_state), 1) + fixture_state
    expected += pack("<II", len(fixture_state), 0) + fixture_state
    if (not match or b64decode(match[2], validate=True) != expected
            or re.findall(r"(?m)^\s+BYPASS ([^\r\n]+)", mixer) != ["0 0 0"]
            or len(re.findall(r"(?m)^\s+<(?:VST|CLAP) ", mixer)) != 1):
        raise ValueError("The saved VST3 class, selector state or active slot differs.")


def check_rpp(path, state, selected, selector_format="clap"):
    data = routes.read(path, REAPER_PROJECT_LIMIT)
    text = data.decode("utf-8").replace("\r\n", "\n")
    header, mixer, retained, instrument = re.split(r"(?m)^  <TRACK \{[^\n]+\}$", text)
    specs = [
        (header, seek.TAP, b"PDSG\x01\0\0\0" + pack("<f", 1)),
        (instrument, active.native.INSTRUMENT, state),
    ]
    fixture_state = b"PDSS\x01\0\0\0" + pack("<f", 0 if selected else 1)
    if selector_format == "vst3":
        check_vst3_slot(mixer, fixture_state)
    else:
        specs.append((mixer, active.SELECTOR, fixture_state))
    for chunk, plugin, expected in specs:
        match = re.search(r'<CLAP "[^"\n]*" ' + re.escape(plugin.removeprefix("clap:")) + r' "[^"\n]*"\s+CFG [^\n]*\n'
                          r'(?:\s*<OUT_PINS\n\s*>\n)?\s*<STATE\s+([A-Za-z0-9+/=\s]+?)\s*>', chunk)
        if (len(re.findall(r"(?m)^\s+<CLAP ", chunk)) != 1 or not match
                or b64decode("".join(match[1].split()), validate=True) != expected
                or re.findall(r"(?m)^\s+BYPASS ([^\r\n]+)", chunk) != ["0 0 0"]):
            raise ValueError("The saved CLAP state or active slot differs from the accepted fixture.")
    if ("\n    NCHAN 4" not in mixer or "\n    MAINSEND 1 0" not in mixer
            or any("\n    MAINSEND 0 0" not in track for track in (retained, instrument))
            or re.findall(r"(?m)^    AUXRECV ([^\r\n]+)", mixer) !=
            ["1 0 1 0 0 0 0 0 0 -1:U 31 -1 ''", "2 0 1 0 0 0 0 0 2 -1:U 31 -1 ''"]):
        raise ValueError("The two stereo inputs must reach separate pin pairs with no direct source output.")
    references = re.findall(r'(?m)^\s+FILE "([^"\r\n]+)"', retained)
    if len(references) != active.CLIPS or any(PureWindowsPath(name).name != "lead.wav" for name in references):
        raise ValueError("The saved retained slices do not point to the reviewed WAV.")
    return routes.digest(data)


def verify(evidence, pin, capture, selector_format="clap"):
    _, _, waves, _ = seek.approved_inputs(evidence, pin)
    state = active.native.approved_fixture_state(evidence)
    samples = audio.samples(audio.read_capture(waves[0]))[active.OFFSET * 2:(active.OFFSET + active.SLICE) * 2]
    results = {}
    for configured, expected_partition in PARTITIONS:
        directory = capture / configured
        version, mode, rate, observed = routes.read(directory / "audio.tsv", 1024).decode().strip().split("\t")
        if mode != "WASAPI" or int(rate) != audio.RATE or int(observed) != expected_partition:
            raise ValueError("The capture does not report the expected device partition.")
        if routes.read(directory / "lead.wav", audio.MAX_WAV_BYTES) != waves[0]:
            raise ValueError("The retained WAV differs from the reviewed input.")
        report = routes.read(directory / "selection.tsv", 1024).decode().strip().split("\t")
        pre_seek, target, requested, returned = map(int, report[:4])
        if len(report) != 5 or b64decode(report[4], validate=True) != state:
            raise ValueError("The pre-switch instrument state does not match the reviewed bytes.")
        projects = {stage: check_rpp(directory / f"{stage}.rpp", state, stage == "after", selector_format)
                    for stage in STAGES}
        result = active.compare(directory, samples, selector_format)
        entry, = result["nativeEntryFrames"]
        left, right = result["seek"]
        trace_name = "mix" if selector_format == "vst3" else "source-select"
        playing, _, _ = seek.playing_capture(directory, trace_name)
        _, trace = seek.playing_trace(directory, trace_name)
        timing = trace["callbackTiming"]["blocks"]
        if (any(len(samples) != 2 * expected_partition for _, samples in playing)
                or not pre_seek <= left < right == target or not 49152 <= requested <= returned <= entry < active.END):
            raise ValueError("The switch blocks do not match the reported partition or transport request.")
        results[configured] = {"hostVersion": version, "observedBlockFrames": expected_partition,
                               "requestedSwitchFrame": requested, "projectSha256": projects,
                               **result}
        if selector_format == "vst3":
            name, module = routes.read(directory / "scanner.tsv", 4096).decode().strip().split("\t")
            if name != VST3_NAME or PureWindowsPath(module).name != VST3_MODULE:
                raise ValueError("The host inventory did not report the expected VST3 module.")
            restored = directory / "restored"
            selected, persisted = routes.read(restored / "restored.tsv", 1024).decode().strip().split("\t")
            if (selected != "0" or b64decode(persisted, validate=True) != state
                    or routes.read(restored / "audio.tsv", 1024) != routes.read(directory / "audio.tsv", 1024)
                    or routes.read(restored / "lead.wav", audio.MAX_WAV_BYTES) != waves[0]):
                raise ValueError("The reopened project did not report the saved source and device partition.")
            checked = active.compare(restored, samples, selector_format, restored=True)
            if len(checked["nativeEntryFrames"]) != 1:
                raise ValueError("The reopened project did not play the saved native source.")
            projects["restored"] = check_rpp(restored / "restored.rpp", state, True, selector_format)
            results[configured]["restored"] = checked
        else:
            results[configured]["maxSelectorCallbackNs"] = max(elapsed for _, elapsed, _ in timing)
            results[configured]["selectorCallbacksOverBlockDuration"] = sum(
                elapsed * audio.RATE > frames * 1_000_000_000 for frames, elapsed, _ in timing)
    return {"sdkVersion": SDK_VERSION, "scope": f"reaper-active-{selector_format}-source-selection-two-device-partitions",
            "sourceSuiteSha256": pin, "sampleRateHz": audio.RATE, "runs": results}


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("evidence", type=Path)
    parser.add_argument("capture", type=Path)
    parser.add_argument("--suite-sha256", required=True)
    parser.add_argument("--selector-format", choices=("clap", "vst3"), default="clap")
    args = parser.parse_args()
    try:
        print(json.dumps(verify(args.evidence, args.suite_sha256, args.capture, args.selector_format), indent=2))
    except (EOFError, KeyError, OSError, TypeError, ValueError, SdkError) as error:
        parser.exit(1, f"Could not replay the REAPER {args.selector_format} switch: {error}\n")


if __name__ == "__main__":
    main()
