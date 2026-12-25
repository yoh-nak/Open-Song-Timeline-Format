"""Verify voice-specific timed IPA edits and host reports against the 48 kHz request."""
import json
from unittest.mock import patch

from check_timed_ipa import CAST, source
from ostf_sdk import _singing as engine
import refresh


def check():
    host = refresh.PreviewSession()
    doc = json.loads(source())
    lead, lower = [t["clips"][0]["vocalPerformances"][0] for t in doc["tracks"]]
    unit = doc["lyrics"]["units"][0]

    def run(label, edits):
        raw = json.dumps(doc, ensure_ascii=False).encode()
        with patch.object(refresh, "_render_mix", wraps=engine._render_mix) as calls:
            pcm, report = host.render(raw, CAST, timed_ipa=True)
        report = json.loads(json.dumps(report))
        assert report["timedUnits"] == [unit]
        plan = dict(engine._plan(raw, list(CAST), timed_ipa=True), independentAttacks=True)
        assert pcm == engine._render(plan, CAST)
        actual = {t: [] for t in CAST}
        for call in calls.call_args_list:
            voice, _, start, count = call.args
            track, = {e["track"] for e in voice["events"]}
            actual[track].append(dict(startFrame=start, frameCount=count))
        assert actual == report["voiceWindows"]
        assert {t: [(w["startFrame"], w["frameCount"]) for w in ws]
                for t, ws in actual.items() if ws} == edits
        for row, request in zip(report["timedIpa"], engine._requests(raw), strict=True):
            note, = request["notes"]
            assert (row["track"], row["voiceId"], row["performanceId"]) == (
                request["voice"]["trackId"], request["voice"]["id"], request["performanceId"])
            assert (row["note"], row["midi"], row["unitId"]) == (note["id"], note["midi"], unit["id"])
            assert row["phonemeIds"] == [e["id"] for e in request["phonemes"]]
            for e, p in zip(row["phonemes"], request["phonemes"], strict=True):
                assert p["startFrame"] % 2 == p["endFrame"] % 2 == 0
                assert e == dict(id=p["id"], alphabet=p["alphabet"], symbol=p["symbol"],
                                 startTick=p["start_tick"], endTick=p["end_tick"],
                                 startFrame=p["startFrame"]//2, endFrame=p["endFrame"]//2)
            if request["pitchCurves"]:
                curve, = request["pitchCurves"]
                assert all(p["frame"] % 2 == 0 for p in curve["points"])
                assert row["pitchCurve"] == dict(
                    id=curve["id"], unit="cents", interpolation=curve["interpolation"],
                    points=[dict(tick=request["clipStartTick"] + p["at"], frame=p["frame"]//2,
                                 value=p["value"], derived=p.get("derived", False))
                            for p in curve["points"]])
            else:
                assert "pitchCurve" not in row
        print(label, edits)
        return pcm

    original = run("initial", {t: [(0, 177375)] for t in CAST})
    lead["phonemeEvents"][0].update(start=-90, duration=90)
    later = run("later", {"lead": [(10500, 22875)]})
    assert any(original[10500:10875]) and not any(later[10500:10875])
    lower["phonemeEvents"][0]["symbol"] = "i"
    changed = run("lower vowel", {"lower": [(12375, 21000)]})
    assert changed != later and changed[:12375] == later[:12375]
    unit.update(text="差", pronunciation="さ")
    lead["pitchCurves"][0]["id"] = "renamed"
    assert run("metadata", {}) == changed
    lead["pitchCurves"][0]["points"][-1]["value"] = 50
    pitched = run("pitch", {"lead": [(10875, 22500)]})
    assert pitched != changed
    lower["phonemeEvents"][0]["symbol"] = "x"
    try:
        host.render(json.dumps(doc).encode(), CAST, timed_ipa=True)
    except ValueError as error:
        assert all(s in str(error) for s in ("lower", "a.lower", "x")), error
    else:
        raise AssertionError("unsupported IPA accepted")
    lower["phonemeEvents"][0]["symbol"] = "i"
    assert run("recovery", {}) == pitched
    lower["pitchCurves"] = []
    assert run("remove curve", {"lower": [(12375, 21000)]}) != pitched
    doc = json.loads(source())
    unit = doc["lyrics"]["units"][0]
    assert run("undo", {"lead": [(10500, 22875)], "lower": [(12375, 21000)]}) == original
    print("PASS timed edits, 24/48 kHz bindings, metadata, diagnostics and rollback")


if __name__ == "__main__":
    check()
