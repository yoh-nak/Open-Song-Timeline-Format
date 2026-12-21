"""Fixture-only exchange probe. No general XML import or project writer."""
from copy import deepcopy
import json
from pathlib import Path
import subprocess
import sys
import xml.etree.ElementTree as ET

from multi_rests import CODE, LEGACY, LOSS, inspect_rests, inspect_rest_playhead, compare_display, compare_musicxml

HERE = Path(__file__).resolve().parent
BASE = (HERE / "acceptance.ostf").read_bytes()
PREVIEW = (HERE / "preview.ostf").read_bytes()


def pack(doc):
    return json.dumps(doc, separators=(",", ":")).encode()


def read(src, target="d6-113"):
    return inspect_rests(src, origin_tick=0, target=target)


def encode_xml(src):
    # One staff, one whole-bar event per voice, integer semitone pitches.
    doc = json.loads(src)
    n = doc["notation"]
    report = read(src)
    groups = {g["measureIds"][0]: len(g["measureIds"]) for g in report["saved"]}
    meters = {m["at"]: m for m in doc["timeline"]["meterChanges"]}
    repeat = {x["anchor"]["measureId"]: x for x in n["navigation"]}
    root = ET.Element("score-partwise", version="4.0")
    add = ET.SubElement
    header = add(add(root, "part-list"), "score-part", id="P1")
    add(header, "part-name").text = n["parts"][0]["name"]
    part = add(root, "part", id="P1")
    for i, (bar, timing) in enumerate(zip(n["measures"], report["measures"], strict=True)):
        key = bar["id"]
        m = add(part, "measure", number=bar["label"])
        if bar.get("implicit"):
            m.set("implicit", "yes")
        meter = meters.get(timing["startTick"])
        if meter or key in groups:
            a = add(m, "attributes")
            if not i:
                add(a, "divisions").text = str(doc["ppq"])
            if meter:
                time = add(a, "time")
                add(time, "beats").text = str(meter["numerator"])
                add(time, "beat-type").text = str(meter["denominator"])
            if not i:
                clef = add(a, "clef")
                add(clef, "sign").text = "G"
                add(clef, "line").text = "2"
            if key in groups:
                add(add(a, "measure-style"), "multiple-rest").text = str(groups[key])
        nav = repeat.get(key, {})
        if nav.get("kind") == "repeat-start":
            add(add(m, "barline", location="left"), "repeat", direction="forward")
        duration = str(timing["endTickExclusive"] - timing["startTick"])
        for j, voice in enumerate(n["voices"]):
            event, = [e for e in n["events"] if e["measureId"] == key and e["voiceId"] == voice["id"]]
            if j:
                add(add(m, "backup"), "duration").text = duration
            note = add(m, "note")
            if event["kind"] == "rest":
                assert event["fullMeasureRest"]
                add(note, "rest", measure="yes")
            else:
                pitch = add(note, "pitch")
                add(pitch, "step").text = event["writtenPitch"]["step"]
                add(pitch, "octave").text = str(event["writtenPitch"]["octave"])
            add(note, "duration").text = duration
            add(note, "voice").text = voice["id"]
            if event["kind"] == "note":
                add(note, "type").text = event["value"]["type"]
                for _ in range(event["value"]["dots"]):
                    add(note, "dot")
                add(note, "stem").text = event["stem"]
        if nav.get("kind") == "repeat-end":
            add(add(m, "barline", location="right"), "repeat", direction="backward",
                times=str(nav["repeatCount"]))
    return ET.tostring(root, encoding="utf-8", xml_declaration=True)


def reopen_xml(xml, original):
    # Resolve written positions from XML, retaining original OSTF identifiers in the host.
    root = ET.fromstring(xml)
    measures = root.findall("part/measure")
    spans, warnings, meters, attacks, visits = [], [], [], [], []
    tick = 0
    doc = json.loads(original)
    n = doc["notation"]
    bars = n["measures"]
    assert len(measures) == len(bars) == 11
    assert int(measures[0].findtext("attributes/divisions")) == 480
    for i, m in enumerate(measures):
        assert (m.get("implicit") == "yes") == (i == 0)
        time = m.find("attributes/time")
        if time is not None:
            meters.append((tick, int(time.findtext("beats")), int(time.findtext("beat-type"))))
        style = m.find("attributes/measure-style/multiple-rest")
        if style is not None:
            stop = i + int(style.text)
            assert i+2 <= stop <= len(bars)
            if style.get("use-symbols") == "yes":
                warnings.append(("MUSICXML.MULTIPLE_REST_SYMBOL_STYLE_LOSS", i))
            spans.append(dict(id=f"multi-rest:{i}", kind="other", code=CODE,
                              start=dict(measureId=bars[i]["id"], offsetQuarter=dict(numerator=0, denominator=1)),
                              end=dict(measureId=bars[stop-1]["id"], offsetQuarter=bars[stop-1]["durationQuarter"])))
        if m.find("barline/repeat[@direction='forward']") is not None:
            loop = tick
        notes = m.findall("note")
        assert [note.findtext("voice") for note in notes] == ["voice", "lower-voice"]
        duration = int(m.findtext("backup/duration"))
        assert duration == (480 if i == 0 else 1920 if i < 3 else 1440)
        for note in notes:
            assert int(note.findtext("duration")) == duration
            if note.find("pitch") is not None:
                attacks.append((tick, note.findtext("voice"), note.findtext("pitch/step"),
                                note.findtext("pitch/octave"), duration))
            else:
                assert note.find("rest").get("measure") == "yes"
        tick += duration
        back = m.find("barline/repeat[@direction='backward']")
        if back is not None:
            assert back.get("times") == "2"
            visits.append((0, tick))
    visits.append((loop, tick-loop))
    assert visits == [(0, 7200), (480, 15360)]
    assert meters == [(0, 4, 4), (4320, 3, 4)]
    assert attacks == [(10080, "lower-voice", "C", "3", 1440)]
    clock, played = 0, []
    for start, duration in visits:
        played.extend(clock + a[0] - start for a in attacks if start <= a[0] < start + duration)
        clock += duration
    assert tick == 15840 and clock == 22560 and played == [16800]
    n["spans"] = spans
    returned = pack(doc)
    for lost in compare_display(original, returned, origin_tick=0):
        warnings.append((lost["code"], lost["startTick"]))
    return returned, warnings


def check():
    if not __debug__:
        raise RuntimeError("Enable assertions to run this probe")
    src = read(BASE)
    assert src["saved"] == []
    ranges = src["candidates"]
    assert [(g["startTick"], g["endTickExclusive"]) for g in ranges] == [
        (480, 4320), (4320, 7200), (7200, 10080), (11520, 15840)]
    assert [len(g["measureIds"]) for g in ranges] == [2, 2, 2, 3]
    measures = src["measures"]
    assert "PICKUP" in measures[0]["blocked"]
    assert "METER_CHANGE" in measures[3]["cutBefore"]
    assert "REPEAT" in measures[1]["cutBefore"] and "REPEAT" in measures[5]["cutBefore"]
    assert measures[7]["blocked"] == ["VOICE_MISMATCH"]
    assert measures[7]["voices"] == {"lower-voice": "NOT_REST"}
    ref = json.loads(BASE)
    assert len(ref["notation"]["events"]) == 22
    assert [v["sourceRange"] for v in ref["performancePlans"][0]["visits"]] == [
        {"start": 0, "duration": 7200}, {"start": 480, "duration": 15360}]
    assert ref["tracks"][1]["clips"][0]["notes"][0]["start"] == 10080
    assert read(PREVIEW)["saved"] == ranges and not read(PREVIEW)["candidates"]
    assert read(PREVIEW)["diagnostics"] == []
    public = read(PREVIEW, "ostf-6.0.0")
    assert public["diagnostics"] == [dict(code=LOSS, **g) for g in ranges]
    flat = json.loads(PREVIEW)
    flat["notation"]["spans"] = []
    assert pack(flat) == BASE
    assert compare_display(PREVIEW, BASE, origin_tick=0) == public["diagnostics"]
    legacy = deepcopy(ref)
    legacy["notation"]["extensions"] = {LEGACY: {"version": "1.0.0",
        "data": {"groups": [g["measureIds"] for g in ranges]}}}
    assert read(pack(legacy))["saved"] == ranges

    # Renumber and reorder the array independently of written order.
    other = deepcopy(ref)
    notation = other["notation"]
    notation["measures"].reverse()
    changed = pack(other).replace(b'"bar:2"', b'"opaque-X"')
    assert read(changed)["candidates"][0]["measureIds"] == ["bar:1", "opaque-X"]
    notation["events"] = [e for e in notation["events"] if e["id"] != "rest:480"]
    missing = read(pack(other))["measures"]
    assert missing[1]["voices"]["voice"] == "MISSING_VOICE" and "TOO_SHORT" in missing[2]["blocked"]
    # Equal bar counts do not imply valid grouping. Check local timing and written anchors.
    shortened = deepcopy(ref)
    rest = shortened["notation"]["events"][1]
    rest["durationQuarter"]["numerator"] -= 1
    assert read(pack(shortened))["measures"][1]["voices"]["voice"] == "INCOMPLETE_REST"
    interior = deepcopy(ref)
    interior["notation"]["attributeChanges"][0]["offsetQuarter"]["numerator"] = 1
    assert "METER_CHANGE" in read(pack(interior))["measures"][3]["blocked"]
    marked = deepcopy(ref)
    marked["notation"]["marks"] = [dict(id="cue", kind="other", code="cue",
                                           anchor=dict(eventId="rest:480", edge="start"))]
    assert "MARK" in read(pack(marked))["measures"][1]["blocked"]
    divided = deepcopy(ref)
    divided["notation"]["events"][1].pop("fullMeasureRest")
    assert read(pack(divided))["measures"][1]["voices"]["voice"] == "DIVIDED_OR_UNMARKED_REST"
    bad = json.loads(PREVIEW)
    bad["notation"]["spans"][0]["end"]["measureId"] = "bar:4"
    mixed = json.loads(PREVIEW)
    mixed["notation"]["extensions"] = legacy["notation"]["extensions"]
    unknown = deepcopy(legacy)
    unknown["notation"]["extensions"][LEGACY]["version"] = "2.0.0"
    for data in (pack(bad), pack(mixed), pack(unknown), b'{"x":1,"x":2}', b'{}'):
        try:
            read(data)
        except ValueError:
            continue
        raise AssertionError("Invalid input accepted")

    xml = encode_xml(PREVIEW)
    assert xml == (HERE / "acceptance.musicxml").read_bytes().replace(b"\r\n", b"\n")
    assert reopen_xml(xml, BASE) == (PREVIEW, [])
    assert encode_xml(reopen_xml(xml, BASE)[0]) == xml
    assert reopen_xml(encode_xml(BASE), PREVIEW) == (BASE, [(LOSS, g["startTick"]) for g in ranges])
    styled = xml.replace(b"<multiple-rest>", b'<multiple-rest use-symbols="yes">', 1)
    assert reopen_xml(styled, BASE) == (PREVIEW, [("MUSICXML.MULTIPLE_REST_SYMBOL_STYLE_LOSS", 1)])
    assert compare_musicxml(PREVIEW, xml, origin_tick=0, direction="to-xml") == []
    assert compare_musicxml(PREVIEW, encode_xml(BASE), origin_tick=0, direction="to-xml") == public["diagnostics"]
    assert compare_musicxml(BASE, xml, origin_tick=0, direction="from-xml") == public["diagnostics"]
    assert compare_musicxml(PREVIEW, styled, origin_tick=0, direction="from-xml") == [
        dict(code="MUSICXML.MULTIPLE_REST_SYMBOL_STYLE_LOSS", **ranges[0])]
    for invalid in (b'<!DOCTYPE x>'+xml, xml.replace(b">2</multiple-rest>", b">99</multiple-rest>"), b"<x/>"):
        try:
            compare_musicxml(BASE, invalid, origin_tick=0, direction="from-xml")
        except ValueError:
            continue
        raise AssertionError("Unsupported MusicXML accepted")
    cli = [sys.executable, str(HERE / "multi_rests.py"), "--origin-tick", "0"]
    assert json.loads(subprocess.check_output(cli, input=BASE)) == src
    assert subprocess.run(cli, input=b"{}", capture_output=True).returncode == 2
    def locate(tick, data=PREVIEW):
        return inspect_rest_playhead(data, origin_tick=0, plan_id="notation-repeat", performance_tick=tick)

    assert locate(479) is None and locate(480, BASE) is None
    for first, visit in [(480, "visit:0"), (7200, "visit:1")]:
        for delta in (0, 1919, 1920, 3839):
            index = delta // 1920 + 1
            assert locate(first + delta) == dict(
                visitId=visit, performanceTick=first + delta, sourceTick=480 + delta,
                measureId=f"bar:{index}", tickInMeasure=delta % 1920,
                measureNumberInRest=index, measureCount=2, measureIds=["bar:1", "bar:2"])
        assert locate(first + 3840)["measureId"] == "bar:3"
        assert locate(first + 5280)["measureNumberInRest"] == 2
    assert locate(7199)["tickInMeasure"] == 1439
    assert locate(16800) is None and locate(22560) is None
    assert locate(22559)["measureNumberInRest"] == 3
    for change, reason in [({"parts": [{}]}, "UNSUPPORTED_VISIT"),
                           ({"id": "visit:0"}, "UNSUPPORTED_VISIT"),
                           ({"sourceRange": {"start": 480, "duration": 20000}}, "VISIT_OUT_OF_RANGE")]:
        broken = json.loads(PREVIEW)
        broken["performancePlans"][0]["visits"][1].update(change)
        try:
            locate(480, pack(broken))
        except ValueError as exc:
            assert str(exc) == reason
        else:
            raise AssertionError("Invalid later visit accepted")
    print("Rest playhead: pickup, meter change, repeat restart, three-bar rest and release passed.")
    print("11 measures, 22 events, 4 groups, 2 visits, source attack 10080, played attack 16800")
    print("OSTF and MusicXML round trips passed. Four missing groups and symbol style loss diagnosed.")


if __name__ == "__main__":
    check()
