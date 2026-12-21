# SPDX-License-Identifier: MIT
"""Internal PCM16 boundary experiment. Does not change pitch-render-v1."""
import argparse
import base64
import html
import io
import json
import math
from pathlib import Path
import struct
import wave

from pitch_audition import EXAMPLES, excerpt
from pitch_session import _analyze, _render, _require, _sha
from pitch_vocal_audition import measure

RATE = 44100
EDGE = RATE // 100
GUARD = math.ceil(RATE / 40)


def peak(samples, width):
    return max(abs(samples[i] - samples[i-1]) for i in range(1, width+1))


def energy(samples):
    return sum(v*v for v in samples[1:EDGE+1])


def blend(source, edited, strength):
    # Index 0 is the unchanged sample just outside this end of the selection.
    result = list(edited)
    for i in range(1, EDGE+1):
        mix = strength / 16 * (1 + math.cos(math.pi * (i-1) / EDGE)) / 2
        result[i] = round(edited[i] + mix * (source[i] - edited[i]))
    return result


def protect(source, edited):
    _require(len(source) == len(edited) == GUARD+1 and source[:2] == edited[:2], "bad join")
    limit = peak(source, EDGE)
    original_energy = energy(edited)
    if peak(edited, EDGE) > limit and original_energy:
        for strength in range(1, 17):
            trial = blend(source, edited, strength)
            if peak(trial, EDGE) > limit or peak(trial, GUARD) > peak(edited, GUARD):
                continue
            power = energy(trial)
            if power and abs(10 * math.log10(power / original_energy)) <= 0.25:
                return trial, strength
    return edited, 0


def compare(x, y):
    _require(len(x) == len(y) and len(x) >= 2*(GUARD+1), "overlapping edges")
    output, details = list(y), []
    for side in (1, -1):
        indices = range(GUARD+1) if side == 1 else range(len(x)-1, len(x)-GUARD-2, -1)
        source, base = [[data[i] for i in indices] for data in (x, y)]
        trial, strength = protect(source, base)
        for i, value in zip(indices, trial):
            output[i] = value
        levels = [energy(v) for v in (base, trial)]
        details.append(dict(steps16=strength, peak10=[peak(v, EDGE) for v in (source, base, trial)],
                            peak25=[peak(v, GUARD) for v in (base, trial)],
                            deltaDb=round(10*math.log10(levels[1]/levels[0]), 4) if strength else 0))
    return output, details


def audition(raw, a, b, versions, credits):
    body = ['<!doctype html><html lang="ja"><meta charset="utf-8"><title>OSTF | f2 +200</title>',
            '<style>body{max-width:680px;margin:5% auto;padding:16px;font:17px/1.6 system-ui;'
            'background:#f4f6ef;color:#123b36}audio{width:100%}small{overflow-wrap:anywhere}</style>',
            '<h1>実歌唱 f2 ｜ ＋200セント</h1><p>低音量で、0.25秒と約0.425秒の継ぎ目、'
            '音量の落ち込み、音色の違いを比較してください。自動での評価・送信はありません。</p>']
    for title, data in versions:
        pcm = struct.pack(f"<{b-a}h", *data)
        wav = raw[:44+2*a] + pcm + raw[44+2*b:]
        clip = excerpt(wav, a-RATE//4, b+RATE//4)
        body.append(f'<h2>{title}</h2><audio controls src="data:audio/wav;base64,'
                    + base64.b64encode(clip).decode() + '"></audio>')
    return '\n'.join(body) + '<p><small>' + html.escape(credits) + '</small></p></html>'


def save_replay(directory, name, raw, analysis, edit, a, b, pcm, protected, details):
    """Keep the exact inner JSON bytes and both output identities in a local test record."""
    final = struct.pack(f"<{b-a}h", *protected[1:-1])
    start, stop = 44 + 2*a, 44 + 2*b

    def wav_hash(data):
        return _sha(raw[:start] + data + raw[stop:])

    record = dict(format="pitch-edge-replay/1", policy="cosine-441-1103-16-025/1",
                  analysis=analysis, curve=json.dumps(edit, indent=2) + "\n",
                  baselineSha256=wav_hash(pcm), steps16=[end["steps16"] for end in details],
                  selectionSha256=_sha(final), wavSha256=wav_hash(final))
    data = json.dumps(record, separators=(",", ":")).encode()
    with (directory / (name + ".json")).open("xb") as stream:
        stream.write(data)
    return _sha(data)


def run(directory, sessions=None):
    fixtures = json.loads((EXAMPLES / "pitch_listen.json").read_bytes())
    reference = json.loads(Path(__file__).with_name("pitch_vocal_results.json").read_bytes())["results"]
    results, preview = {}, None
    for row in fixtures["results"]:
        if row["cents"] != 200:
            continue
        name = row["file"].split("_")[0]
        a, b = reference[name]["rangeFrames"]
        with (directory / row["file"]).open("rb") as f:
            raw = f.read(45 + 2*row["inputFrames"])
        _require(_sha(raw) == row["sourceSha256"], "wrong recording")
        with wave.open(io.BytesIO(raw)) as f:
            _require(f.getparams()[:3] == (1, 2, RATE) and len(raw) == 44+2*f.getnframes(),
                     "unexpected PCM format")
            f.setpos(a-1)
            x = list(struct.unpack(f"<{b-a+2}h", f.readframes(b-a+2)))
        identity = dict(sha256=row["sourceSha256"], sampleRateHz=RATE, frames=row["inputFrames"])
        info = _analyze(x[1:-1], identity, [[a, b, "mono"]])
        analysis = json.dumps(info, indent=2, allow_nan=False) + "\n"
        digest = _sha(analysis.encode())
        for key, cents in (("up", 200), ("down", -200), ("ramp", None)):
            points = ([[a, cents], [b, cents]] if cents is not None else
                      [[a, -100], [(a+b)//2, 100], [b, 0]])
            edit = dict(format="pitch-curve-v1", analysisSha256=digest, points=points)
            pcm, spans = _render(x[1:-1], info, digest, edit)
            _require(spans == [[a, b, "voiced"]], "not fully voiced")
            y = [x[0], *struct.unpack(f"<{b-a}h", pcm), x[-1]]
            z, details = compare(x, y)
            expected = reference[name][key]
            _require([[end["peak10"][i] for end in details] for i in (0, 1)]
                     == expected["edgePeakStepsPCM16"], "baseline drift")
            _require(z[:2] == x[:2] and z[-2:] == x[-2:] and z[EDGE+1:-EDGE-1] == y[EDGE+1:-EDGE-1],
                     "unexpected change outside edge bands")
            record = dict(edges=details, changedFrames=sum(i != j for i, j in zip(y, z)),
                          pcmSha256=_sha(struct.pack(f"<{b-a}h", *z[1:-1])))
            if cents is not None:
                windows = [dict(r, startFrame=r["startFrame"]-a+1,
                                endFrameExclusive=r["endFrameExclusive"]-a+1) for r in info["windows"]]
                measured = measure(z, windows, cents)
                _require(measured["errorsCents"] == expected["errorsCents"], "interior pitch drift")
                record.update(measured)
            if sessions is not None:
                record["replaySha256"] = save_replay(
                    sessions, name + "-" + key, raw, analysis, edit, a, b, pcm, z, details)
            results[name + "/" + key] = record
            if name == "f2" and key == "up":
                preview = audition(raw, a, b, [("原音", x[1:-1]), ("現行版", y[1:-1]),
                                             ("境界処理の試作版", z[1:-1])], fixtures["credits"])
    _require(len(results) == 12 and preview, "missing cases")
    return results, preview


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument("--preview", type=Path)
    parser.add_argument("--sessions", type=Path, help="new directory for experimental replay files")
    args = parser.parse_args()
    try:
        if args.sessions is not None:
            args.sessions.mkdir()
        records, content = run(args.directory, args.sessions)
        if args.sessions is not None:
            with (args.sessions / "measurements.json").open("x", encoding="utf8", newline="\n") as index:
                json.dump(records, index, indent=2)
        print(json.dumps(records), flush=True)
        if args.preview:
            with args.preview.open("x", encoding="utf8") as stream:
                stream.write(content)
    except (ValueError, OSError) as exc:
        parser.exit(2, f"pitch edges: {exc}\n")
