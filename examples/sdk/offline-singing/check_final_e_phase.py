"""Cross neighboring pitches with four glottal readout offsets for five /e/ cases."""
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from statistics import mean
import sys

from check_final_e_range import pair, metrics
from check_held_release import compare, encode


CASES = (("compact", 675), ("extended", 675), ("extended", 725),
         ("extended", 775), ("extended", 850))


def trial(args):
    root, output, name, ms, midi, quarter = args
    x, y = pair(root, name, midi, ms, phase=quarter/4)
    steps, shift = metrics(x, y, ms)
    compare(output/f"{name}-{ms}-{midi}-q{quarter}.wav", (x, y))
    return dict(profile=name, ms=ms, midi=midi, phase=quarter/4, steps=steps, maxLevelShift=shift)


def verify(root, output):
    output.mkdir(parents=True, exist_ok=False)
    tasks = [(root, output, name, ms, midi, q) for name, ms in CASES
             for midi in (56, 55, 57) for q in range(4)]
    rows = []
    with ProcessPoolExecutor(max_workers=3) as pool:
        for row in pool.map(trial, tasks):
            rows.append(row)
            if len(rows) % 4 == 0:
                group = rows[-4:]
                print(row["profile"], row["ms"], row["midi"],
                      [[round(v, 2) for v in r["steps"]] for r in group], flush=True)
    summarize(rows, output)


def summarize(rows, output):
    report = []
    for midi in (55, 56, 57):
        pairs = [r["steps"] for r in rows if r["midi"] == midi]
        assert len(pairs) == 4*len(CASES)
        # Within each matched group only the pulse readout offset varies.
        groups = [pairs[i:i+4] for i in range(0, len(pairs), 4)]
        spans = [[max(column)-min(column) for column in zip(*group)] for group in groups]
        reversals = sum(0 < sum(abs(b) < abs(a) for a, b in group) < 4 for group in groups)
        summary = dict(midi=midi, meanAbsoluteStep=[mean(map(abs, v)) for v in zip(*pairs)],
                       meanPhaseSpan=list(map(mean, zip(*spans))), reversals=reversals,
                       smaller=sum(abs(b) < abs(a) for a, b in pairs))
        report.append(summary)
        print(summary)
    assert max(r["maxLevelShift"] for r in rows) < 1.
    (output/"phase.json").write_bytes(encode(dict(rows=rows, summary=report)))


if __name__ == "__main__":
    verify(Path(sys.argv[1]), Path(sys.argv[2]))
