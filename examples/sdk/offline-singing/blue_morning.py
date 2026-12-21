"""A three-phrase Japanese duet with two rests and a tempo change."""
import json
import math
from pathlib import Path
import struct
import sys

from cross_s import render
from paired_mix import pair, previous_by_voice, rms, save
from varied_s import encode, varied


def song():
    data = json.loads(varied(16, 32))
    data["song"]["title"] = "青い朝"
    data["timeline"]["duration"] = 15360
    data["timeline"]["sections"][1]["duration"] = 11520
    data["timeline"]["tempoChanges"][1]["at"] = 7680
    for items in data["harmony"].values():
        items[-1]["duration"] = 11520
    lyrics = data["lyrics"]
    lyrics["units"], lyrics["alignments"], lyrics["phrases"] = [], [], []
    for j, (text, kana, symbols) in enumerate((
        ("青い朝", "あおいあさ", ("a","o","i","a","sa")),
        ("愛を追う", "あいをおう", ("a","i","o","o","ɯ")),
        ("青い朝", "あおいあさ", ("a","o","i","a","sa")),
    )):
        phrase_id = f"line.{j}"
        lyrics["phrases"].append(dict(id=phrase_id, documentId="lite.lyrics", text=text))
        for i, (letter, phones) in enumerate(zip(kana, symbols, strict=True)):
            lyrics["units"].append(dict(id=f"u.{5*j+i}", phraseId=phrase_id, text=letter,
                pronunciation=letter, phonetics=[dict(alphabet="ipa", language="ja", symbols=list(phones))]))
    pitches = ((62,65,67,65,64, 65,67,69,72,69, 67,65,64,60,62),
               (57,57,60,62,57, 62,64,65,67,65, 64,62,60,57,50))
    for track, melody in zip(data["tracks"], pitches, strict=True):
        clip = track["clips"][0]
        perf = clip["vocalPerformances"][0]
        clip["duration"] = 13920
        clip["notes"], perf["phonemeEvents"], perf["pitchCurves"] = [], [], []
        for i, pitch in enumerate(melody):
            j,k = divmod(i,5)
            start = 4800*j + (0,720,1440,2400,3120)[k]
            duration = (720,720,960,720,1200)[k]
            key = f'{track["id"]}.{i}'
            unit = lyrics["units"][i]
            clip["notes"].append(dict(id=key,start=start,duration=duration,pitch=pitch))
            lyrics["alignments"].append(dict(id="link."+key,voiceId=perf["voiceId"],
                unitIds=[unit["id"]],noteIds=[key]))
            symbols = unit["phonetics"][0]["symbols"]
            events = perf["phonemeEvents"]
            if len(symbols) > 1:
                events[-1]["duration"] -= 96
                events.append(dict(id="s."+key,unitId=unit["id"],alphabet="ipa",
                                   symbol="s",start=start-96,duration=96))
            events.append(dict(id="v."+key,unitId=unit["id"],noteId=key,alphabet="ipa",
                               symbol=symbols[-1],start=start,duration=duration))
            if k == 4:
                perf["pitchCurves"].append(dict(id="fall."+key,targetNoteId=key,unit="cents",
                    interpolation="linear",points=[dict(at=start,value=0),
                    dict(at=start+duration-240,value=0),dict(at=start+duration,value=-32)]))
    return encode(data)


def generate(root):
    root.mkdir(parents=True)
    for label in ("original","reverse"):
        render(root / label, reverse=label=="reverse", source=song())


def soften(job, raw):
    """Taper sustained vowels before a rest, including the final engine tail."""
    pcm = job["pcm"]
    if (pcm["rateHz"], pcm["channels"], pcm["format"]) != (48000, 1, "s16le"):
        raise ValueError("expected mono 48 kHz s16le")
    tail = job["capabilities"]["timing"]["tailFrames"]
    if len(raw) != 2*(pcm["frameCount"]+tail):
        raise ValueError("invalid stem length")
    out = bytearray(raw)
    rows = []
    phones = job["phonemes"]
    origin = pcm["startFrame"]
    for i, phone in enumerate(phones):
        if (phone["alphabet"] != "ipa" or phone.get("namespace") is not None
                or phone["symbol"] not in ("a","e","i","o","u","ɯ")):
            continue
        end = phone["endFrame"]
        length = end-phone["startFrame"]
        final = i == len(phones)-1
        if length < 14400:
            continue
        if final:
            if end != origin+pcm["frameCount"]:
                continue
        elif phones[i+1]["startFrame"]-end < 5760:
            continue
        # Use at most the last quarter of the vowel. Leave all event clocks intact.
        width = min(5760, length//4)
        a = end-width-origin
        b = end-origin + (tail if final else 0)
        if not 0 <= a < b <= len(raw)//2:
            raise ValueError("invalid vowel placement")
        for k in range(a,b):
            gain = .5+.5*math.cos(math.pi*(k-a)/(b-a-1))
            value, = struct.unpack_from("<h",raw,2*k)
            struct.pack_into("<h",out,2*k,round(value*gain))
        rows.append(dict(phone=phone["id"], startFrame=a+origin, endFrame=b+origin, final=final))
    return bytes(out), rows


def compare(takes):
    lead, lower = (takes[k] for k in ("voice.lead","voice.lower"))
    before = pair(lead,lower,focused=True)[2]
    changes = {}
    adjusted = []
    for job, raw, _ in (lead,lower):
        wet, rows = soften(job,raw)
        adjusted.append((job,wet,None))
        changes[job["voice"]["id"]] = rows
    after = pair(*adjusted,focused=True)[2]
    return changes, before, after


def audition(root):
    for label in ("original","reverse"):
        folder = root / label
        if (folder/"paired.ostf").read_bytes() != song():
            raise ValueError("unexpected song")
        takes = previous_by_voice(folder/"edit")
        changes, before, after = compare(takes)
        report = dict(sourceSha256=takes["voice.lead"][0]["sourceSha256"],
                      startFrame=takes["voice.lead"][0]["pcm"]["startFrame"],
                      frameCount=len(after), changes=changes, gains={})
        reel = []
        for name, mix in (("plain",before),("soft",after)):
            gain = 2048/rms(mix)
            report["gains"][name] = gain
            audio = [round(x*gain) for x in mix]
            save(folder/(name+".wav"), audio)
            if reel:
                reel.extend([0]*24000)
            reel.extend(audio)
        save(folder/"compare.wav",reel)
        (folder/"release.json").write_bytes(encode(report))


if __name__ == "__main__":
    root = Path(sys.argv[1])
    generate(root)
    audition(root)
