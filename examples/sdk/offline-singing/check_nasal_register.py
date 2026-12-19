"""Semitone sweep of native and explicitly mapped /mɯ/ in a two-voice phrase."""
from concurrent.futures import ProcessPoolExecutor
import csv
import hashlib
import math
from pathlib import Path
import sys

from check_nasal_core import compare, component, db, line, prepare, previous, samples


def generate(args):
    root, midi = args
    for mapped in (False, True):
        prepare((root, midi, mapped))
    print(midi, flush=True)


def metrics(job, pcm):
    start = job["phonemes"][-1]["startFrame"]-job["pcm"]["startFrame"]
    hz = 440*2**((job["notes"][-1]["midi"]-69)/12)
    x = pcm[start:start+960]
    # Hann taper reduces leakage from the rising fundamental into H2 and H3.
    window = [y*2*math.sin(math.pi*i/len(x))**2 for i, y in enumerate(x)]
    h1, h2, h3, h4 = [component(window, k*hz) for k in range(1, 5)]
    return (db(x), db(x[:480])-db(pcm[start-480:start]), h1, h3-h2, h4-h2)


def verify(root):
    rows = []
    for midi in range(69, 82):
        folder = root/str(midi)
        source = line("ɯ", midi)
        digest = hashlib.sha256(source).hexdigest()
        data = {}
        for singer, v, tag in (("extended", 0, ""), ("compact-unrounded", 1, ""), ("compact", 1, "-mapped")):
            jobs = [previous(folder/(label+tag), v) for label in ("before", "after")]
            old, new = [j for j, _, _ in jobs]
            assert old["sourceSha256"] == new["sourceSha256"] == digest
            assert new["notes"][-1]["midi"] == midi
            assert new["capabilities"]["engineId"].endswith("-nasalcore2/1")
            assert all(old[k] == new[k] for k in ("notes", "units", "phonemes", "pcm", "pitchCurves"))
            assert new["phonemes"][-1]["symbol"] == ("u" if tag else "ɯ")
            start = new["phonemes"][-1]["startFrame"]-new["pcm"]["startFrame"]
            a, b = [samples(pcm) for _, pcm, _ in jobs]
            assert len(a) == len(b) and a[:start] == b[:start]
            if midi == 69:
                assert a == b
            before, after = metrics(old, a), metrics(new, b)
            # Bound the added energy separately from the musical consonant-to-vowel step.
            assert abs(after[0]-before[0]) < .75 and after[2] >= before[2]-.01
            data[singer] = before, after
            rows.append((midi, singer, *(round(x, 4) for x in before+after)))
            if midi in (75, 77):
                compare(folder/f"{singer}.wav", (a, b))
        (folder/"song.ostf").write_bytes(source)
        if midi in (75, 77):
            compare(folder/"native-mapped.wav",
                    [samples(previous(folder/name, 1)[1]) for name in ("after", "after-mapped")])
        native, mapped = data["compact-unrounded"], data["compact"]
        gaps = [(a[3]-b[3], a[4]-b[4]) for a, b in zip(native, mapped)]
        assert max(map(abs, gaps[1])) > 6
        print(midi, "H3/H2, H4/H2", *(round(x, 2) for pair in gaps for x in pair))
    with (root/"register.csv").open("w", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(["midi", "singer"]+[label+"_"+metric for label in ("before", "after")
                        for metric in ("rms_dbfs", "step_db", "h1_dbfs", "h3_h2_db", "h4_h2_db")])
        writer.writerows(rows)
    for singer in ("extended", "compact-unrounded", "compact"):
        group = [row for row in rows if row[1] == singer]
        print(singer, "largest RMS change, max step, max H1 increase",
              max(abs(r[7]-r[2]) for r in group), max(r[8] for r in group), max(r[9]-r[4] for r in group))


if __name__ == "__main__":
    root = Path(sys.argv[1])
    root.mkdir(parents=True)
    with ProcessPoolExecutor(max_workers=3) as pool:
        list(pool.map(generate, [(root, midi) for midi in range(69, 82)]))
    verify(root)
