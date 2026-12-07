"""Verify the saved CLAP replay fixture and optional host PCM without loading a plug-in."""

from argparse import ArgumentParser
from hashlib import sha256
from io import BytesIO
import json
from math import exp, isclose, log10
from pathlib import Path
import struct
import sys
import wave

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "sdk" / "python" / "src"))

from ostf_sdk import inspect_edition_ostfp
from native_plugin_state_package import LIMITS, PRODUCTION

RATE = 48_000
PROCESSOR = {"thresholdDbFs": -18, "ratio": 4, "attackFrames": 0, "releaseFrames": 2400}


def identity(data):
    return {"byteLength": len(data), "sha256": sha256(data).hexdigest()}


def pack_stereo(pcm):
    return b"".join(struct.pack("<ff", *frame) for frame in pcm)


def inspect_inputs(archive, channel_id, device_id):
    package = inspect_edition_ostfp(archive, LIMITS)
    production = json.loads(package.read_member(PRODUCTION).copy_bytes())
    slot, = [item for item in package.inspect_production_device_chain(channel_id) if item.device_id == device_id]
    assert slot.role == "effect" and slot.enabled and not slot.bypass
    assert slot.plugin["format"] == "clap" and slot.state.status == "bound" and slot.state_bytes
    link, = [row for row in production["sidechainConnections"] if row["targetDeviceId"] == device_id]
    assert link["enabled"] and link["tapPoint"] == "preFader" and not link["followMute"] and link["gainDb"] == 0
    routing = package.production_routing
    assert not routing.issues and routing.cycle_status == "not-detected"
    assert any(edge.kind == "sidechain" and edge.id == link["id"] and edge.source_channel_id == link["sourceChannelId"]
               and edge.target_channel_id == channel_id and edge.enabled for edge in routing.edges)

    def input_region(owner, channels):
        region, = [row for row in production["audioRegions"] if row["channelId"] == owner]
        assert region["startTick"] == 0 and region["gainDb"] == 0 and not region["mute"]
        asset_id = region["sourceAssetId"]
        start, frames = region["sourceStartFrame"], region["sourceFrameCount"]
        resource = package.resolve_resource(PRODUCTION, "productionAsset", asset_id).copy_bytes()
        with wave.open(BytesIO(resource), "rb") as wav:
            assert (wav.getnchannels(), wav.getsampwidth(), wav.getframerate()) == (channels, 2, RATE)
            wav.setpos(start)
            crop = wav.readframes(frames)
        assert len(crop) == frames * channels * 2
        return {"assetId": asset_id, "start": start, "frames": frames, "channels": channels,
                "crop": identity(crop)}, crop

    program, dry = input_region(channel_id, 2)
    detector, key = input_region(link["sourceChannelId"], 1)
    assert program["frames"] == detector["frames"]
    return {"format": "clap", "pluginId": slot.plugin["pluginId"], "channelId": channel_id, "deviceId": device_id,
            "state": identity(slot.state_bytes.copy_bytes()), "route": link,
            "program": program, "detector": detector}, dry, key


def check_pcm(pcm, dry, key):
    frames = len(key) // 2
    assert len(key) == frames * 2 and len(dry) == frames * 4 and len(pcm) == frames * 8, "unexpected PCM length"
    envelope = 0.0
    release = exp(-1 / PROCESSOR["releaseFrames"])
    slope = 1 - 1 / PROCESSOR["ratio"]
    for index, ((left, right), (key_sample,), (out_left, out_right)) in enumerate(
        zip(struct.iter_unpack("<hh", dry), struct.iter_unpack("<h", key), struct.iter_unpack("<ff", pcm), strict=True)
    ):
        peak = abs(key_sample) / 32768
        envelope = peak if peak > envelope else release * envelope + (1 - release) * peak
        level = 20 * log10(max(envelope, 1e-20))
        gain = 10 ** (-slope * max(0, level - PROCESSOR["thresholdDbFs"]) / 20)
        assert isclose(out_left, left / 32768 * gain, rel_tol=1e-7, abs_tol=1e-8), (index, "left", out_left)
        assert isclose(out_right, right / 32768 * gain, rel_tol=1e-7, abs_tol=1e-8), (index, "right", out_right)


def save_replay_evidence(directory, archive, channel_id, device_id, pcm, probe, module):
    inputs, dry, key = inspect_inputs(archive, channel_id, device_id)
    samples = pack_stereo(pcm)
    check_pcm(samples, dry, key)
    receipt = {"format": "OSTF-CLAP-Sidechain-Replay-1", "archive": identity(archive), "inputs": inputs,
               "processor": PROCESSOR, "output": {"encoding": "float32le-interleaved", "sampleRate": RATE,
                                                    "channels": 2, "frames": len(pcm), **identity(samples)},
               "reference": {"probe": identity(Path(probe).read_bytes()), "module": identity(Path(module).read_bytes())}}
    directory.mkdir()
    (directory / "release.ostfp").write_bytes(archive)
    (directory / "reference.f32le").write_bytes(samples)
    (directory / "receipt.json").write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf-8")


def verify_replay_evidence(directory, host_pcm=None):
    receipt = json.loads((directory / "receipt.json").read_text(encoding="utf-8"))
    assert receipt["format"] == "OSTF-CLAP-Sidechain-Replay-1" and receipt["processor"] == PROCESSOR
    archive = (directory / "release.ostfp").read_bytes()
    assert identity(archive) == receipt["archive"], "archive identity mismatch"
    inputs, dry, key = inspect_inputs(archive, receipt["inputs"]["channelId"], receipt["inputs"]["deviceId"])
    assert inputs == receipt["inputs"], "saved state, route or input identity mismatch"
    pcm = (directory / "reference.f32le").read_bytes()
    assert receipt["output"] == {"encoding": "float32le-interleaved", "sampleRate": RATE, "channels": 2,
                                 "frames": inputs["program"]["frames"], **identity(pcm)}, "PCM receipt mismatch"
    check_pcm(pcm, dry, key)
    if host_pcm is not None:
        check_pcm(host_pcm.read_bytes(), dry, key)
    return inputs["program"]["frames"]


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument("--host-pcm", type=Path, help="also compare interleaved stereo Float32 LE without a header")
    args = parser.parse_args()
    frames = verify_replay_evidence(args.directory, args.host_pcm)
    print(f"Verified {frames} stereo frames and the saved CLAP state, route and WAV slices.")


if __name__ == "__main__":
    main()
