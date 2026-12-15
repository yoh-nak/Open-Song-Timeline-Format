# SPDX-License-Identifier: MIT
"""Compare independent offline renders of the preset-map sine instrument fixture."""

from argparse import ArgumentParser
from hashlib import sha256
from io import BytesIO
import json
from math import sin, tau
from pathlib import Path
import wave

RATE = 48_000
FRAMES = 10_240
START = 1_000
END = 4_075
ATTACK = 48
RELEASE = 480
SCALE = 1 << 23
MAX_WAV_BYTES = FRAMES * 6 + 4096
CAPTURE_ROLES = ("before", "after", "unity", "missing")


def read_capture(wav_bytes):
    with wave.open(BytesIO(wav_bytes), "rb") as source:
        if source.getparams()[:4] != (2, 3, RATE, FRAMES):
            raise ValueError(f"Expected {FRAMES} stereo PCM24 frames at {RATE} Hz.")
        pcm = source.readframes(FRAMES)
    if len(pcm) != FRAMES * 6:
        raise ValueError("The capture is truncated.")
    return pcm


def read_wav_file(path):
    with path.open("rb") as source:
        data = source.read(MAX_WAV_BYTES + 1)
    if len(data) > MAX_WAV_BYTES:
        raise ValueError(f"The capture exceeds the WAV byte limit: {path.name}")
    return data


def samples(pcm):
    return [int.from_bytes(pcm[i:i + 3], "little", signed=True) for i in range(0, len(pcm), 3)]


def expected(gain):
    # MIDI A4 at velocity 80, one of eight voices. The oscillator starts at phase zero.
    level = gain * 80 / 127 / 8
    for frame in range(FRAMES):
        age = frame - START
        envelope = min(1, max(0, (age + 1) / ATTACK), max(0, 1 - max(0, frame - END + 1) / RELEASE))
        value = round(sin(age * tau * 440 / RATE) * envelope * level * SCALE)
        yield value
        yield value


def verify(before, after, unity, missing):
    return verify_pcm(*map(read_capture, (before, after, unity, missing)))


def verify_reopened_pcm(half, reopened):
    if half != reopened:
        raise ValueError("Decoded PCM changed after reopening the project.")
    error = max(abs(observed - reference) for observed, reference in zip(samples(half), expected(0.5), strict=True))
    if error > 1:
        raise ValueError(f"The reopened audition differs by more than one PCM24 code: {error}")
    return {"scope": "offline-reopen", "sampleRateHz": RATE, "frames": FRAMES,
            "noteOnFrame": START, "noteOffFrame": END, "attackFrames": ATTACK, "releaseFrames": RELEASE,
            "reopenedPcmIdentical": True, "maxPcm24CodeError": error,
            "pcmSha256": {"before": sha256(half).hexdigest(), "after": sha256(reopened).hexdigest()}}


def verify_pcm(half, reopened, full, absent):
    reopened_report = verify_reopened_pcm(half, reopened)
    if any(absent):
        raise ValueError("The unavailable-instrument capture is not silent.")
    half_samples, full_samples = samples(half), samples(full)
    errors = {
        "half": reopened_report["maxPcm24CodeError"],
        "unity": max(abs(a - b) for a, b in zip(full_samples, expected(1), strict=True)),
        "gainRatio": max(abs(2 * a - b) for a, b in zip(half_samples, full_samples, strict=True)),
    }
    if max(errors.values()) > 1:
        raise ValueError(f"The waveform, note gates or gain differ by more than one PCM24 code: {errors}")
    return {"scope": "offline-audio", "sampleRateHz": RATE, "frames": FRAMES, "noteOnFrame": START,
            "noteOffFrame": END, "attackFrames": ATTACK, "releaseFrames": RELEASE,
            "reopenedPcmIdentical": True, "unavailableInstrumentSilent": True,
            "maxPcm24CodeError": errors, "pcmSha256": dict(zip(CAPTURE_ROLES,
                (sha256(data).hexdigest() for data in (half, reopened, full, absent)), strict=True))}


def verify_peers(primary, peer):
    first, second = (tuple(map(read_capture, captures)) for captures in (primary, peer))
    primary_report, peer_report = verify_pcm(*first), verify_pcm(*second)
    differences = {role: max(abs(a - b) for a, b in zip(samples(left), samples(right), strict=True))
                   for role, left, right in zip(CAPTURE_ROLES, first, second, strict=True)}
    if max(differences.values()) > 1:
        raise ValueError(f"Host captures differ by more than one PCM24 code: {differences}")
    return {"hostAudio": primary_report, "peerHostAudio": peer_report, "betweenHostsMaxPcm24CodeError": differences}


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("before", type=Path)
    parser.add_argument("after", type=Path)
    parser.add_argument("unity", type=Path, nargs="?")
    parser.add_argument("missing", type=Path, nargs="?")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--peer", type=Path, nargs=4, metavar=("BEFORE", "AFTER", "UNITY", "MISSING"))
    mode.add_argument("--reopened-only", action="store_true", help="Verify the two renders of the restored preset.")
    args = parser.parse_args()
    if args.reopened_only and (args.unity is not None or args.missing is not None):
        parser.error("--reopened-only takes only BEFORE and AFTER.")
    if not args.reopened_only and (args.unity is None or args.missing is None):
        parser.error("Supply UNITY and MISSING for the full capture check.")
    try:
        if args.reopened_only:
            result = verify_reopened_pcm(*(read_capture(read_wav_file(path)) for path in (args.before, args.after)))
        else:
            primary = [read_wav_file(getattr(args, role)) for role in CAPTURE_ROLES]
            result = verify(*primary) if args.peer is None else verify_peers(primary, list(map(read_wav_file, args.peer)))
    except (EOFError, OSError, ValueError, wave.Error) as error:
        parser.exit(1, f"{error}\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
