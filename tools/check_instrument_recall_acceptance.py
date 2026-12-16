"""Replay synthetic independent-host recall with the installed Python and npm SDKs."""
# SPDX-License-Identifier: MIT

import hashlib
from importlib import import_module
from io import BytesIO
import json
import os
from pathlib import Path
import struct
import subprocess
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
EXAMPLES = ROOT / "examples/sdk"


def digest(data):
    return hashlib.sha256(data).hexdigest()


def float_wave(samples, *, extensible=False):
    """Write 48 kHz stereo Float32 PCM, including a padded metadata chunk."""
    def chunk(kind, data):
        return kind + struct.pack("<I", len(data)) + data + b"\0" * (len(data) % 2)

    layout = struct.pack("<HHIIHH", 0xfffe if extensible else 3, 2, 48000, 384000, 8, 32)
    if extensible:
        layout += struct.pack("<HHI", 22, 32, 3) + bytes.fromhex("0300000000001000800000aa00389b71")
    payload = b"WAVE" + chunk(b"JUNK", b"fixture") + chunk(b"fmt ", layout)
    payload += chunk(b"data", struct.pack(f"<{len(samples)}f", *samples))
    return b"RIFF" + struct.pack("<I", len(payload)) + payload


def write_host(directory, role, preset, alternate, samples, *, extensible):
    host = directory / role
    host.mkdir()
    saved = f"synthetic {role} saved snapshot".encode()
    reopened = f"synthetic {role} reopened snapshot".encode()
    wave = float_wave(samples, extensible=extensible)
    files = {
        "saved-project": saved, "reopened-project": reopened,
        "saved-state.bin": preset, "reopened-state.bin": preset, "control-state.bin": alternate,
        "recalled.wav": wave, "reopened.wav": wave,
        "control.wav": float_wave([sample / 2 for sample in samples], extensible=extensible),
    }
    for name, value in files.items():
        (host / name).write_bytes(value)
    return {
        "name": f"Synthetic {role} reference",
        "hostExecutableSha256": digest(role.encode()),
        "instrumentExecutableSha256": digest(b"synthetic common instrument"),
        "savedProjectSha256": digest(saved),
        "reopenedProjectSha256": digest(reopened),
        "controlStateSha256": digest(alternate),
    }


def run(directory, node, npm, expected_version):
    transfer = import_module("check-instrument-preset-transfer")
    recall = import_module("check-instrument-recall-capture")
    score = (EXAMPLES / "stacked-notes.ostf").read_bytes()
    preset = b"synthetic authorized preset"
    alternate = b"synthetic alternate preset"
    archive = transfer.package(score, preset, required_preset=preset)
    reviewed = digest(archive)
    archive_path = directory / "source.ostfp"
    preset_path = directory / "preset.bin"
    archive_path.write_bytes(archive)
    preset_path.write_bytes(preset)
    samples = [0.125, -0.125, 0.25, 0.5, -0.5, 0.25]
    peer_samples = [*samples[:2], -0.25, *samples[3:]]
    capture = {
        "instrumentId": transfer.PLUGIN_ID,
        "eventScope": recall.MIDI_SCOPE,
        "primary": write_host(directory, "primary", preset, alternate, samples, extensible=True),
        "peer": write_host(directory, "peer", preset, alternate, peer_samples, extensible=False),
    }
    capture_path = directory / "capture.json"
    capture_path.write_text(json.dumps(capture), encoding="utf-8")
    executable = EXAMPLES / "check-instrument-recall-capture.mjs"
    environment = {**os.environ, "OSTF_TEST_INSTALLED_NPM": str(npm)}

    def invoke(expected_exit, pin=reviewed):
        result = subprocess.run([node, executable, directory, "--archive-sha256", pin], env=environment,
                                capture_output=True, encoding="utf-8", timeout=30)
        if result.returncode != expected_exit:
            raise AssertionError(f"Expected exit {expected_exit}: {result.stdout}\n{result.stderr}")
        return result

    reference = recall.verify(directory, reviewed_archive_sha256=reviewed)
    observed = json.loads(invoke(0).stdout)
    assert observed["sdkVersion"] == reference["sdkVersion"] == expected_version
    assert observed["status"] == "verified-save-reopen"
    assert observed["betweenHosts"] == reference["betweenHosts"]
    assert observed["betweenHosts"]["firstDifferentFrame"] == 1
    for role in ("primary", "peer"):
        expected = reference["hosts"][role]["result"]
        assert observed["archiveIdentity"] == expected["archiveIdentity"]
        assert observed["suppliedPreset"] == expected["suppliedPreset"]
        for key in ("frameCount", "savedProjectSha256", "reopenedProjectSha256", "recalledPcmSha256",
                    "reopenedPcmSha256", "controlPcmSha256"):
            assert observed["hosts"][role][key] == expected[key], (role, key)

    def refuse(code, *, pin=reviewed, pointer=None):
        diagnostic = json.loads(invoke(1, pin).stdout)["diagnostic"]
        assert diagnostic["code"] == code, diagnostic
        if pointer is not None:
            assert diagnostic["pointer"] == pointer, diagnostic

    # No preset or capture metadata is available in the stale-archive control.
    preset_path.unlink()
    capture_path.unlink()
    changed = BytesIO(archive)
    with ZipFile(changed, "a") as fixture:
        fixture.comment = b"archive changed after review"
    archive_path.write_bytes(changed.getvalue())
    refuse("SDK.STALE_ARTIFACT", pointer="/originalIdentity/sha256")
    archive_path.write_bytes(archive)
    refuse("SDK.UNRESOLVED_RESOURCE", pointer="/externalAssets/0")
    preset_path.write_bytes(alternate)
    refuse("SDK.STALE_ARTIFACT", pointer="/externalAssets/0/sha256")
    different_state = transfer.package(score, preset, required_preset=alternate)
    archive_path.write_bytes(different_state)
    capture_path.write_text(json.dumps(capture), encoding="utf-8")
    refuse("REFERENCE.EXTERNAL_PRESET_STATE_DIFFERS", pin=digest(different_state))
    archive_path.write_bytes(archive)
    preset_path.write_bytes(preset)

    reopened = directory / "primary/reopened.wav"
    reopened.write_bytes(float_wave(peer_samples))
    assert "primary changed its PCM after reopening" in invoke(1).stderr
    reopened.write_bytes(float_wave(samples, extensible=True))
    control = directory / "peer/control.wav"
    control.write_bytes(float_wave(peer_samples))
    assert "peer control preset produced the same PCM" in invoke(1).stderr
    control.write_bytes(float_wave([sample / 2 for sample in peer_samples]))
    assert archive_path.read_bytes() == archive
    return {"status": "passed", "scope": "synthetic-offline-save-reopen",
            "sdkVersion": expected_version, "hosts": 2, "refusalControls": 6}


if __name__ == "__main__":
    node, npm, python_site, work, version = sys.argv[1:]
    sys.path[:0] = [str(Path(python_site).resolve(strict=True)), str(EXAMPLES)]
    root = Path(work).resolve(strict=True)
    with TemporaryDirectory(prefix="synthetic-instrument-recall-", dir=root) as scratch:
        directory = Path(scratch).resolve(strict=True)
        if directory.parent != root:
            raise ValueError("Unexpected synthetic capture directory")
        result = run(directory, node, Path(npm).resolve(strict=True), version)
    print(json.dumps(result, sort_keys=True))
