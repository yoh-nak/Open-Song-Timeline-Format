"""Run the CLAP sidechain distribution checks with the same steps on all hosts."""

from argparse import ArgumentParser
from io import BytesIO
import json
from pathlib import Path
from shutil import copytree
import subprocess
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile

from check_clap_sidechain_evidence import (
    HERE, identity, read_verified_native_detector, verify_host_capture_receipt, verify_native_host_reopen,
    verify_retained_reference_binaries, verify_saved_reopen,
)
from clap_validator_evidence import capture as capture_independent_validation, verify as verify_independent_validation
from check_sidechain_daw_wave import compare as compare_daw_wave, float_wave, prepare as prepare_daw_wave
from check_sidechain_automation_partitions import run as capture_variable_partition
from test_clap_host_capture import check_native_region_capture


def verify_distribution(probe, module, output, host_build, validator=None, native_library=None):
    binaries = {"probe": probe.read_bytes(), "module": module.read_bytes()}
    output.mkdir()
    replay = output / "sidechain-replay"
    host_run = output / "sidechain-host-run"
    automation = output / "sidechain-automation"
    if validator is not None:
        external = output / "independent-clap-validator"
        capture_independent_validation(validator, module, external)
        verify_independent_validation(validator, module, external)

    def run(script, *arguments):
        subprocess.run([sys.executable, "-B", HERE / script, *arguments], check=True, timeout=150)

    run("check_clap_sidechain_parameter.py", probe, module, "--checkpoint", "--compare-js",
        "--export-automation", automation, "--export-replay", replay)
    run("check_clap_sidechain_parameter.py", probe, module, "--verify-automation", automation)
    native_frames = check_native_region_capture(replay / "native-detector-regions")
    print(f"Offline verification matched {native_frames} multi-Region frames and refused altered evidence.")
    tempo_frames = check_native_region_capture(replay / "native-detector-tempo-change")
    print(f"Offline verification matched {tempo_frames} frames through the tempo change.")
    fractional_frames = check_native_region_capture(replay / "native-detector-fractional")
    print(f"Offline verification matched {fractional_frames} frames with fractional boundaries.")
    rate_frames = check_native_region_capture(replay / "native-detector-rate-44100")
    print(f"Offline verification matched {rate_frames} frames at 44.1 kHz.")
    gain_frames = check_native_region_capture(replay / "native-detector-region-gain")
    print(f"Offline verification matched {gain_frames} frames with saved Region gain.")
    frames = verify_saved_reopen(replay)
    run("test_clap_host_capture.py", replay, "--native", probe, module, "--saved-reopen")
    run("test_clap_host_capture.py", replay / "after-save", "--native", probe, module)
    run("run_clap_sidechain_host.py", replay, host_run, "--host-name", "JavaScript CLAP reference adapter",
        "--host-build", host_build, "--host-adapter", "node", HERE / "clap-sidechain-reference-adapter.mjs", probe, module)
    receipt = verify_host_capture_receipt(replay, host_run / "reopened.f32le", host_run / "host-input.ostfp",
                                         host_run / "capture.json", host_run / "routing.json",
                                         saved_archive=host_run / "host-save.ostfp")
    assert frames == receipt["capture"]["frames"]
    print(f"Verified the exported replay and separate adapter Save and Reopen at {frames} frames per capture.")
    native_run = host_run / "native-regions"
    adapter = ("node", HERE / "clap-sidechain-reference-adapter.mjs", probe, module)
    run("run_clap_sidechain_host.py", replay / "native-detector-fractional", native_run, "--native-regions",
        "--host-name", "JavaScript CLAP reference adapter", "--host-build", host_build, "--host-adapter", *adapter)
    native_reference = read_verified_native_detector(replay / "native-detector-fractional")
    native_receipt, _, _, _ = verify_native_host_reopen(native_reference, native_run)
    assert native_receipt["capture"]["frames"] == fractional_frames and native_receipt["byteIdenticalToReference"]
    with TemporaryDirectory() as temporary:
        folder = Path(temporary)
        edited_curve = copytree(automation, folder / "edited-automation")
        curve_path = edited_curve / "48000" / "curve.json"
        curve = json.loads(curve_path.read_bytes())
        curve["events"][0]["ratio"] += 1
        curve_path.write_text(json.dumps(curve), encoding="utf-8")
        replay_test = [sys.executable, "-B", HERE / "check_clap_sidechain_parameter.py", probe, module,
                       "--verify-automation", edited_curve]
        mismatch = subprocess.run(replay_test, capture_output=True, timeout=30)
        assert mismatch.returncode and b"Reopened saved sidechain curve differs" in mismatch.stderr
        curve["events"][1]["frameOffset"] = True
        curve_path.write_text(json.dumps(curve), encoding="utf-8")
        malformed = subprocess.run(replay_test, capture_output=True, timeout=30)
        assert malformed.returncode and b"Invalid saved sidechain event frame offset" in malformed.stderr
        request = folder / "bad-request.json"
        pcm = folder / "unexpected.f32le"
        observation = folder / "unexpected.json"
        invalid = json.loads((native_run / "request.json").read_bytes())
        invalid["programLayout"] = "stereo-rl"
        request.write_text(json.dumps(invalid), encoding="utf-8")
        reply = subprocess.run([*adapter, "reopen-native", native_run / "project.ostfp", request, pcm, observation],
                               timeout=30, capture_output=True)
        assert reply.returncode and not pcm.exists() and not observation.exists()
        changed = copytree(native_run, folder / "changed-evidence")
        request_bytes = json.dumps(invalid).encode()
        (changed / "request.json").write_bytes(request_bytes)
        receipt_path = changed / "capture.json"
        receipt_path.write_text(json.dumps({**native_receipt, "request": identity(request_bytes)}), encoding="utf-8")
        try:
            verify_native_host_reopen(native_reference, changed)
        except ValueError as error:
            assert "request differs" in str(error)
        else:
            raise AssertionError("The offline verifier accepted a changed request with an updated hash")
        (changed / "request.json").write_bytes((native_run / "request.json").read_bytes())
        receipt_path.write_text(json.dumps({**native_receipt, "byteIdenticalToReference": False}), encoding="utf-8")
        try:
            verify_native_host_reopen(native_reference, changed)
        except ValueError as error:
            assert "receipt differs" in str(error)
        else:
            raise AssertionError("The offline verifier accepted a modified PCM comparison result")
    print("Native reopen adapter reproduced the stereo capture and refused a reversed program layout.")
    rate_reference = replay / "native-detector-rate-44100"
    rate_run = host_run / "native-regions-44100"
    run("run_clap_sidechain_host.py", rate_reference, rate_run, "--native-regions",
        "--host-name", "JavaScript CLAP reference adapter", "--host-build", host_build, "--host-adapter", *adapter)
    rate_receipt, _, _, _ = verify_native_host_reopen(read_verified_native_detector(rate_reference), rate_run)
    assert rate_receipt["capture"]["frames"] == rate_frames and rate_receipt["capture"]["sampleRate"] == 44_100
    assert rate_receipt["byteIdenticalToReference"]
    gain_reference = replay / "native-detector-region-gain"
    gain_run = host_run / "native-regions-gain"
    run("run_clap_sidechain_host.py", gain_reference, gain_run, "--native-regions",
        "--host-name", "JavaScript CLAP reference adapter", "--host-build", host_build, "--host-adapter", *adapter)
    gain_receipt, _, _, _ = verify_native_host_reopen(read_verified_native_detector(gain_reference), gain_run)
    assert gain_receipt["capture"]["frames"] == gain_frames and gain_receipt["byteIdenticalToReference"]
    if native_library is not None:
        capture_variable_partition(gain_reference, native_library, replay / "variable-detector-automation")
    tap_outputs = {}
    for tap in ("preFader", "postFader", "postFader-muted-follow", "postFader-muted-independent",
                "postFader-disabled", "postFader-disabled-unbound", "unbound-gain-edited", "unbound-gain-undone",
                "rebound-disabled", "rebound-enabled"):
        tap_reference = replay / f"native-detector-{tap}"
        tap_run = host_run / f"native-regions-{tap}"
        tap_frames = check_native_region_capture(tap_reference)
        run("run_clap_sidechain_host.py", tap_reference, tap_run, "--native-regions",
            "--host-name", "JavaScript CLAP reference adapter", "--host-build", host_build, "--host-adapter", *adapter)
        tap_receipt, _, _, _ = verify_native_host_reopen(read_verified_native_detector(tap_reference), tap_run)
        assert tap_receipt["capture"]["frames"] == tap_frames and tap_receipt["byteIdenticalToReference"]
        tap_outputs[tap] = tap_receipt["capture"]["sha256"]
    assert tap_outputs["preFader"] != tap_outputs["postFader"], "Pre-fader and post-fader captures must differ"
    assert tap_outputs["postFader-muted-follow"] != tap_outputs["postFader"], "Following mute must change the compressor output"
    assert tap_outputs["postFader-muted-independent"] == tap_outputs["postFader"], "Independent detector must ignore source mute"
    assert tap_outputs["postFader-disabled"] == tap_outputs["postFader-muted-follow"], "Disabled detector must render as silence"
    assert tap_outputs["postFader-disabled-unbound"] == tap_outputs["postFader-disabled"], "Missing detector source changed a disabled route"
    assert (tap_outputs["unbound-gain-edited"] == tap_outputs["unbound-gain-undone"]
            == tap_outputs["postFader-disabled-unbound"]), "Gain edits must keep the disabled route silent"
    assert tap_outputs["rebound-disabled"] == tap_outputs["postFader-disabled"], "Rebinding must preserve disabled playback"
    assert tap_outputs["rebound-enabled"] == tap_outputs["postFader"], "Rebinding must restore the enabled detector signal"
    if probe.read_bytes() != binaries["probe"] or module.read_bytes() != binaries["module"]:
        raise ValueError("A CLAP reference binary changed during the distribution run.")
    retained = replay / "reference-binaries"
    retained.mkdir()
    for role, data in binaries.items():
        (retained / role).write_bytes(data)
    reference = json.loads((replay / "receipt.json").read_bytes())["reference"]
    verify_retained_reference_binaries(retained, reference)
    for reference, capture, name in ((gain_reference, gain_run, "daw-wave-fixture"),
                                     (rate_reference, rate_run, "daw-wave-fixture-44100")):
        control_reference = reference.with_name(f"{reference.name}-disabled")
        control_capture = capture.with_name(f"{capture.name}-disabled")
        run("run_clap_sidechain_host.py", control_reference, control_capture, "--native-regions",
            "--host-name", "JavaScript CLAP reference adapter", "--host-build", host_build, "--host-adapter", *adapter)
        export_daw_wave_fixture(reference, capture, output / name, host_build, control_reference, control_capture)


def verify_disabled_variant(original, modified):
    with ZipFile(BytesIO(original)) as active, ZipFile(BytesIO(modified)) as disabled:
        assert active.namelist() == disabled.namelist()
        active_manifest = json.loads(active.read("manifest.json"))
        disabled_manifest = json.loads(disabled.read("manifest.json"))
        documents = active_manifest["documents"], disabled_manifest["documents"]
        for items in documents:
            production, = (entry for entry in items if entry["role"] == "productionSession")
            assert production["path"] == "production.json"
            del production["sha256"]
        assert active_manifest == disabled_manifest
        active_production, disabled_production = (json.loads(archive.read("production.json"))
                                                 for archive in (active, disabled))
        route, = active_production["sidechainConnections"]
        assert route["enabled"] is True
        route["enabled"] = False
        assert active_production == disabled_production
        for path in active.namelist():
            if path not in ("production.json", "manifest.json"):
                assert active.read(path) == disabled.read(path), path


def export_daw_wave_fixture(reference, capture, output, host_build, control_reference, control_capture):
    active = read_verified_native_detector(reference)
    disabled = read_verified_native_detector(control_reference)
    verify_disabled_variant(active[1], disabled[1])
    prepare_daw_wave(reference, output)
    receipt, _, _, pcm = verify_native_host_reopen(active, capture)
    rendered = output / "reference-host-reopen.wav"
    rendered.write_bytes(float_wave(pcm, 2, receipt["capture"]["sampleRate"]))
    control_receipt, _, _, control_pcm = verify_native_host_reopen(disabled, control_capture)
    control = output / "reference-host-detector-off.wav"
    control.write_bytes(float_wave(control_pcm, 2, control_receipt["capture"]["sampleRate"]))
    report = compare_daw_wave(reference, output, output / "reference-wet.wav", "JavaScript CLAP reference adapter",
                              host_build, reopened=rendered, detector_off=control)
    report["detectorOff"]["referenceArchive"] = identity(disabled[1])
    if not report["matches"]:
        raise ValueError("The host-reopened WAV did not match the native sidechain replay.")
    (output / "reference-host-comparison.json").write_bytes((json.dumps(report, indent=2) + "\n").encode())


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("probe", type=Path)
    parser.add_argument("module", type=Path)
    parser.add_argument("output", type=Path, help="new directory for replay and adapter evidence")
    parser.add_argument("--host-build", required=True)
    parser.add_argument("--validator", type=Path, help="Trusted independent clap-validator 0.4.1 executable")
    parser.add_argument("--native-library", type=Path, help="Trusted C ABI library for variable detector automation replay")
    args = parser.parse_args()
    if args.output.exists() or not args.host_build.strip():
        parser.error("a new output directory and host build are required")
    validator = args.validator.resolve(strict=True) if args.validator is not None else None
    library = args.native_library.resolve(strict=True) if args.native_library is not None else None
    verify_distribution(args.probe.resolve(strict=True), args.module.resolve(strict=True), args.output, args.host_build,
                        validator, library)


if __name__ == "__main__":
    main()
