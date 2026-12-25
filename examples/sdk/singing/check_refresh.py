"""Compare every edited take with an independent full render."""
from copy import deepcopy
import json
from pathlib import Path
import sys
from time import perf_counter

from check_legato import source_bytes
from check_voiced import song
from ostf_sdk import validate_core_vocal_references
from ostf_sdk._singing import _plan, _render
from refresh import PreviewSession


def check(directory=None):
    session = PreviewSession()
    cast = {"lead":"warm"}
    opts = dict(vibrato={"lead":dict(rateHz=5.5,depthCents=20)},
                dynamics={"lead":dict(attackDb=3,releaseDb=6)},
                breath={"lead":dict(durationMs=170,amount=.7)})
    def run(name, doc, expected=None):
        source = json.dumps(doc,ensure_ascii=False).encode()
        validate_core_vocal_references(source,len(source))
        t = perf_counter()
        pcm, report = session.render(source,cast,**opts)
        elapsed = perf_counter()-t
        plan = dict(_plan(source,list(cast)),independentAttacks=True,
                    previewVibrato=opts["vibrato"],previewDynamics=opts["dynamics"],
                    previewBreath=opts["breath"])
        assert pcm == _render(plan,cast), name
        windows = [(w["startFrame"],w["frameCount"]) for w in report["windows"]]
        print(name,windows,round(elapsed*1000,2))
        if expected is not None:
            assert windows == expected
        if directory:
            directory.mkdir(parents=True,exist_ok=True)
            (directory/(name+".ostf")).write_bytes(source)
        return pcm

    doc = json.loads(song())
    pcm = run("original",doc,[(0,120000)])
    pcm[301] ^= 1  # Returned PCM must not expose internal state.
    doc["lyrics"]["units"][0]["text"] = "僕"
    run("display",doc,[])
    doc["lyrics"]["units"][5]["phonetics"][0]["symbols"][0] = "k"
    run("pronunciation",doc,[(52500,7500)])
    notes = doc["tracks"][0]["clips"][0]["notes"]
    notes[1]["pitch"] += 2
    notes[6]["pitch"] -= 1
    run("two-pitches",doc,[(7500,7500),(60000,15000)])
    # Insert and move a rest. Phrase-level release and attack change too.
    notes[3]["duration"] -= 192
    run("rest",doc,[(30000,22500)])
    notes[3]["start"] += 96
    run("moved",doc)
    doc["lyrics"]["alignments"].pop(3)
    notes.pop(3)
    run("deleted",doc,[(31500,12000)])
    cast["lead"] = "bright"
    run("singer",doc)
    opts["vibrato"]["lead"]["depthCents"] = 35
    run("depth",doc)
    bad = deepcopy(opts)
    bad["breath"]["lead"]["amount"] = float("nan")
    try:
        session.render(json.dumps(doc).encode(),cast,**bad)
    except ValueError:
        pass
    else:
        raise AssertionError("invalid controls accepted")
    run("unchanged",doc,[])
    doc = json.loads(source_bytes())
    cast.update(upper="warm",lower="bright")
    run("three",doc,[(0,120000)])
    doc["tracks"][0]["clips"][0]["notes"][1]["pitch"] += 2
    run("legato",doc,[(0,60000)])
    doc["lyrics"]["units"][0]["phonetics"][0]["symbols"] = ["s","i"]
    run("shared",doc)
    doc["timeline"]["tempoChanges"][0]["bpm"] = 120
    run("tempo",doc,[(0,96000)])
    # Many disjoint edits must not trigger one structural scan per syllable.
    doc = json.loads(song())
    notes = doc["tracks"][0]["clips"][0]["notes"]
    links = doc["lyrics"]["alignments"]
    template, link = notes[0], links[0]
    notes.clear()
    links.clear()
    for i in range(80):
        note_id = f"note{i}"
        notes.append(dict(template,id=note_id,start=96*i,duration=84))
        links.append(dict(link,id=f"link{i}",noteIds=[note_id]))
    cast = {"lead":"warm"}
    run("short",doc,[(0,120000)])
    for note in notes[::2]:
        note["pitch"] += 1
    run("fragmented",doc,[(0,round((96*78+84)*15.625))])
    print("PASS all edited mixes equal full PCM")


if __name__ == "__main__":
    check(Path(sys.argv[1]) if len(sys.argv)>1 else None)
