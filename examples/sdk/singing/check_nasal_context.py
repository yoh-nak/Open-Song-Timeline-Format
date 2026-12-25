"""Compare automatically resolved nasal endings with an explicit IPA control."""
import json
from pathlib import Path
import sys

from check_nasal import (sky, expressive, write_audio, validate_core_vocal_references,
                         PreviewSession, _plan, _render, _render_frames)


def walk(explicit=False):
    doc = json.loads(sky())
    doc["song"]["title"] = "銀河の散歩だ"
    lyrics = doc["lyrics"]
    reading = "ぎんがのさんぽだ"
    lyrics["phrases"][0].update(text=reading, pronunciation=reading)
    for unit, kana in zip(lyrics["units"], reading):
        unit.update(text=kana, pronunciation=kana)
        if explicit and kana == "ん":
            unit["phonetics"] = [dict(alphabet="ipa", language="ja", symbols=["ɴ"])]
    raw = json.dumps(doc, ensure_ascii=False).encode()
    validate_core_vocal_references(raw, len(raw))
    return raw


def check(directory=None):
    for kana, target in zip("ぱばまかがた", ["labial"]*3 + ["velar"]*2 + [None]):
        for explicit, gap in [(False, False), (True, False), (False, True)]:
            row = _plan(sky(explicit, gap, kana), ["lead"])["events"][1]
            assert row["phones"] == ["ɴ"]
            assert row.get("nasalTarget") == (None if explicit or gap else target)
    multi = json.loads(Path(__file__).with_name("voices.ostf").read_bytes())
    for index, kana in [(0, "か"), (7, "ン")]:
        unit = multi["lyrics"]["units"][index]
        unit.pop("phonetics")
        unit["pronunciation"] = kana
    multi_raw = json.dumps(multi).encode()
    validate_core_vocal_references(multi_raw, len(multi_raw))
    parts = _plan(multi_raw, ["lead", "upper"])["events"]
    assert parts[7]["phones"] == ["ɴ"] and parts[8]["phones"] == ["k","a"]
    assert not parts[7].get("nasalTarget")
    source, control = walk(), walk(True)
    plan = expressive(_plan(source, ["lead"]))
    fixed = expressive(_plan(control, ["lead"]))
    assert not any(r["warning"] for r in plan["events"])
    assert [r["phones"] for r in plan["events"]] == [r["phones"] for r in fixed["events"]]
    if directory:
        directory.mkdir(parents=True, exist_ok=True)
        (directory/"walk.ostf").write_bytes(source)
        (directory/"fixed.ostf").write_bytes(control)
    for singer in ("warm", "bright"):
        cast = {"lead": singer}
        pcm, reference = _render(plan, cast), _render(fixed, cast)
        assert len(pcm) == len(reference) == 120000
        cursor = 0
        for index in (1, 5):
            end = plan["events"][index]["end"]
            start = end - 1920
            assert pcm[cursor:start] == reference[cursor:start]
            changed = sum(a != b for a,b in zip(pcm[start:end], reference[start:end]))
            print(singer, start, end, changed)
            assert changed > 960
            assert _render_frames(plan, cast, start+580, 1600) == pcm[start+580:start+2180]
            cursor = end
        assert pcm[cursor:] == reference[cursor:]
        for explicit, start in [(False, 0), (True, 15000)]:
            session = PreviewSession()
            session.render(sky(explicit, following="ぱ"), cast)
            edited = sky(explicit, following="か")
            result, report = session.render(edited, cast)
            assert report["windows"] == [dict(startFrame=start, frameCount=30000-start)], report
            assert result == _render(dict(_plan(edited, ["lead"]), independentAttacks=True), cast)
        if directory:
            write_audio(directory/(singer+".wav"), pcm)
            write_audio(directory/(singer+"-fixed.wav"), reference)
    print("PASS automatic nasal context, fixed IPA, gaps, windows and refresh")


if __name__ == "__main__":
    check(Path(sys.argv[1]) if len(sys.argv)>1 else None)
