"""Terminal glottal pitch on either side of the 600 ms vibrato threshold."""
import base64
from concurrent.futures import ProcessPoolExecutor
from copy import deepcopy
import json
import math
from pathlib import Path
import sys

from check_breath_tail import FLAGS, compare, db, encode, previous, pulse_positions, read_stem, samples, score, slower, take
from check_stop_ending import suffix
from check_s_inflection import pitch_error
from continuous import PROFILES, render

CADENCE = FLAGS+["--smooth-cadence"]


def prepare(args):
    base, folder = args
    source = slower() if folder.name.startswith("slow") else score()
    modes = take(source, folder, CADENCE, folder.name.endswith("swap"), base)
    assert modes == ["full", "full"]


def pitch(part, pcm, singer):
    positions = pulse_positions(part, pcm, singer)
    hz = 440*2**((part["notes"][-1]["midi"]-69)/12)
    return [1200*math.log2(((b-a) % 1)*48000/hz)
            for a, b in zip(positions, positions[1:part["pcm"]["frameCount"]])]


def boundary(part, singer):
    # Renderer-only frame test. Keep the checkpoint and change the last gate
    # by one frame at each threshold, independent of score tick rounding.
    for threshold in (19200, 28800):
        paths = []
        for length in (threshold-1, threshold, threshold+1):
            probe = deepcopy(part)
            stop = probe["pcm"]["startFrame"]+length
            probe["pcm"]["frameCount"] = length
            probe["phonemes"][-1]["endFrame"] = probe["notes"][-1]["endFrame"] = stop
            reply = render(probe, probe["capabilities"], PROFILES[singer])
            paths.append(pitch(probe, base64.b64decode(reply["audio"]), singer))
        error = max(max(abs(a-b) for a, b in zip(left, right)) for left, right in zip(paths, paths[1:]))
        print("boundary", singer, threshold, error, flush=True)
        assert error < .02


def verify(args):
    base, folder = args
    singers = ("compact", "extended") if folder.name.endswith("swap") else ("extended", "compact")
    for v, singer in enumerate(singers):
        old, raw, before = previous(base, v)
        job, pcm, points = previous(folder, v)
        assert job["capabilities"]["smoothCadence"] and job["requestId"] != old["requestId"]
        assert all(old[k] == job[k] for k in ("notes", "pitchCurves", "phonemes", "pcm", "tempos"))
        assert before == points and len(raw) == len(pcm)
        start = points[-1]["frame"]-job["pcm"]["startFrame"]
        assert raw[:2*(start+12480)] == pcm[:2*(start+12480)]
        part = suffix(job, points[-1], len(points)-1)
        original = suffix(old, before[-1], len(before)-1)
        dry = pitch(original, raw[2*start:], singer)
        wet = pitch(part, pcm[2*start:], singer)
        assert all(b <= a+.00001 for a, b in zip(wet[-4320:], wet[-4319:]))
        assert -24.01 <= wet[-1] < -22
        print(folder.name, singer, len(wet)+1, round(dry[-5280], 2), round(wet[-5280], 2),
              round(wet[-1], 2), flush=True)
        # Also estimate pitch from emitted PCM in 30 ms windows, before
        # excitation drops too far for a reliable period estimate.
        x = samples(pcm)
        end = job["pcm"]["frameCount"]
        estimates = [pitch_error(x, end-ms*48, job["notes"][-1]["midi"]) for ms in (125, 90, 60, 42)]
        assert all(a > b for a, b in zip(estimates, estimates[1:]))
        assert -26 < estimates[-1] < -18
        if folder.name == "lead":
            boundary(part, singer)
    for label, wav in (("lead", "0.wav"), ("lower", "1.wav"), ("duet", "mix.wav")):
        pair = [read_stem(path/wav) for path in (base, folder)]
        target = folder/(label+".wav")
        compare(target, pair)
        ab = read_stem(target)
        n = len(pair[0])
        assert abs(db(ab[:n])-db(ab[-n:])) < .001


def authored(base, root):
    data = json.loads(slower())
    clip = data["tracks"][0]["clips"][0]
    note = clip["notes"][-1]
    start = note["start"]
    clip["vocalPerformances"][0]["pitchCurves"].append(dict(
        id=note["id"]+".ending", targetNoteId=note["id"], unit="cents", interpolation="linear",
        points=[dict(at=start, value=0), dict(at=start+600, value=-35), dict(at=start+950, value=15)]))
    source = encode(data)
    (root/"authored.ostf").write_bytes(source)
    for dest, flags, reuse in (("before", FLAGS, base/"slow"), ("partial", CADENCE, root/"slow")):
        modes = take(source, root/dest, flags, False, reuse)
        assert modes == ["partial", "reused"]
    take(source, root/"fresh", CADENCE, False)
    for voice in (0, 1):
        assert previous(root/"partial", voice) == previous(root/"fresh", voice)
    assert previous(root/"before", 0)[1] == previous(root/"fresh", 0)[1]
    assert previous(root/"fresh", 0)[1] != previous(root/"slow", 0)[1]
    assert (root/"partial/mix.wav").read_bytes() == (root/"fresh/mix.wav").read_bytes()


def check(base, root):
    root.mkdir(parents=True, exist_ok=False)
    cases = [(base/name, root/name) for name in ("lead", "swap", "slow", "slow-swap")]
    with ProcessPoolExecutor(max_workers=2) as pool:
        list(pool.map(prepare, cases))
        list(pool.map(verify, cases))
    authored(base, root)


if __name__ == "__main__":
    check(Path(sys.argv[1]), Path(sys.argv[2]))
