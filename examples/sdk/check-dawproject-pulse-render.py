# SPDX-License-Identifier: MIT
"""Check a stereo pulse render of two reviewed DAWproject tracks before and after reopen."""

from argparse import ArgumentParser
from fractions import Fraction
from importlib import import_module
import json
from pathlib import Path
import sys

REOPEN = import_module("check-dawproject-reopen")
sys.path.insert(0, str(Path(__file__).with_name("musicxml-playback")))
PULSE = import_module("check_notation_daw_playback")


def verify(directory, before, after, sample_rate, left, right):
    if type(sample_rate) is not int or sample_rate <= 0:
        raise ValueError("Expected a positive WAVE sample rate")
    project = REOPEN.verify(directory, reviewed_score=True)
    review = json.loads(REOPEN.read_bounded(directory / "review.json", REOPEN.EXPORT.LIMITS.max_archive_bytes))
    route = {"sourceTrackId": left, "isolatedTrackId": right}
    if not any(all(row[key] == value for key, value in route.items())
               for row in review.get("overlapRouting", {}).get("routes", [])):
        raise ValueError("Choose an isolated route with its source on the left and its extra track on the right")
    channels = (left, right)
    onsets = {track["trackId"]: sorted((note["start"], note["pitch"]) for note in track["notes"])
              for track in review["tracks"] if track["trackId"] in channels}
    if any(not onsets[identifier] for identifier in channels):
        raise ValueError("Both rendered channels require score notes")
    scale = Fraction(60 * sample_rate, review["ppq"]) / Fraction(str(review["tempo"]))

    def to_frame(tick):
        return int(scale * tick + Fraction(1, 2))

    frames = to_frame(review["durationTicks"])
    if any(len({to_frame(tick) for tick, _ in rows}) != len(rows) for rows in onsets.values()):
        raise ValueError("The pulse fixture requires distinct onset frames on each channel")
    captures = {}
    for phase, path in zip(REOPEN.PHASES, (before, after), strict=True):
        data = REOPEN.read_bounded(path, min(frames * 8 + 1_000_000, 64_000_000))
        pcm = PULSE.check_pcm(data, onsets, frames, to_frame, phase, sample_rate, tracks=channels)
        captures[phase] = {"wav": REOPEN.identity(data), "pcm24": REOPEN.identity(pcm)}
    if captures["before"]["pcm24"] != captures["after"]["pcm24"]:
        raise ValueError("Stereo PCM differs after reopening")
    return {"scope": "reviewed-dawproject-pulse-onset-reopen", "dawproject": project["dawproject"],
            "sampleRate": sample_rate, "frameCount": frames,
            "channels": [{"trackId": identifier, "onsets": [[to_frame(tick), pitch] for tick, pitch in onsets[identifier]]}
                         for identifier in channels], "captures": captures}


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("reopen_capture", type=Path)
    parser.add_argument("before_wav", type=Path)
    parser.add_argument("after_wav", type=Path)
    parser.add_argument("--sample-rate", type=int, required=True)
    parser.add_argument("--left-track", required=True)
    parser.add_argument("--right-track", required=True)
    args = parser.parse_args()
    try:
        print(json.dumps(verify(args.reopen_capture, args.before_wav, args.after_wav,
                                args.sample_rate, args.left_track, args.right_track), indent=2))
    except (KeyError, OSError, TypeError, ValueError, REOPEN.EXPORT.SdkError) as error:
        parser.exit(1, f"{error}\n")
