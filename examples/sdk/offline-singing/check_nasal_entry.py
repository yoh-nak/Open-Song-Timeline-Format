"""Check fast vowel-to-nasal closures in そのままに at 120 to 150 BPM."""
import base64
from copy import deepcopy
import json
from pathlib import Path
import sys
import tempfile

from check_nasal_flow import compare_windows, verify
from check_palatal_flow import samples
from check_short_tap import stream
from check_voice_choices import encode
from continuous import PROFILES, render


def difference(job, name, i, width):
    # Keep vowel onset, receiving note and both measurement windows fixed.
    windows = []
    for delta in (-1, 0):
        variant = deepcopy(job)
        events = variant["phonemes"]
        cut = events[i]["startFrame"]+width
        events[i]["endFrame"] = events[i+1]["startFrame"] = cut+delta
        assert events[i+1]["symbol"] in ("m", "n") and cut < events[i+1]["endFrame"]
        pos = cut-job["pcm"]["startFrame"]
        audio = render(variant, variant["capabilities"], PROFILES[name])["audio"]
        windows.append(samples(base64.b64decode(audio))[pos-480:pos+480])
    return compare_windows(*windows)


def phrase():
    song = json.loads(stream("そのままに", "ソノママニ", ("so", "no", "ma", "ma", "ni"),
                             (56, 48, 78, 78, 78, 0)))
    song["timeline"]["tempoChanges"][1]["bpm"] = 150
    return encode(song)


def check(root):
    verify(root, phrase(), difference, (3, 5, 7), 960, "nasalEntry", "nasalclose")


if __name__ == "__main__":
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        folder.mkdir(parents=True, exist_ok=False)
        check(folder)
    else:
        with tempfile.TemporaryDirectory() as folder:
            check(Path(folder))
