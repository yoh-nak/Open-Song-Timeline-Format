"""Measure anticipatory edits against independently rendered stems."""
import base64
from copy import deepcopy
import json
from pathlib import Path
import sys
import tempfile
from unittest.mock import patch

from check_continuous import COMMAND, example, mix
from negotiate import exchange, run
from ostf_sdk._singing_checkpoints import _resume
from reuse import previous

ENGINE = COMMAND + ["--anticipate"]


def change_vowel(score, index, text, kana, ipa):
    unit = score["lyrics"]["units"][index]
    unit.update(text=text, pronunciation=kana)
    unit["phonetics"][0]["symbols"] = [ipa]
    score["lyrics"]["phrases"][0]["text"] = "".join(u["text"] for u in score["lyrics"]["units"])
    for track in score["tracks"]:
        for event in track["clips"][0]["vocalPerformances"][0]["phonemeEvents"]:
            if event["unitId"] == unit["id"]:
                event["symbol"] = ipa


def verify(root):
    score = example()

    def save(label, prior=None, engine=ENGINE):
        source = json.dumps(score, ensure_ascii=False, indent=2).encode()
        (root / (label + ".ostf")).write_bytes(source)
        return run(source, root / label, engine, strict=True, reuse=prior)

    original = root / "original"
    save("original")
    mix(original)
    baseline = save("no-ahead", original, COMMAND)
    assert all(r["mode"] == "full" for r in baseline)
    mix(root / "no-ahead")
    for index in range(2):
        _, a, _ = previous(original, index)
        _, b, _ = previous(root / "no-ahead", index)
        edge = (60000 - 21000 - 1440) * 2
        assert a[:edge] == b[:edge] and a[edge:edge+2880] != b[edge:edge+2880]

    for label, parent, onset, resume in [("vowel", "original", 156000, 108000),
                                         ("ending", "vowel", 204000, 156000)]:
        if label == "vowel":
            change_vowel(score, 3, "え", "エ", "e")
        else:
            change_vowel(score, 4, "あ", "ア", "a")
        prior = root / parent
        results = save(label, prior)
        controls = save("full-" + label)
        mix(root / label)
        for i, result in enumerate(results):
            left = onset - 1440
            assert result["mode"] == "partial" and result["resumedAt"] == resume
            assert result["verifiedOverlapFrames"] == left-resume
            assert result["replacedFrames"] == [left, 252480]
            assert result["checkpoints"] == controls[i]["checkpoints"]
            assert result["renderSha256"] == controls[i]["renderSha256"]
            assert (root / label / f"{i}.wav").read_bytes() == (root / ("full-"+label) / f"{i}.wav").read_bytes()
            _, old, _ = previous(prior, i)
            _, new, _ = previous(root / label, i)
            first = 21000 + next(j for j, (x, y) in enumerate(zip(old, new)) if x != y)//2
            assert left <= first < onset
            print(label, i, "first changed frame", first, "before onset by", onset-first,
                  "verified overlap", left-resume, "WAV and states identical")

    # The declared lookahead may span more than one event. At an exact
    # boundary the checkpoint taken before that boundary is still valid.
    old, _, states = previous(original, 0)
    job, _, _ = previous(root / "vowel", 0)
    for ahead, expected in [(48000, 108000), (48001, 102000), (96000, 60000)]:
        a, b = deepcopy(old), deepcopy(job)
        for r in (a, b):
            r["capabilities"]["timing"]["lookaheadFrames"] = ahead
        assert _resume(a, b, states)[0]["resume"]["frame"] == expected
    early = deepcopy(old)
    early["notes"][0]["midi"] += 1
    assert _resume(old, early, states) is None

    def corrupt(command, message):
        reply = exchange(command, message)
        if message["operation"] == "render":
            pcm = bytearray(base64.b64decode(reply["audio"]))
            pcm[128] ^= 1
            reply["audio"] = base64.b64encode(pcm).decode()
        return reply

    with patch("negotiate.exchange", side_effect=corrupt):
        try:
            save("damaged", root / "vowel")
        except ValueError as exc:
            assert "checkpoint overlap" in str(exc) and not (root / "damaged").exists()
        else:
            raise AssertionError("mismatched overlap accepted")


if __name__ == "__main__":
    if len(sys.argv) == 2:
        root = Path(sys.argv[1])
        root.mkdir(parents=True, exist_ok=False)
        verify(root)
    else:
        with tempfile.TemporaryDirectory() as tmp:
            verify(Path(tmp))
