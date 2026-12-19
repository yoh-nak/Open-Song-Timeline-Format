"""Verify the two first-hearing forms without collecting listener answers."""
import base64
import io
import json
from pathlib import Path
import sys
import wave

from first_hearing import digest, normalize, previous, rms, samples, score, summarize


def verify(root):
    key = json.loads((root/"key.json").read_bytes())
    seen = set()
    for form in ("A", "B"):
        html = (root/f"{form}.html").read_text(encoding="utf8")
        clips = json.loads(html.split('id="trials">', 1)[1].split("</script>", 1)[0])
        trials = key["forms"][form]
        assert len(clips) == 8 and sorted(t["index"] for t in trials) == list(range(8))
        for direction in (0, 1):
            assert sum(t["profile"] == "compact" for t in trials if t["index"]//4 == direction) == 2
        answers, titles = [], set()
        for clip, trial in zip(clips, trials, strict=True):
            assert set(clip) == {"sha256", "wav"}
            raw = base64.b64decode(clip["wav"], validate=True)
            sha = digest(raw)
            assert sha == clip["sha256"] == trial["sha256"] and sha not in seen
            seen.add(sha)
            with wave.open(io.BytesIO(raw)) as stream:
                assert stream.getparams()[:4] == (1, 2, 48000, 65280)
                assert abs(rms(samples(stream.readframes(65280)))-key["rms"]) < 1
            idx = trial["index"]
            title = json.loads(score(idx))["song"]["title"]
            assert title not in html and title not in titles
            titles.add(title)
            job, _, _ = previous(root/f"{idx}-{trial['profile']}", 0)
            assert len(job["phonemes"]) == 14 and not job["unsupported"]
            assert [t["bpm"] for t in job["tempos"]] == [120, 100]
            assert {u["phonetics"][0]["language"] for u in job["units"]} == {"ja", "es"}
            answers.append(dict(sha256=sha, plays=0, locked=False, first=None, repeat=None))
        blank = summarize(root, answers)
        assert all(c["unanswered"] == 8 for c in blank["counts"].values())
        answers[0].update(plays=2, locked=True, first="test", repeat=blank["trials"][0]["expected"])
        answers[1].update(plays=1, locked=True, first=blank["trials"][1]["expected"])
        counts = summarize(root, answers)["counts"]
        assert counts["firstMatch"] == dict(answered=2, exact=1, unanswered=6)
        assert counts["repeatMatch"] == dict(answered=1, exact=1, unanswered=7)
        for change in (dict(sha256="bad"), dict(locked=False), dict(plays=1), dict(plays=True)):
            try:
                summarize(root, [dict(answers[0], **change), *answers[1:]])
            except ValueError:
                continue
            raise AssertionError(change)
    for a, b in zip(key["forms"]["A"], key["forms"]["B"], strict=True):
        assert a["index"] == b["index"] and a["profile"] != b["profile"]
    assert normalize("カゼ、Mi casa") == normalize("かぜ mi CASA")
    assert normalize("si") != normalize("sí")
    print("16 different clips, two balanced forms, blank and in-memory scoring checks passed")


if __name__ == "__main__":
    verify(Path(sys.argv[1]))
