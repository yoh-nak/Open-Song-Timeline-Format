# SPDX-License-Identifier: MIT
"""Check a two-instance switch while both copies of the first note are held."""

from argparse import ArgumentParser
from importlib import import_module
import json
from math import isfinite
from pathlib import Path
from struct import iter_unpack

seek = import_module("check-held-note-seek-capture")

SHIFT = 30025
RESUME = 12001
JOIN = SHIFT + RESUME
OUTGOING_OFF = 45000
END = SHIFT + seek.END


def verify(folder, outgoing_trace, incoming_trace, host, instrument, gate):
    receipt_bytes, receipt, capture = seek.read_capture(folder)
    old_bytes, outgoing, old_ids, old_clock = seek.read_trace(outgoing_trace)
    new_bytes, incoming, new_ids, new_clock = seek.read_trace(incoming_trace)
    if (outgoing != [(0, 0, 69), (OUTGOING_OFF, 1, 69), (48000, 0, 72), (72000, 1, 72)]
            or incoming != [(SHIFT, 0, 69), (SHIFT + seek.ANCHOR, 1, 69),
                            (SHIFT + seek.ANCHOR, 0, 72), (SHIFT + 72000, 1, 72)]):
        raise ValueError("The two traces do not contain the expected instance-local note lifetimes.")
    if (old_ids[0] != new_ids[0] or any(clock - song != old_clock[0]
                                       for events, clocks in ((outgoing, old_clock), (incoming, new_clock))
                                       for (song, _, _), clock in zip(events, clocks, strict=True))):
        raise ValueError("Expected the same local note ID on a shared activation clock.")

    reference_bytes = seek.wave_reader.read_bounded(folder / "reference.wav", 2_000_000)
    reference_frames, reference = seek.wave_reader.float32_wave(reference_bytes, 2)
    if (reference_frames != seek.END or not all(isfinite(value) for (value,) in iter_unpack("<f", reference))
            or seek.samples(reference, JOIN, JOIN + 1) == seek.samples(reference, RESUME, RESUME + 1)):
        raise ValueError("Expected a complete continuous reference with distinct samples at the switch.")
    expected = seek.samples(reference, 0, JOIN) + seek.samples(reference, RESUME, seek.END)
    origin = seek.unique_capture_offset(capture, seek.samples(reference, 0, 128))
    if origin + END > receipt["frames"]:
        raise ValueError("The live capture does not cover the whole switch.")

    artifacts = {name: seek.host_artifact_identity(path) for name, path in
                 (("host", host), ("instrument", instrument), ("gate", gate), ("project", folder / "switched.project"))}
    artifacts.update(referenceSha256=seek.digest(reference_bytes), outgoingTraceSha256=seek.digest(old_bytes),
                     incomingTraceSha256=seek.digest(new_bytes), captureSha256=seek.digest(capture),
                     captureReceiptSha256=seek.digest(receipt_bytes))
    for name in ("switched.wav", "switched-reopened.wav"):
        payload = seek.wave_reader.read_bounded(folder / name, 2_000_000)
        frames, pcm = seek.wave_reader.float32_wave(payload, 2)
        if frames != END or pcm != expected:
            raise ValueError(f"{name} differs from the exact switch waveform.")
        artifacts[name] = seek.digest(payload)
    if seek.samples(capture, origin, origin + END) != expected:
        raise ValueError("The live output differs from the exact switch waveform.")
    return {"format": "OSTF-NativeInstrumentSwitchObservation-1", "sampleRateHz": seek.RATE,
            "incomingPreparationFrame": SHIFT, "joinSongFrame": JOIN, "incomingReferenceFrame": RESUME,
            "outgoingNoteOffSongFrame": OUTGOING_OFF, "incomingNoteOffSongFrame": incoming[1][0],
            "sharedLocalNoteId": old_ids[0], "comparedFrames": END, "liveCaptureOrigin": origin,
            "expectedPcmSha256": seek.digest(expected), "artifacts": artifacts}


def main():
    parser = ArgumentParser(description=__doc__)
    for name in ("folder", "outgoing_trace", "incoming_trace", "host", "instrument", "gate"):
        parser.add_argument(name, type=Path)
    try:
        result = verify(**vars(parser.parse_args()))
    except (OSError, ValueError, KeyError, TypeError) as error:
        parser.exit(2, f"{error}\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
