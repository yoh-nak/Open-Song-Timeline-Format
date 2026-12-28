"""Exact playback time across MusicXML metronome units and divisions changes."""
from pathlib import Path
import json
from ostf_sdk import conversion_worker as worker


def fixture(unit="quarter", rate="64", dotted=True, scale=12):
    raw = (Path(__file__).resolve().parents[1] / "musicxml-playback/rests-input.musicxml").read_text("utf8")
    mark = (f"<direction><direction-type><metronome><beat-unit>{unit}</beat-unit>"
            + ("<beat-unit-dot/>" if dotted else "")
            + f"<per-minute>{rate}</per-minute></metronome></direction-type></direction>")
    first, second = raw.replace('<sound tempo="96"/>', mark).split('<measure number="2">')
    second = second.replace("<rest/>", "<pitch><step>D</step><octave>4</octave></pitch>", 1)
    second = second.replace("<duration>8</duration>", f"<duration>{2*scale}</duration>")
    return (first + f'<measure number="2"><attributes><divisions>{scale}</divisions></attributes>'
            + second).encode()


def check():
    req = dict(source="musicxml@4.0", target=worker.CORE)
    for unit, rate, dotted in (("whole", "24", False), ("half", "32", True),
                               ("quarter", "64", True), ("eighth", "128", True)):
        h, score = worker.prepare(req, fixture(unit, rate, dotted))
        assert h["report"]["normalizedTempoMarks"][0]["quarterBpm"] == "96"
        assert h["report"]["normalizedDivisions"] == [dict(part=1, measure=2, divisions=12)]
        note = json.loads(score)["tracks"][0]["clips"][0]["notes"][-1]
        assert (note["start"], note["duration"]) == (1920, 960)
        timeline = json.loads(score)["timeline"]
        assert timeline["duration"] == 3840 and timeline["tempoChanges"] == [dict(at=0, bpm=96)]
        _, xml = worker.prepare(dict(source=worker.CORE, target=req["source"]), score)
        assert worker.prepare(req, xml)[1] == score
    print("Four printed beats, 4 to 12 divisions, 96 BPM and 3840 ticks matched")


if __name__ == "__main__":
    check()
