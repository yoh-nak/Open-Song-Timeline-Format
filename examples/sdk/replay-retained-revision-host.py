# SPDX-License-Identifier: MIT
"""Replay an independent host's apply, reopen and native Undo PCM captures."""

from argparse import ArgumentParser
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
import struct
from tempfile import TemporaryDirectory
from zipfile import ZipFile

from ostf_sdk import SDK_VERSION
from retained_playback_host import RetainedPlaybackHost
from ostfp_handoff_preview import read_bounded

FIXTURES = Path(__file__).with_name("fixtures")
STAGES = ("applied", "reopened", "undone")
RATE = 48000
FRAMES = 43000
ZERO_TOLERANCE = 1e-12


def digest(data):
    return sha256(data).hexdigest()


def member(bundle, name, limit):
    entries = [info for info in bundle.infolist() if info.filename == name]
    if len(entries) != 1 or entries[0].file_size > limit:
        raise ValueError(f"Missing, duplicate or oversized capture member: {name}")
    return bundle.read(entries[0])


def compare_pcm(actual, expected, stage):
    if len(actual) != len(expected) * 4:
        raise ValueError(f"Unexpected capture size in {stage}.")
    maximum = 0.0
    for index, ((left, right), (sample,)) in enumerate(
        zip(struct.iter_unpack("<ff", actual), struct.iter_unpack("<h", expected), strict=True)
    ):
        value = sample / 32768
        tolerance = ZERO_TOLERANCE if sample == 0 else 0
        if not (abs(left - value) <= tolerance and abs(right - value) <= tolerance):
            raise ValueError(f"PCM disagreement in {stage} at project frame {index}.")
        maximum = max(maximum, abs(left - value), abs(right - value))
    return maximum


def replay(capture, inputs):
    with ZipFile(BytesIO(read_bounded(capture, 2_000_000))) as recorded:
        observation = json.loads(member(recorded, "observation.json", 16_384))
        pcm = {stage: member(recorded, f"{stage}.f32le", FRAMES * 8) for stage in STAGES}
    if (observation["format"] != "OSTF-RetainedRevisionHostCapture-1"
            or (observation["sampleRateHz"], observation["frames"], observation["channels"]) != (RATE, FRAMES, 2)
            or set(observation["stages"]) != set(STAGES)):
        raise ValueError("Unexpected retained playback capture layout.")
    applied_session = observation["stages"]["applied"]["hostSession"]
    reopen_session = observation["stages"]["reopened"]["hostSession"]
    if (type(applied_session) is not int or type(reopen_session) is not int
            or applied_session == reopen_session
            or observation["stages"]["undone"]["hostSession"] != applied_session):
        raise ValueError("Apply and Undo must share a host session and reopen must be separate.")
    with ZipFile(BytesIO(read_bounded(inputs, 8_000_000))) as retained:
        source = member(retained, "recovery.ostfp", 2_000_000)
        receipt = member(retained, "recovery-receipt.json", 65_536)
        preset = member(retained, "external-preset.bin", 4096)
        inventory = member(retained, "missing-inventory.json", 65_536)
    if (digest(source), digest(receipt)) != (observation["archiveSha256"], observation["receiptSha256"]):
        raise ValueError("The capture identifies a different OSTFP or receipt.")

    with TemporaryDirectory(prefix="ostf-revision-playback-") as tmp:
        database = Path(tmp) / "host.sqlite"
        host = RetainedPlaybackHost(database)
        host.open(source)
        current = host.review(receipt, digest(receipt), inventory, preset=preset)
        historical_approval = observation["approvalSha256"]
        same_sdk = SDK_VERSION == observation["sdkVersion"]
        if same_sdk and current.assessment_sha256 != historical_approval:
            raise ValueError("The historical approval differs from the replay.")
        revision = host.apply(current, receipt, digest(receipt), inventory, preset=preset)
        reopened = RetainedPlaybackHost(database)
        route = reopened.read()["playback"]
        binding = route["reviewedDelivery"]
        if (route["wavSha256"], route["targetFrameRange"]) != (observation["waveSha256"], observation["frameRange"]):
            raise ValueError("The approved WAV or its project placement changed.")
        if (binding["archive"]["sha256"] != observation["archiveSha256"]
                or binding["receipt"]["sha256"] != observation["receiptSha256"]
                or binding["sha256"] != current.assessment_sha256):
            raise ValueError("The reopened route differs from the approved delivery.")
        reapplied = reopened.prepare_timeline(revision, RATE).render_pcm16(0, FRAMES)
        undone = host.undo(revision)
        removed = host.prepare_timeline(undone, RATE).render_pcm16(0, FRAMES)

    summaries = {}
    for stage in STAGES:
        expected = removed if stage == "undone" else reapplied
        row = observation["stages"][stage]
        if ((row["pcmSha256"], row["discontinuities"], row["activeItems"])
                != (digest(pcm[stage]), 0, 0 if stage == "undone" else 1)):
            raise ValueError(f"Capture metadata does not match {stage}.")
        summaries[stage] = {"pcmSha256": digest(pcm[stage]),
                            "maximumAbsoluteError": compare_pcm(pcm[stage], expected, stage)}
    if pcm["applied"] != pcm["reopened"]:
        raise ValueError("The reopened host output changed.")
    return {"status": "matched", "sampleRateHz": RATE, "frames": FRAMES,
            "targetFrameRange": route["targetFrameRange"], "sdkVersion": SDK_VERSION,
            "historicalApprovalReproduced": same_sdk, "stages": summaries}


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--capture", type=Path, default=FIXTURES / "retained-revision-host-pcm.zip")
    parser.add_argument("--inputs", type=Path, default=FIXTURES / "retained-preset-host-acceptance.zip")
    args = parser.parse_args()
    print(json.dumps(replay(args.capture, args.inputs), indent=2))
