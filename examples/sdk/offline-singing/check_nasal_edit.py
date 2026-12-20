"""Round-trip Japanese nasal edits with native and explicitly mapped vowels."""
import json
import secrets
from pathlib import Path

from check_nu_onset import command, encode, previous, run, source, samples
from check_rest_close_tail import same, blind, page, check_page, check_pack, take
from checkpoint_excerpt import excerpt


def change(data):
    score = json.loads(data)
    unit = score["lyrics"]["units"][11]
    assert unit["phonetics"][0]["symbols"] == ["n", "ɯ"]
    unit.update(text="む", pronunciation="む")
    unit["phonetics"][0]["symbols"][0] = "m"
    for track in score["tracks"]:
        phone = track["clips"][0]["vocalPerformances"][0]["phonemeEvents"][22]
        assert phone["symbol"] == "n" and phone["unitId"] == unit["id"]
        phone["symbol"] = "m"
    phrase = score["lyrics"]["phrases"][0]
    phrase["text"] = score["song"]["title"] = phrase["text"].replace("ぬ", "む")
    return encode(score)


def render_pairs(root):
    root.mkdir(parents=True)
    original = source()
    edited = change(original)
    (root/"nu.ostf").write_bytes(original)
    (root/"mu.ostf").write_bytes(edited)
    for name in ("compact", "compact-unrounded"):
        cmd = command(name, True)
        rules = None
        if name == "compact":
            key = run(original, None, cmd, inspect_only=True)[0]["capabilities"]["engineId"]
            rules = encode({"format": "ipa-map/1", "engines": {
                key: [{"language": "ja", "from": "ɯ", "to": "u"}]}})
        folder = root/name
        for label, data, prior in (("nu", original, None), ("edit", edited, "nu"),
                                   ("mu", edited, None), ("undo", original, "edit")):
            reports = run(data, folder/label, cmd, strict=True, mix=True, ipa_map=rules,
                          reuse=folder/prior if prior else None)
            print(name, label, [r["mode"] for r in reports], flush=True)
        same(folder/"edit", folder/"mu")
        same(folder/"undo", folder/"nu")


def reject_stale(folder, label, prior, voice):
    # Keep the new receipt and audio intact. Substitute just the old vowel state
    # in a separate negative fixture with the same event ID and sample position.
    current = folder/label
    bad = folder/f"invalid-{label}-{voice}"
    bad.mkdir()
    for suffix in ("request.json", "wav"):
        filename = f"{voice}.{suffix}"
        (bad/filename).write_bytes((current/filename).read_bytes())
    filename = f"{voice}.report.json"
    report = json.loads((current/filename).read_bytes())
    old = json.loads((folder/prior/filename).read_bytes())
    point = report["checkpoints"][23]
    stale = old["checkpoints"][23]
    assert point["eventId"] == stale["eventId"] and point["frame"] == stale["frame"] == 160200
    assert point["state"] != stale["state"]
    point["state"] = stale["state"]
    (bad/filename).write_bytes(encode(report))
    try:
        previous(bad, voice)
    except ValueError as error:
        assert str(error) == "stale singing PCM"
    else:
        raise AssertionError("old nasal state accepted")


def verify(root):
    rows = []
    for name in ("compact", "compact-unrounded"):
        folder = root/name
        for label, prior, target in (("edit", "nu", "mu"), ("undo", "edit", "nu")):
            same(folder/label, folder/target)
            for voice in (0, 1):
                old, a, first = previous(folder/prior, voice)
                new, b, second = previous(folder/label, voice)
                report = json.loads((folder/label/f"{voice}.report.json").read_bytes())
                assert report["mode"] == "partial" and report["previousRequestId"] == old["requestId"]
                assert report["resumedAt"]+report["verifiedOverlapFrames"] == report["replacedFrames"][0]
                for key in ("pcm", "pitchCurves", "notes"):
                    assert old[key] == new[key]
                n, vowel = new["phonemes"][22:24]
                assert n["symbol"] == ("m" if label == "edit" else "n")
                assert vowel["symbol"] == ("u" if name == "compact" else "ɯ")
                assert [i for i, (p,q) in enumerate(zip(first, second, strict=True)) if p != q] == [22,23]
                origin = new["pcm"]["startFrame"]
                changes = [origin+i for i, (p,q) in enumerate(zip(samples(a), samples(b), strict=True)) if p != q]
                start, end = report["replacedFrames"]
                assert start <= changes[0] < n["startFrame"] < vowel["startFrame"] <= changes[-1] < end
                assert changes[-1] < vowel["endFrame"]
                reject_stale(folder, label, prior, voice)
                rows.append(dict(profile=name, edit=label, voice=voice, firstFrame=changes[0],
                                 endExclusive=changes[-1]+1, resumedAt=report["resumedAt"],
                                 overlap=report["verifiedOverlapFrames"]))
            cmd = command(name, True)
            clip, info = excerpt(folder/label, 0, 160200, 171840, cmd)
            assert info["contextPcm"]["startFrame"] == 160200
            assert len(clip) == 2*(171840-160200)
            print(rows[-2:], flush=True)
    (root/"differences.json").write_bytes(encode(rows))


def phrase(folder, part):
    name, mode = folder.name.rsplit("-", 1)
    path = folder.parent/name/("undo" if mode == "base" else "edit")
    return take(path, part)[141120-25920:177840-25920]


def listen(root):
    cases = [(name, part) for name in ("compact", "compact-unrounded") for part in ("lead", "duet")]
    blind(root, secrets.randbits(63), cases=cases, reader=phrase)
    page(root, cases, frames=36720)
    check_pack(root, cases, reader=phrase, frames=36720)
    check_page(root, cases, frames=36720)


def summarize(root, answers):
    # Score only exact syllable labels. Never infer a rating from a transcription.
    import hashlib
    import unicodedata

    pairs = json.loads((root/"key.json").read_bytes())["pairs"]
    if not isinstance(answers, list) or len(answers) != 4 or len(pairs) != 4:
        raise ValueError("expected four pairs")
    result = []
    for index, (pair, row) in enumerate(zip(pairs, answers, strict=True), 1):
        name = f"{index:02}.wav"
        digest = hashlib.sha256((root/"listen"/name).read_bytes()).hexdigest()
        if (not isinstance(row, dict) or row.get("file") != name or pair["file"] != name
                or row.get("wavSha256") != digest or pair["wavSha256"] != digest
                or sorted(pair["order"]) != ["base", "revised"]):
            raise ValueError("mismatched listening trial")
        for side, mode in zip("AB", pair["order"], strict=True):
            text = row["heard"+side]
            rating = row["naturalness"+side]
            if text is not None and not isinstance(text, str):
                raise ValueError("invalid transcription")
            if rating is not None and (type(rating) is not int or not 1 <= rating <= 5):
                raise ValueError("invalid naturalness")
            word = unicodedata.normalize("NFKC", text or "").strip().lower()
            heard = {"ぬ": "nu", "ヌ": "nu", "nu": "nu", "む": "mu", "ム": "mu", "mu": "mu"}.get(word)
            target = "nu" if mode == "base" else "mu"
            status = ("blank" if not word else "other" if not heard else
                      "correct" if heard == target else "confused")
            result.append(dict(profile=pair["profile"], part=pair["part"], file=name, side=side,
                               target=target, status=status, naturalness=rating))
    counts = {s: sum(r["status"] == s for r in result)
              for s in ("correct", "confused", "other", "blank")}
    return dict(counts=counts, rated=sum(r["naturalness"] is not None for r in result), trials=result)


def check_summary(root):
    rows = json.loads((root/"listen"/"responses.json").read_bytes())
    empty = summarize(root, rows)
    assert empty["counts"]["blank"] == 8 and empty["rated"] == 0
    # Synthetic answers stay in memory and never enter the listening records.
    for row in rows:
        row.update(heardA="ぬ", heardB="ＮＵ", naturalnessB=3)
    test = summarize(root, rows)
    assert test["counts"]["correct"] == test["counts"]["confused"] == test["rated"] == 4
    rows[0].update(heardA="mi", heardB=" ")
    assert summarize(root, rows)["counts"] == dict(correct=3, confused=3, other=1, blank=1)
    for key, value in (("wavSha256", "stale"), ("naturalnessA", True), ("heardA", 3)):
        try:
            summarize(root, [dict(rows[0], **{key: value}), *rows[1:]])
        except ValueError:
            continue
        raise AssertionError("invalid response accepted")


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    parser.add_argument("--responses", type=Path, help="summarize saved responses without rendering")
    args = parser.parse_args()
    if args.responses is not None:
        print(json.dumps(summarize(args.root, json.loads(args.responses.read_bytes())), indent=2))
    else:
        render_pairs(args.root)
        verify(args.root)
        listen(args.root)
        check_summary(args.root)
