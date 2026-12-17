# SPDX-License-Identifier: MIT
"""Check the CLAP preview's timed sidechain automation against an analytic reference."""

from argparse import ArgumentParser
from hashlib import sha256
from itertools import pairwise
import json
from math import exp, isfinite
from pathlib import Path
import platform
import struct

from check_sidechain_daw_wave import host_artifact_identity
from clap_sidechain_reference_host import open_sidechain


RATES = (44100, 48000, 96000)
TOLERANCE = 5e-8
THRESHOLD_BEFORE_DB = -12
THRESHOLD_AFTER_DB = -24


def verify_rate(host, module, rate):
    # These times map exactly at every fixture rate. The preview has zero attack and a 50 ms release.
    ten_ms = rate // 100
    change, release, end = 2 * ten_ms, 3 * ten_ms, 8 * ten_ms
    original = (0.5, -0.25, 1)
    quiet = (0.5, -0.25, 0)
    inputs = [original] * release + [quiet] * (end - release)
    automation = [(0, THRESHOLD_BEFORE_DB, 2), (change, THRESHOLD_AFTER_DB, 2)]
    boundaries = (0, 137, change - 1, change, change + 1, release + 37, end)
    cuts = tuple(pairwise(boundaries))
    with open_sidechain([host, module, "--sidechain-parameter-session", str(rate)]) as backend:
        whole = backend.render_blocks([inputs], curves=[automation])
        split = backend.render_blocks([inputs[start:stop] for start, stop in cuts], curves=[
            [(frame - start, threshold, ratio) for frame, threshold, ratio in automation if start <= frame < stop]
            for start, stop in cuts
        ])
    whole_pcm = b"".join(struct.pack("<ff", *samples) for samples in whole)
    split_pcm = b"".join(struct.pack("<ff", *samples) for samples in split)
    if len(whole) != end or whole_pcm != split_pcm:
        raise ValueError(f"The callback PCM extent or partitioning differs at {rate} Hz.")

    maximum = 0.0
    for frame, (left, right) in enumerate(split):
        release_elapsed = max(0, frame + 1 - release)
        envelope = exp(-release_elapsed / (5 * ten_ms))
        threshold_db = THRESHOLD_BEFORE_DB if frame < change else THRESHOLD_AFTER_DB
        gain = min(1, 10 ** (threshold_db / 40) / envelope ** 0.5)
        if not isfinite(left) or not isfinite(right):
            raise ValueError(f"Non-finite callback sample at {rate} Hz, frame {frame}.")
        error = max(abs(left - 0.5 * gain), abs(right + 0.25 * gain))
        if error > TOLERANCE:
            raise ValueError(f"Callback PCM differs at {rate} Hz, frame {frame}, absolute error {error:.9g}.")
        maximum = max(maximum, error)
    return {
        "sampleRateHz": rate, "frames": end, "curveChangeFrame": change, "detectorReleaseFrame": release,
        "releaseTimeFrames": 5 * ten_ms, "callbackFrames": [stop - start for start, stop in cuts],
        "maxAbsoluteError": maximum, "pcmSha256": sha256(split_pcm).hexdigest(),
    }


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("host", type=Path, help="Portable DSP CLAP reference host executable")
    parser.add_argument("module", type=Path, help="Portable DSP sidechain preview module")
    parser.add_argument("--rate", type=int, choices=RATES, action="append", help="Run the selected rates only")
    args = parser.parse_args()
    if not __debug__:
        parser.error("Run without Python optimization so the host protocol checks remain enabled.")
    try:
        host, module = args.host.resolve(strict=True), args.module.resolve(strict=True)
        paths = (host, module)
        identities = [host_artifact_identity(path) for path in paths]
        captures = [verify_rate(host, module, rate) for rate in sorted(set(args.rate or RATES))]
        if identities != [host_artifact_identity(path) for path in paths]:
            raise ValueError("The host or module changed during capture.")
    except (AssertionError, OSError, RuntimeError, ValueError) as error:
        parser.exit(1, f"Could not verify CLAP sidechain callback timing: {error}\n")
    print(json.dumps({
        "scope": "prepared-clap-reference-host-callback-pcm",
        "system": platform.system(), "architecture": platform.machine(),
        "host": identities[0], "module": identities[1], "absoluteTolerance": TOLERANCE,
        "captures": captures,
    }, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
