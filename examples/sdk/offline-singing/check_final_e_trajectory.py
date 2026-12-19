"""Measure high/low balance over the entire 300 ms release, including the duet."""
from concurrent.futures import ProcessPoolExecutor
import json
from pathlib import Path
from statistics import mean
import sys

from check_final_e import balance, encode, read_stem


def trajectory(x):
    # Mono 48 kHz. Skip the declared 10 ms post-roll.
    values = [balance(x[j:j+2400]) for j in range(len(x)-14880, len(x)-2879, 480)]
    assert len(values) == 26
    moves = [abs(b-a) for a, b in zip(values, values[5:])]
    return dict(db=values, peak50=max(moves), mean50=mean(moves),
                variation=sum(abs(b-a) for a, b in zip(values, values[1:])))


def measure(path):
    x = read_stem(path)
    n, extra = divmod(len(x)-24000, 2)
    assert not extra and n >= 14880 and not any(x[n:-n])
    return dict(file=path.name, off=trajectory(x[:n]), on=trajectory(x[-n:]))


def chart(rows):
    """Plot the matched phrase trajectories at their window centers."""
    svg = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 480">',
           '<title>Final /e/ · high/low power ratio · dB</title>',
           '<rect width="760" height="480" fill="#fafbfc"/>',
           '<g font-family="sans-serif" font-size="15" fill="#233643">',
           '<text x="24" y="26">≥ 1800 Hz / &lt; 1800 Hz · dB</text>',
           '<text x="510" y="26" fill="#a54821">– – off</text>',
           '<text x="636" y="26" fill="#006a75">━━ on</text>']
    for index, row in enumerate(rows):
        top = 66+205*index
        svg.append(f'<text x="24" y="{top-12}" font-weight="bold">{row["file"]}</text>')
        for db in range(-36, -15, 5):
            y = top+(-16-db)*7
            svg.append(f'<path d="M72 {y}H722" stroke="#cedae0"/>')
            svg.append(f'<text x="30" y="{y+5}">{db}</text>')
        for j in range(0, 26, 5):
            svg.append(f'<text x="{72+j*26}" y="{top+162}" text-anchor="middle">{10*j-275}</text>')
        for key, color, dash in (("off", "#a54821", "7 4"), ("on", "#006a75", "none")):
            points = " ".join(f"{72+j*26},{top+(-16-db)*7:.2f}"
                              for j, db in enumerate(row[key]["db"]))
            svg.append(f'<polyline points="{points}" stroke="{color}" stroke-width="2.8" '
                       f'stroke-dasharray="{dash}" fill="none"/>')
    svg.append('<text x="397" y="467" text-anchor="middle">ms</text></g></svg>')
    return "\n".join(svg)+"\n"


def verify(phase, sources, output):
    rows = json.loads((phase/"phase.json").read_bytes())["rows"]
    files = [phase/f"{r['profile']}-{r['ms']}-{r['midi']}-q{round(4*r['phase'])}.wav"
             for r in rows]
    assert len(set(files)) == len(files) == 60
    with ProcessPoolExecutor(max_workers=3) as pool:
        probes = list(pool.map(measure, files))
    summary = {}
    for key in ("peak50", "mean50", "variation"):
        pairs = [(r["off"][key], r["on"][key]) for r in probes]
        summary[key] = dict(means=list(map(mean, zip(*pairs))),
                            smaller=sum(b < a for a, b in pairs))
    print(summary)
    phrases = [measure(sources/f"{stem}.wav") for stem in ("lead", "duet")]
    print([(r["file"], r["off"]["peak50"], r["on"]["peak50"]) for r in phrases])
    output.mkdir(parents=True, exist_ok=False)
    (output/"trajectory.svg").write_text(chart(phrases), encoding="utf-8")
    (output/"trajectory.json").write_bytes(encode(dict(summary=summary, phase=probes,
                                                       phrases=phrases)))


if __name__ == "__main__":
    verify(*(Path(p) for p in sys.argv[1:]))
