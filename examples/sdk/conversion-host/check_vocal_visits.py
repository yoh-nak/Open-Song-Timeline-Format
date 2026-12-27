"""Compare exported visits to the SDK performance window and independent clock expectations."""
import json
from ostf_sdk import read_core_visit_note_window
from check_vocal_comps import fixture as comp_fixture, worker


def fixture():
    score = json.loads(comp_fixture())
    score["timeline"]["tempoChanges"].append(dict(at=3840, bpm=120))
    score["timeline"]["meterChanges"].append(dict(at=3840, numerator=2, denominator=4))
    visits = [dict(id=key, ordinal=i, parts=[], sourceSectionIds=["lite.section.1", "lite.section.2"])
              for i, key in enumerate(("first", "second"))]
    score["performancePlans"] = [dict(id="encore", mode="orderedFinite", defaultRealization="fixed",
                                      visits=visits[::-1])]
    score["takeGroups"][0]["visitSelections"] = [
        dict(performancePlanId="encore", visitId="second", compId="B")]
    return json.dumps(score, ensure_ascii=False).encode()


def route(target):
    return dict(source=worker.CORE, target=target,
                options=dict(profile="voices-v1", parts="lead", primaryTrackId="lead",
                             performancePlanId="encore"))


def check():
    source = fixture()
    gates = [item for item in read_core_visit_note_window(source, "encore", 0, 15360, len(source), 100000)
             if item.note.track_id == "lead"]
    assert len(gates) == 16 and [gates[i].note.pitch for i in (0, 8)] == [62, 64]
    for target in worker.arrangement.TARGETS:
        meta, data = worker.prepare(route(target), source)
        tempos, meters, lanes = worker.arrangement.decode(target, data)
        unit = 705600000 if target == "svp@113" else 480
        assert tempos == [(0, 96), (4*unit, 120), (8*unit, 96), (12*unit, 120)]
        assert meters == [(0, 4, 4), (1, 2, 4), (3, 4, 4), (4, 2, 4)]
        assert len(lanes) == 1
        notes = lanes[0][1]
        for row, gate in zip(notes, gates, strict=True):
            assert row[:3] == (gate.performance_start_tick * unit // 960,
                               (gate.performance_end_tick - gate.performance_start_tick) * unit // 960,
                               gate.note.pitch)
        assert [n[3] for n in notes[:8]] == [n[3] for n in notes[8:]]
        assert notes[0][3] == "あ"
        _, restored = worker.prepare(dict(source=target, target=worker.CORE), data)
        score = json.loads(restored)
        assert score["ppq"] == 480 and len(score["tracks"]) == 1
        assert [(t["at"], t["bpm"]) for t in score["timeline"]["tempoChanges"]] == [
            (0, 96), (1920, 120), (3840, 96), (5760, 120)]
        assert [(m["at"], m["numerator"], m["denominator"])
                for m in score["timeline"]["meterChanges"]] == [
                    (0, 4, 4), (1920, 2, 4), (3840, 4, 4), (5760, 2, 4)]
        units = {u["id"]: u["text"] for u in score["lyrics"]["units"]}
        words = {a["noteIds"][0]: units[a["unitIds"][0]] for a in score["lyrics"]["alignments"]}
        actual = [(clip["start"] + n["start"], n["duration"], n["pitch"], words[n["id"]])
                  for clip in score["tracks"][0]["clips"] for n in clip["notes"]]
        assert actual == [(i * 480, 480, row[2], row[3]) for i, row in enumerate(notes)]
        assert meta["report"]["performancePlan"] == dict(id="encore", visits=2, segments=4, durationTicks=15360)
    print("Two visits, 16 lyric notes, alternate comp, tempo and meter resets matched")


if __name__ == "__main__":
    check()
