# SPDX-License-Identifier: MIT
"""Replay all directed singing pairs with the optional pinned environment."""
from contextlib import redirect_stderr, redirect_stdout
from hashlib import sha256
from io import StringIO
from itertools import permutations
import json
from pathlib import Path
from tempfile import TemporaryDirectory

from ostf_sdk._note_exchange import from_core, to_core
from ostf_sdk.convert_cli import main

FORMATS = ("svp", "vsqx", "vpr", "ustx", "vsq", "ust")
SCORE = Path(__file__).parent / "singing/voices.ostf"


def run(src, dst, *args, reject=None):
    out, err = StringIO(), StringIO()
    with redirect_stdout(out), redirect_stderr(err):
        code = main(["convert-vocal", str(src), str(dst), *args])
    if reject:
        assert code == 1 and reject in err.getvalue() and not dst.exists(), (src, dst, err.getvalue())
        return
    assert code == 0, (src, dst, err.getvalue())
    return json.loads(out.getvalue())


def exchange(src, dst, count):
    original = src.read_bytes()
    before = run(src, dst, "--preview")
    assert not before["written"] and not dst.exists()
    saved = run(src, dst, "--approve", before["approval"])
    assert saved["projectionChecked"] and saved["written"] and saved["notes"] == count
    assert saved["projectionSha256"] == before["projectionSha256"]
    assert saved["sourceSha256"] == sha256(original).hexdigest()
    assert saved["outputSha256"] == sha256(dst.read_bytes()).hexdigest()
    assert src.read_bytes() == original
    return saved


def notes(path):
    song = from_core(path.read_bytes(), True)
    return [[(n["start"], n["end"], n["pitch"], n["lyric"]) for n in t["notes"]] for t in song["tracks"]]


def check(folder):
    # Separate kana fixture for the two legacy encodings. Never edit the source.
    song = from_core(SCORE.read_bytes(), True)
    for track in song["tracks"]:
        for n, text in zip(track["notes"], "あいうえおかきく", strict=True):
            n["lyric"] = text
    trio = folder / "trio.ostf"
    trio.write_bytes(to_core(song, True))
    song["tracks"] = song["tracks"][:1]
    solo = folder / "solo.ostf"
    solo.write_bytes(to_core(song, True))
    run(SCORE, folder / "multi.ust", "--preview", reject="one voice")
    run(SCORE, folder / "mixed.vsq", "--preview", reject="Shift_JIS")
    inputs = {}
    solo_digests = set()
    mixed_digests = set()
    for ext in FORMATS:
        src = solo if ext == "ust" else trio if ext == "vsq" else SCORE
        count = 8 if ext == "ust" else 24
        dest = folder / ("project." + ext)
        restored = folder / (ext + ".ostf")
        sent = exchange(src, dest, count)
        back = exchange(dest, restored, count)
        assert sent["projectionSha256"] == back["projectionSha256"]
        if ext in FORMATS[:4]:
            mixed_digests.add(sent["projectionSha256"])
        assert notes(src) == notes(restored)
        print("PASS Core", ext, count, flush=True)
        inputs[ext] = folder / ("voice." + ext)
        solo_digests.add(exchange(solo, inputs[ext], 8)["projectionSha256"])
    expected = notes(solo)
    for a, b in permutations(FORMATS, 2):
        out = folder / (a + "-to." + b)
        restored = folder / (a + "-" + b + ".ostf")
        solo_digests.add(exchange(inputs[a], out, 8)["projectionSha256"])
        solo_digests.add(exchange(out, restored, 8)["projectionSha256"])
        assert len(solo_digests) == 1, (a, b)
        assert notes(restored) == expected, (a, b)
    print("PASS 30 directed pairs, solo kana, 8 notes each")
    for a, b in permutations(FORMATS[:4], 2):
        out = folder / ("mixed-" + a + "." + b)
        restored = folder / ("mixed-" + a + "-" + b + ".ostf")
        mixed_digests.add(exchange(folder / ("project." + a), out, 24)["projectionSha256"])
        mixed_digests.add(exchange(out, restored, 24)["projectionSha256"])
        assert len(mixed_digests) == 1, (a, b)
        assert notes(restored) == notes(SCORE), (a, b)
    print("PASS 12 directed pairs, mixed lyrics, 3 tracks, 24 notes each")


if __name__ == "__main__":
    with TemporaryDirectory() as tmp:
        check(Path(tmp))
