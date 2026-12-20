"""Switch a bilingual duet from explicit approximation back to native IPA."""
import secrets
import sys
from pathlib import Path
from negotiate import UnsupportedPhonemes
from check_rest_close_tail import blind, check_pack, check_page, page, take
import json
from check_rest_close_tail import command, encode, run, score, previous, same, samples, db


def source():
    data = json.loads(score("u"))
    unit = data["lyrics"]["units"][11]
    unit.update(text="ぬ", pronunciation="ぬ")
    unit["phonetics"][0].update(language="ja", symbols=["n", "ɯ"])
    for track in data["tracks"]:
        track["clips"][0]["vocalPerformances"][0]["phonemeEvents"][23]["symbol"] = "ɯ"
    phrase = data["lyrics"]["phrases"][0]
    data["song"]["title"] = phrase["text"] = phrase["text"].replace("mi mi mi nu,", "mi mi mi ぬ,")
    return encode(data)


def engine(name):
    return command(name, True) + [
        "--low-i-body", "--bend-i-body", "--brief-mi-closure", "--extend-mi-closure",
        "--slide-mi-closure", "--long-falling-no", "--no-arrival", "--breath-tail",
        "--medium-breath-tail", "--rest-close-tail"]


def policy(data):
    plans = run(data, None, engine("compact"), inspect_only=True)
    for track, plan in zip(("lead", "lower"), plans, strict=True):
        issue, = plan["phonemeIssues"]
        event, = issue["events"]
        assert issue["language"] == "ja" and issue["sourceSymbols"] == ["n", "ɯ"]
        assert issue["text"] == issue["pronunciation"] == "ぬ"
        assert issue["noAlternativeReason"] == "no-compatible-variant"
        assert event["eventId"] == track+".11.p1" and event["noteId"] == track+".11"
        assert (event["startFrame"], event["endFrame"]) == (160200, 171840)
    key = plans[0]["capabilities"]["engineId"]
    return encode({"format": "ipa-map/1", "engines": {
        key: [{"language": "ja", "from": "ɯ", "to": "u"}]}})


def render(root):
    data = source()
    rules = policy(data)
    root.mkdir(parents=True)
    (root/"duet.ostf").write_bytes(data)
    (root/"map.json").write_bytes(rules)
    for label, profile, prior in (
        ("mapped", "compact", None),
        ("native", "compact-unrounded", "mapped"),
        ("fresh", "compact-unrounded", None),
        ("before", "compact-unrounded", None),
        ("extended", "extended", "native"),
        ("extended-before", "extended", None),
    ):
        cmd = engine(profile)
        if label.endswith("before"):
            cmd = cmd[:-1]
        reports = run(data, root/label, cmd, strict=True, mix=True,
                      reuse=root/prior if prior else None, ipa_map=rules if label != "fresh" else None)
        print(label, [r["mode"] for r in reports], flush=True)


def verify(root):
    data = (root/"duet.ostf").read_bytes()
    assert data == source() and (root/"map.json").read_bytes() == policy(data)
    wrong = json.loads(policy(data))
    for rules in wrong["engines"].values():
        rules[0]["language"] = "es"
    plans = run(data, None, engine("compact"), inspect_only=True, ipa_map=encode(wrong))
    assert all([item["symbol"] for item in p["unsupported"]] == ["ɯ"] for p in plans)
    blocked = root/"blocked"
    try:
        run(data, blocked, engine("compact"), strict=True, reuse=root/"native")
    except UnsupportedPhonemes:
        assert not blocked.exists()
    else:
        raise AssertionError("unsupported vowel rendered without a policy")
    same(root/"native", root/"fresh")
    for voice in (0, 1):
        ref, approx, _ = previous(root/"mapped", voice)
        for label in ("mapped", "native", "extended"):
            folder = root/label
            report = json.loads((folder/f"{voice}.report.json").read_bytes())
            assert report["mode"] == "full"
            job, raw, states = previous(folder, voice)
            for field in ("sourceSha256", "notes", "pitchCurves", "pcm"):
                assert job[field] == ref[field]
            expected = "u" if label == "mapped" else "ɯ"
            decision = report["ipaDecisions"][23]
            assert decision["source"] == "ɯ" and decision["requested"] == expected
            assert decision["action"] == ("approximation" if label == "mapped" else "native")
            assert all(a["action"] == "native" for i, a in enumerate(report["ipaDecisions"]) if i != 23)
            assert job["phonemes"][23]["symbol"] == expected
            assert [dict(p, symbol=expected) if i == 23 else p
                    for i, p in enumerate(ref["phonemes"])] == job["phonemes"]
            if label == "mapped":
                continue
            b = 171840-job["pcm"]["startFrame"]
            x = samples(raw)
            assert x[b-11640:b] != samples(approx)[b-11640:b]
            before = "before" if label == "native" else "extended-before"
            _, prior, checkpoints = previous(root/before, voice)
            assert states == checkpoints
            y = samples(prior)
            assert not any(x[b-1:b+6000])
            if voice:
                assert raw == prior
                continue
            assert x[:b-1440] == y[:b-1440] and x[b:] == y[b:]
            def drop(w):
                return db(w[b-960:b-480])-db(w[b-480:b])
            print(label, drop(y), drop(x), flush=True)
            assert 0 < drop(x) < drop(y)


def phrase(folder, part):
    name, mode = folder.name.rsplit("-", 1)
    pair = {"compact-unrounded": ("before", "native"), "extended": ("extended-before", "extended"),
            "mapping": ("mapped", "native")}[name]
    return take(folder.parent/pair[mode == "revised"], part)[141120-25920:177840-25920]


def listen(root):
    cases = [(name, part) for name in ("compact-unrounded", "extended", "mapping")
             for part in ("lead", "duet")]
    blind(root, secrets.randbits(63), cases=cases, reader=phrase)
    page(root, cases, frames=36720)
    check_pack(root, cases, reader=phrase, frames=36720)
    check_page(root, cases, frames=36720)


if __name__ == "__main__":
    root = Path(sys.argv[1])
    render(root)
    verify(root)
    listen(root)
