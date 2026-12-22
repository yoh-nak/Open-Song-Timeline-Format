"""Connected Japanese vowels and Spanish /s/ syllables in two voice assignments."""
import json
from pathlib import Path
import sys

from bend_si import compare,encode,previous_by_voice,rms,save
from cross_s import render
from envelope_si import balance
from residual_si import score_for


def phrase(order="aeou"):
    if sorted(order)!=list("aeou"):
        raise ValueError("expected a permutation of aeou")
    song=json.loads(score_for("middle"))
    lyrics=song["lyrics"]
    for i,symbol in zip((3,5,7,9),order):
        unit=lyrics["units"][i]
        unit["text"]=unit["pronunciation"]="s"+symbol
        unit["phonetics"][0]["symbols"]=["s",symbol]
        for track in song["tracks"]:
            perf=track["clips"][0]["vocalPerformances"][0]
            vowel,=[p for p in perf["phonemeEvents"] if p["unitId"]==unit["id"] and "noteId" in p]
            vowel["symbol"]=symbol
    lyrics["phrases"][0]["text"]=" ".join(u["text"] for u in lyrics["units"])
    return encode(song)


def entries(job):
    phones=job["phonemes"]
    for s,v in zip(phones,phones[1:]):
        if (s["symbol"]=="s" and v["symbol"] in ("a","e","o","u")
                and all(p["alphabet"]=="ipa" and p.get("namespace") is None for p in (s,v))
                and s["endFrame"]==v["startFrame"] and s["startFrame"]<s["endFrame"]
                and s["resolvedNoteId"]==v["resolvedNoteId"] and s["unit_id"]==v["unit_id"]):
            yield dict(noteId=v["resolvedNoteId"],vowelFrame=v["startFrame"],
                       vowelSymbol=v["symbol"],eventId=v["id"])


def process(job,samples,events):
    extra=list(entries(job))
    result,changes=balance(job,samples,events+extra,overlap=True)
    for event in extra:
        key=event["noteId"]
        row=next((r for r in changes if r["noteId"]==key and "curveId" in r),None)
        if row is None:
            changes.append(dict(event,status="unchanged",reason="noEligibleBlend"))
            continue
        row.update(event)
        a=event["vowelFrame"]-job["pcm"]["startFrame"]
        # The envelope pass can reject a high peak and leave the blended
        # waveform behind. In that case protect the original soft attack.
        if any(abs(rms(result[a+i:a+i+240])-rms(samples[a+i:a+i+240]))>
               .05*rms(samples[a+i:a+i+240]) for i in (0,240,480)):
            result[a:a+720]=samples[a:a+720]
            row["status"]="unchanged"
            row["reason"]="entryLevel"
            row["candidateRms"]=row.pop("entryRms")
            row["envelopeApplied"]=False
        else:
            row["status"]="blended"
    return result,changes


def audition(folder):
    source=(folder/"paired.ostf").read_bytes()
    if source!=phrase():
        raise ValueError("unexpected bilingual score")
    takes=previous_by_voice(folder/"edit")
    prior=compare(takes,source)[2]
    changes,_,mix=compare(takes,source,processor=process)
    job=takes["voice.lead"][0]
    report=dict(sourceSha256=job["sourceSha256"],startFrame=job["pcm"]["startFrame"],
                frameCount=len(mix),voices=changes)
    (folder/"syllables.json").write_bytes(encode(report))
    for name,data in (("prior",prior),("syllables",mix)):
        gain=2048/rms(data)
        save(folder/(name+".wav"),[round(v*gain) for v in data])


if __name__=="__main__":
    root=Path(sys.argv[1])
    root.mkdir()
    for label in ("original","reverse"):
        folder=root/label
        render(folder,reverse=label=="reverse",source=phrase())
        audition(folder)
