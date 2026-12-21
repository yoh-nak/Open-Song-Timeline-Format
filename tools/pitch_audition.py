# SPDX-License-Identifier: MIT
"""Repository-only listening evidence for the two pitch_session_demo fixtures."""
import argparse
import base64
from collections import Counter
import html
import io
import json
from pathlib import Path
import sys
import tempfile
import wave

EXAMPLES = Path(__file__).resolve().parents[1] / "sdk/portable-dsp/examples/c-api"
sys.path.insert(0, str(EXAMPLES))
from pitch_session import _document, _json, _require, _session, _sha

# Absolute source frames, exclusive end. Include context on both sides of edits.
TASKS = [
    ("transpose", "vocal", 54243, 87318, "移調 ｜ 実歌唱", "音程の方向と音色の変化"),
    ("vibrato", "controlled", 0, 18080, "ビブラート ｜ 制御音", "揺れの速さと深さ"),
    ("gap", "controlled", 13760, 28160, "無声音と未検出区間 ｜ 制御音", "人工ノイズと直後の無音への音漏れ"),
    ("edges", "controlled", 0, 32000, "編集境界 ｜ 制御音", "両端でのクリックや途切れ"),
    ("vocal-edges", "vocal", 52038, 88200, "編集境界 ｜ 実歌唱", "歌声の途中でのクリックや途切れ"),
]
VARIANTS = {"up": "＋200 cent", "down": "−200 cent", "ramp": "−100 → ＋100 → 0 cent"}
RATINGS = {"ok": "問題なし", "issue": "違和感あり", "unsure": "判断保留"}


def excerpt(raw, start, end):
    with wave.open(io.BytesIO(raw)) as src:
        _require(src.getnchannels() == 1 and src.getsampwidth() == 2
                 and 0 <= start < end <= src.getnframes(), "bad clip")
        src.setpos(start)
        pcm = src.readframes(end - start)
        _require(len(pcm) == 2 * (end - start), "truncated clip")
        buf = io.BytesIO()
        with wave.open(buf, "wb") as out:
            out.setparams(src.getparams())
            out.setnframes(end - start)
            out.writeframes(pcm)
        return buf.getvalue()


def prepare(directory):
    reference = _json(_document(EXAMPLES / "pitch_session_results.json"))
    bindings, clips = {}, {}
    with tempfile.TemporaryDirectory() as temp:
        for folder in ("controlled", "vocal"):
            root = directory / folder
            ref = reference[folder]
            with (root / "source.wav").open("rb") as stream:
                raw = stream.read(2 * ref["source"]["frames"] + 45)
            _require(_sha(raw) == ref["source"]["sha256"], "wrong source")
            source = Path(temp) / (folder + ".wav")
            source.write_bytes(raw)
            analysis = Path(temp) / (folder + ".json")
            _session(source, analysis, regions=ref["regions"])
            _require(_document(root / "analysis.json") == analysis.read_bytes(), "analysis mismatch")
            a, b = ref["regions"][0][0], ref["regions"][-1][1]
            curves = {"up": [[a, 200], [b, 200]], "down": [[a, -200], [b, -200]],
                      "ramp": [[a, -100], [(a+b)//2, 100], [b, 0]]}
            audio = {"source": raw}
            for key, expected in curves.items():
                curve = Path(temp) / "curve.json"
                curve.write_bytes(_document(root / (key + ".curve.json")))
                output = Path(temp) / (folder + key + ".wav")
                receipt = _session(source, analysis, curve=curve, destination=output)
                _require(_json(curve.read_bytes())["points"] == expected, "wrong curve label")
                saved = _json(_document(root / (key + ".receipt.json")))
                _require(json.dumps(saved, sort_keys=True) == json.dumps(receipt, sort_keys=True),
                         "receipt mismatch")
                audio[key] = output.read_bytes()
                with (root / (key + ".wav")).open("rb") as stream:
                    _require(stream.read(len(audio[key])+1) == audio[key], "render mismatch")
                bindings[folder + "/" + key] = receipt
            for task, group, start, end, *_ in TASKS:
                if group == folder:
                    for key, data in audio.items():
                        clips[task + "/" + key] = excerpt(data, start, end)
    return session_digest(bindings, clips, TASKS), clips


def session_digest(bindings, clips, tasks):
    manifest = dict(format="pitch-audition/1", renders=bindings, tasks=tasks,
                    variants=VARIANTS, ratings=RATINGS,
                    clips={k: _sha(v) for k, v in clips.items()})
    digest = _sha(json.dumps(manifest, sort_keys=True, separators=(",", ":")).encode())
    return digest


def check(raw, digest, tasks=TASKS):
    report = _json(raw)
    _require(isinstance(report, dict) and set(report) == {"format", "sessionSha256", "answers"}
             and report["format"] == "pitch-ratings/1" and report["sessionSha256"] == digest,
             "unbound or stale ratings")
    expected = {row[0] + "/" + key for row in tasks for key in VARIANTS}
    answers = report["answers"]
    _require(isinstance(answers, dict) and set(answers) == expected and
             all(isinstance(v, str) and v in RATINGS for v in answers.values()), "invalid ratings")
    counts = Counter(answers.values())
    return dict(sessionSha256=digest, counts={key: counts[key] for key in RATINGS},
                review=sorted(k for k, v in answers.items() if v != "ok"))


def page(digest, clips, tasks=TASKS):
    credits = _json(_document(EXAMPLES / "pitch_listen.json"))["credits"]
    data = {key: base64.b64encode(value).decode("ascii") for key, value in clips.items()}
    state = dict(sessionSha256=digest, tasks=tasks, variants=VARIANTS, ratings=RATINGS, audio=data)
    template = Path(__file__).with_suffix(".html").read_text("utf8")
    return template.replace("@CREDITS@", html.escape(credits)).replace(
        "@STATE@", json.dumps(state).replace("<", "\\u003c"))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--build", type=Path)
    mode.add_argument("--check", type=Path)
    args = parser.parse_args()
    try:
        digest, clips = prepare(args.directory)
        if args.build:
            content = page(digest, clips)
            with args.build.open("x", encoding="utf8", newline="\n") as stream:
                stream.write(content)
            print(digest, len(clips), "clips")
        else:
            print(json.dumps(check(_document(args.check), digest)))
    except (ValueError, OSError, KeyError, TypeError, wave.Error, EOFError, RecursionError) as exc:
        parser.exit(2, f"pitch audition: {exc}\n")
