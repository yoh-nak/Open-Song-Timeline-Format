"""Direct score and DAWproject conversion with changing clocks and independent clips."""
import json
from pathlib import Path

from ostf_sdk import conversion_worker as worker

EXPORT = dict(source=worker.CORE, target=worker.DAW, options=dict(profile="score-daw-v1"))
IMPORT = dict(source=worker.DAW, target=worker.CORE, options=dict(profile="score-daw-v1", ppq=960))


def fixture():
    score = json.loads((Path(__file__).resolve().parents[1] / "singing/voices.ostf").read_bytes())
    score["lyrics"] = dict(documents=[], units=[], phrases=[], voices=[], alignments=[])
    score["song"] = dict(title="Changing clocks")
    score["harmony"] = dict(chords=[], scales=[])
    score["timeline"].update(tempoChanges=[dict(at=0, bpm=120), dict(at=2880, bpm=87.5)],
                             meterChanges=[dict(at=0, numerator=4, denominator=4),
                                           dict(at=3840, numerator=3, denominator=4)])
    score["tracks"] = []
    for i in range(2):
        track = dict(id=f"t{i}", name=f"Part {i+1}", trackType="melodic", clips=[],
                     midi=dict(mode="multiChannel"))
        for j in range(2):
            note = dict(id=f"n{i}{j}", start=480, duration=1440, pitch=60+7*i+j,
                        channel=1+i+2*j, velocity=88+i+j, releaseVelocity=32+j)
            track["clips"].append(dict(id=f"c{i}{j}", name=f"Phrase {j+1}", enabled=True,
                                       start=3840*j, duration=2880, notes=[note]))
        score["tracks"].append(track)
    return json.dumps(score).encode()


def projection(raw):
    score = json.loads(raw)
    for s in score["timeline"]["sections"]:
        s.pop("id")
    return (score["ppq"], score["timeline"],
            [(t["name"], c["start"], c["duration"], c.get("name"), c["enabled"],
              [{k: v for k, v in n.items() if k != "id"} for n in c["notes"]])
             for t in score["tracks"] for c in t["clips"]])


def check():
    source = fixture()
    _, bundle = worker.prepare(EXPORT, source)
    _, score = worker.prepare(IMPORT, bundle)
    if projection(source) != projection(score):
        raise ValueError((projection(source), projection(score)))
    print("Two clocks, two meters, four clips and silent tail matched at 960 PPQ")


if __name__ == "__main__":
    check()
