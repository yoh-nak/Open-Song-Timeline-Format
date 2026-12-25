"""Rest-edge cache equivalence and post-s stability across three more vowels."""
from copy import deepcopy
from hashlib import sha256
import json
from pathlib import Path
import sys

from check_rest_s_phase import (FLAGS, HOST, cast, previous, probe, level, bounce,
                                samples, preview)


def sweep(root):
    rows = []
    for singer in ("extended","compact-wide"):
        job = previous(root/singer/"base",0)[0]
        current = job["capabilities"]
        prior = dict(current,engineId=current["engineId"].removesuffix("-restsphase/1"))
        del prior["restSPhase"]
        for pitch in (52,60,72):
            for vowel in "eou":
                req = deepcopy(job)
                req["phonemes"][4]["symbol"] = vowel
                levels = []
                for caps in (prior,current):
                    sequence = []
                    for ms in range(1,14):
                        x = probe(req,pitch,48*ms,caps,singer,bend=0)
                        sequence.append(level(x[:288])-level(x[1920:4800]))
                    levels.append(sequence)
                rows.append([singer,pitch,vowel,*levels])
    def steps(seq):
        return [abs(x-y) for x,y in zip(seq,seq[1:])]
    for singer,pitch,vowel,old,new in rows:
        assert sum(steps(new)) < sum(steps(old)), (singer,pitch,vowel)
    for vowel in "eou":
        for i in (3,4):
            values = [v for row in rows if row[2]==vowel for v in steps(row[i])]
            print(vowel,i,len(values),sum(values)/len(values),max(values),flush=True)
    (root/"levels.json").write_text(json.dumps(rows,indent=2),encoding="utf8")


def render_edits(root, *, air_clock=False, vowel_ticks=960):
    root.mkdir(parents=True)
    source = json.loads((HOST/"mixed.ostf").read_bytes())
    source["timeline"]["tempoChanges"][1]["at"] = 2700
    unit = source["lyrics"]["units"][2]
    unit.update(text="se",pronunciation="se")
    unit["phonetics"][0]["symbols"] = ["s","e"]
    phrase = source["lyrics"]["phrases"][0]
    phrase["text"] = phrase["text"].replace("sí","se")
    for track in source["tracks"]:
        for event in track["clips"][0]["vocalPerformances"][0]["phonemeEvents"]:
            if event["unitId"]=="u.2" and event["symbol"]=="i":
                event["symbol"]="e"
    clip = source["tracks"][0]["clips"][0]
    clip["notes"][2]["pitch"] = 52
    # Keep the next onset contiguous when changing the /e/ duration.
    if type(vowel_ticks) is not int or not 1 <= vowel_ticks <= 960:
        raise ValueError("invalid vowel duration")
    for seq, index in ((clip["notes"], 2),
                       (clip["vocalPerformances"][0]["phonemeEvents"], 4)):
        seq[index]["duration"] = vowel_ticks
        seq[index+1].update(start=1920+vowel_ticks, duration=1920-vowel_ticks)
    event = clip["vocalPerformances"][0]["phonemeEvents"][3]
    event.update(start=1910,duration=10)
    raw = json.dumps(source,ensure_ascii=False).encode()
    moves = dict(sourceSha256=sha256(raw).hexdigest(),rateHz=48000,startFrame=12000,
                 moves=[dict(voiceId="voice.lead",eventId="s.lead.2",fromFrame=76000,toFrame=76200)])
    event.update(start=1914,duration=6)
    direct = json.dumps(source,ensure_ascii=False,separators=(",",":")).encode()
    for singer in ("extended","compact-wide"):
        options = cast(singer)
        options["default"].extend(FLAGS+["--s-i-cycle-crest","--s-i-bend-crest",
                                         "--s-i-offset-crest","--s-flat-entry","--brief-s",
                                         "--rest-s-phase","--rest-boundary-resume"])
        if air_clock:
            options["default"].append("--rest-s-air-clock")
        folder = root/singer
        def take(name, data, prior=None, change=None):
            reports, audit = bounce(data,folder/name,start_frame=12000,**options,
                                    reuse=folder/prior if prior else None,frame_moves=change)
            assert reports,audit
            if change:
                moved, = audit["frameEdits"]["moves"]
                assert moved["actualFrame"]==76200 and moved["errorFrames"]==0
            if prior:
                print(singer,name,[r["mode"] for r in reports],reports[0].get("resumedAt"),
                      reports[0].get("verifiedOverlapFrames"),flush=True)
                assert [r["mode"] for r in reports]==["partial","reused"]
                assert reports[0]["resumedAt"] < 76000
            return reports
        take("base",raw)
        take("edited",raw,"base",moves)
        take("direct",direct)
        take("undo",raw,"edited")
        for left,right in (("edited","direct"),("undo","base")):
            for i in (0,1):
                assert previous(folder/left,i)==previous(folder/right,i)
            assert (folder/left/"mix.wav").read_bytes()==(folder/right/"mix.wav").read_bytes()
        # Reused PCM and state must be rebound to the edited score identity.
        base_job, base_pcm, base_states = previous(folder/"base",1)
        next_job, next_pcm, next_states = previous(folder/"edited",1)
        assert (base_pcm,base_states)==(next_pcm,next_states)
        assert {k for k in base_job.keys() | next_job.keys()
                if base_job.get(k)!=next_job.get(k)} == {"sourceSha256","requestId"}
        assert next_job["sourceSha256"] == sha256(direct).hexdigest()
        old,new = [samples(folder/name) for name in ("base","edited")]
        pos = 76000-12000
        assert old[:pos]==new[:pos] and old[pos:pos+500]!=new[pos:pos+500]
        for name,pcm in (("base",old),("edited",new)):
            preview(folder/(name+".wav"),pcm)


def check(root):
    render_edits(root)
    sweep(root)


if __name__ == "__main__":
    check(Path(sys.argv[1]))
