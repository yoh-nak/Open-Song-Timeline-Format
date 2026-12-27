"""Render an explicit score voice to OSTFPCM1 for an offline plugin host."""
from hashlib import sha256
import argparse
import json
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import wave

HERE = Path(__file__).resolve().parent
OFFLINE = HERE.parent
PATHS = [str(HERE), str(OFFLINE), str(OFFLINE.parent/"phoneme-window"),
         str(OFFLINE.parents[2]/"sdk/python/src")]
sys.path[:0] = PATHS
os.environ["PYTHONPATH"] = os.pathsep.join(PATHS)

from bank_route import bank_route
from cast_routes import resolve_cast
from prepare import encode_voice
from breath_placement import separate_breaths, place_breaths
from xsampa_host import render

PINS = {
    "extended": "ca44c7be0f98f5e976bee2d0634bf1cc36b5cefedc0f874b605520853c507ba5",
    "compact-wide": "aa9a57a13a591f61721fcfebd46b63ff3e79673185d0143278dd56cd868c7769",
}


NASAL_LINKS = ("--nasal-m", "--nasal-n", "--nasal-blend", "--nasal-balance",
               "--nasal-slide", "--nasal-closure", "--nasal-support", "--nasal-n-support")


def enable_nasals(command, *, curved=False):
    """Apply the local reference engine's controls only to that engine."""
    if command[:3] != [sys.executable, "-B", str(OFFLINE/"continuous.py")]:
        raise ValueError("nasal links require the reference formant engine")
    command.extend(NASAL_LINKS)
    if curved:
        command.append("--nasal-curve")


def _time_missing(source, *, fill_untimed=False):
    """Project unambiguous lyric units on a worker copy, never rewrite authored events."""
    from bisect import bisect_left
    from ostf_sdk._offline_singing import _clock
    from ostf_sdk._singing import _phones, _onset_frames, _RATE

    doc = json.loads(source)
    lyrics = doc["lyrics"]
    tracks = {t["id"]:t for t in doc["tracks"]}
    units = {u["id"]:u for u in lyrics["units"]}
    frame = _clock(doc, rate=_RATE)
    # Authored identifiers can already occupy the reference worker namespace.
    reserved = set()
    if fill_untimed:
        reserved = {event["id"] for track in tracks.values() for clip in track.get("clips", [])
                    for perf in clip.get("vocalPerformances", []) for event in perf.get("phonemeEvents", [])}
    generated = 0
    for index, voice in enumerate(lyrics["voices"]):
        clips = tracks[voice["trackId"]]["clips"]
        if len(clips) != 1:
            continue
        clip = clips[0]
        performances = clip.setdefault("vocalPerformances",[])
        if not performances:
            performances.append(dict(id=f"auto.perf.{index}",voiceId=voice["id"]))
        if len(performances) != 1 or performances[0].get("voiceId") != voice["id"]:
            continue
        perf = performances[0]
        authored = perf.get("phonemeEvents",[])
        if authored != [] and not fill_untimed:
            continue
        notes = {n["id"]:n for n in clip["notes"]}
        events = []
        covered = {e.get("unitId") for e in authored}
        for link in lyrics["alignments"]:
            if link["voiceId"] != voice["id"]:
                continue
            # Do not add phones to a unit containing any hand-timed material.
            # A partially timed melisma remains subject to the existing validator.
            if covered.intersection(link["unitIds"]):
                continue
            if len(link["unitIds"]) != 1 or not link["noteIds"]:
                raise ValueError("explicit timing required for "+link["id"])
            unit = units[link["unitIds"][0]]
            phones,_,issue = _phones(unit)
            if issue:
                raise ValueError("unsupported untimed pronunciation: "+unit["id"])
            previous_end = None
            for note_id in link["noteIds"]:
                note = notes[note_id]
                a = clip["start"]+note["start"]
                b = a+note["duration"]
                if previous_end is not None and (a != previous_end or phones[-1]=="ɴ"):
                    raise ValueError("explicit timing required for detached hold: "+link["id"])
                symbols = phones if previous_end is None else phones[-1:]
                boundaries = [a,b]
                if len(symbols)==2:
                    target = frame(a)+_onset_frames(dict(phones=symbols,start=frame(a),end=frame(b)))
                    cut = a+bisect_left(range(a,b),target,key=frame)
                    if not a < cut < b:
                        raise ValueError("note too short for onset: "+note_id)
                    boundaries.insert(1,cut)
                for symbol,left,right in zip(symbols,boundaries,boundaries[1:]):
                    generated += 1
                    while f"auto.phone.{generated}" in reserved:
                        generated += 1
                    events.append(dict(id=f"auto.phone.{generated}",unitId=unit["id"],noteId=note_id,
                                       alphabet="ipa",symbol=symbol,start=left-clip["start"],duration=right-left))
                previous_end = b
        if not events:
            continue
        if authored:
            if any("unitId" not in e for e in authored):
                raise ValueError("explicit unit required for mixed timing: "+voice["id"])
            if any(a["start"]>b["start"] for a,b in zip(authored,authored[1:])):
                raise ValueError("unordered authored timing: "+voice["id"])
        merged = sorted(authored+events,key=lambda e:e["start"])
        if authored:
            # Fail closed when an inferred span would mask a manual pickup or tail.
            end = generated_end = None
            for e in merged:
                manual = e["id"] in reserved
                limit = generated_end if manual else end
                if limit is not None and e["start"] < limit:
                    raise ValueError("mixed timing overlaps: "+e["id"])
                right = e["start"]+e["duration"]
                end = right if end is None else max(end,right)
                if not manual:
                    generated_end = right
        perf["phonemeEvents"] = merged
    return json.dumps(doc,ensure_ascii=False,separators=(",",":")).encode() if generated else source


def _sustain_plan(job, packet, pin, source_hash, spans, voice_start):
    """Worker metadata only. The host must retain its reviewed score and singer."""
    from duet_preview import VOWELS
    if len(job["notes"]) != 1 or job["unsupported"]:
        raise ValueError("sustain requires one fully supported note")
    note = job["notes"][0]
    vowels = [e for e in job["phonemes"] if e["alphabet"]=="ipa" and
              e.get("namespace") is None and e["symbol"] in VOWELS]
    if len(vowels) != 1 or vowels[0]["resolvedNoteId"] != note["id"]:
        raise ValueError("sustain requires one aligned IPA vowel")
    event = vowels[0]
    a = max(note["startFrame"], event["startFrame"])
    b = min(note["endFrame"], event["endFrame"])
    if b-a < 4800 or any(left < b and right > a for left,right,_,_ in spans):
        raise ValueError("sustain needs at least 100 ms of clear vowel")
    return dict(format="vocal-sustain/1",sourceSha256=source_hash,packetSha256=sha256(packet).hexdigest(),
                requestId=job["requestId"],singerBinding=pin,voiceId=job["voice"]["id"],
                noteId=note["id"],eventId=event["id"],unitId=event["unit_id"],ipa=event["symbol"],
                root=note["midi"],rateHz=48000,voiceStartFrame=voice_start,startFrame=a,endFrame=b,includesAir=bool(spans))


def run(source, voice, singer, bank=None, digest=None, *, nasal_links=False,
        start=None, frames=None, nasal_curve=False, sustain_plan=False, fill_untimed=False):
    region = start is not None or frames is not None
    if sustain_plan and region:
        raise ValueError("sustain requires the complete packet")
    source_hash = sha256(source).hexdigest()
    if region and (type(start) is not int or type(frames) is not int or start < 0
                   or not 0 < frames <= 60*48000 or start+frames > 2147483647*48000):
        raise ValueError("supply --start and --frames together for a positive span up to 60 s")
    score = json.loads(source)
    ids = [v["id"] for v in score["lyrics"]["voices"]]
    if voice not in ids or len(ids)!=len(set(ids)):
        raise ValueError("unknown or duplicate voice ID")
    source, spans = separate_breaths(source,score,voice,ids)
    source = _time_missing(source,fill_untimed=fill_untimed)
    if bank:
        command, pin = bank_route(bank, digest)
    else:
        command = [sys.executable, "-B", str(OFFLINE/"continuous.py"), "--glottal",
                   "--shared-boundary-resume", "--singer-binding", "--singer", singer]
        pin = dict(format="offline-singer/1", model=None, voicebank=None,
                   singer=dict(id=singer, version="1", sha256=PINS[singer]))
    if nasal_links or nasal_curve:
        enable_nasals(command, curved=nasal_curve)
    # The reference worker uses one explicitly selected bank for the full score.
    saved = json.dumps(dict(format="offline-cast/1", sourceSha256=sha256(source).hexdigest(),
                            voices={key:dict(route="selected", binding=pin) for key in ids})).encode()
    options = resolve_cast(source, saved, {"selected":(command, pin)})
    with TemporaryDirectory() as tmp:
        folder = Path(tmp)/"take"
        reports, audit = render(source, folder, **options)
        if not reports:
            raise ValueError(str(audit.get("diagnostics", "unsupported pronunciation")))
        index = next(i for i,r in enumerate(reports) if r["voiceId"] == voice)
        report = reports[index]
        shape = report["outputPcm"]
        if report["singerBinding"] != pin:
            raise ValueError("singer mismatch")
        with wave.open(str(folder/f"{index}.wav")) as stream:
            if stream.getparams()[:4] != (1, 2, 48000, shape["frameCount"]):
                raise ValueError("unexpected stem format")
            origin, count = shape["startFrame"], shape["frameCount"]
            pcm = stream.readframes(count)
            if len(pcm) != 2*count:
                raise ValueError("short voice PCM")
        if spans:
            origin,pcm = place_breaths(score,voice,spans,origin,pcm)
            count = len(pcm)//2
        if not region:
            start,frames = origin,count
        elif start < origin or start+frames > origin+count:
            raise ValueError(f"requested region outside voice extent [{origin}, {origin+count})")
        pcm = pcm[2*(start-origin):2*(start-origin+frames)]
        packet = encode_voice(pcm, start, frames)
        if sustain_plan:
            from reuse import previous
            job,verified,_ = previous(folder,index)
            if (job["voice"]["id"] != voice or job["capabilities"]["singerBinding"] != pin
                    or verified != pcm[2*(shape["startFrame"]-start):][:len(verified)]):
                raise ValueError("stale vocal sample")
            return packet, _sustain_plan(job,packet,pin,source_hash,spans,shape["startFrame"])
        return packet


def _recorded_packet(args,source):
    """Only open a reviewed local host map bound to this score and voice."""
    from formant_bank import _unique
    from recorded_voice import Recording, prepare_score_phrase
    if args.fill_untimed or args.sustain_plan or args.nasal_links or args.nasal_curve:
        raise ValueError("recordings require explicit timing and one-shot playback")
    with args.recordings.open("rb") as f:
        raw = f.read(1048577)
    if len(raw)>1048576 or sha256(raw).hexdigest()!=args.recordings_sha256:
        raise ValueError("stale or oversized recordings map")
    data = json.loads(raw,object_pairs_hook=_unique)
    if not isinstance(data,dict):
        raise ValueError("invalid recordings map")
    fields_required = {"format","sourceSha256","voiceId","notes"}
    if data.get("format")=="recorded-phrase/3":
        fields_required.update(("deliveryDepth","fitFricatives"))
    elif data.get("format")=="recorded-phrase/2":
        fields_required.add("deliveryDepth")
    elif data.get("format")!="recorded-phrase/1":
        raise ValueError("unsupported recordings map version")
    if (set(data)!=fields_required or data["voiceId"]!=args.voice
            or data["sourceSha256"]!=sha256(source).hexdigest()
            or not isinstance(data["notes"],dict) or not 1<=len(data["notes"])<=1024):
        raise ValueError("recordings map does not match score or voice")
    selected,registry = {},{}
    for note,fields in data["notes"].items():
        if (not isinstance(fields,dict) or not isinstance(fields.get("ipa"),list)
                or not isinstance(fields.get("path"),str)):
            raise ValueError("invalid recording selection")
        path = Path(fields.pop("path"))
        if not path.is_absolute() or path.suffix.lower()!=".wav":
            raise ValueError("host must register an absolute WAV path")
        fields["ipa"]=tuple(fields["ipa"])
        entry = Recording(**fields)
        if entry in registry and registry[entry]!=path:
            raise ValueError("ambiguous registered WAV")
        selected[note]=entry
        registry[entry]=path
    packet = prepare_score_phrase(source,args.voice,selected,registry,
                                  delivery_depth=data.get("deliveryDepth",1.),
                                  fit_fricatives=data.get("fitFricatives",False))
    if args.start is None and args.frames is None:
        return packet
    import struct
    count,origin = struct.unpack_from("<IQ",packet,12)
    if (args.start is None or args.frames is None or args.start<origin or args.frames<=0
            or args.start+args.frames>origin+count):
        raise ValueError("requested region outside recorded phrase")
    offset = 24+2*(args.start-origin)
    return encode_voice(packet[offset:offset+2*args.frames],args.start,args.frames)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--score", type=Path, required=True)
    parser.add_argument("--voice", required=True)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--singer", choices=PINS)
    group.add_argument("--bank", type=Path)
    group.add_argument("--recordings", type=Path,help="trusted recorded-phrase/1, /2 or /3 host map")
    parser.add_argument("--recordings-sha256")
    parser.add_argument("--recording-receipt",action="store_true",
                        help="print a full recorded-phrase packet binding on stdout")
    parser.add_argument("--bank-sha256")
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--fill-untimed", action="store_true",
                        help="infer only whole lyric units without authored phone events")
    parser.add_argument("--sustain-plan", action="store_true",
                        help="print verified single-note vowel metadata as JSON on stdout")
    parser.add_argument("--nasal-curve", action="store_true",
                        help="include nasal links and follow pitch across pre-note m/n")
    parser.add_argument("--nasal-links", action="store_true",
                        help="connect timed IPA m/n to neighboring vowels")
    parser.add_argument("--start", type=int, help="absolute first frame at 48 kHz, requires --frames")
    parser.add_argument("--frames", type=int, help="number of frames to export, requires --start")
    args = parser.parse_args()
    if args.recording_receipt and (not args.recordings or args.start is not None or args.frames is not None):
        parser.error("recording receipt requires a full recorded phrase")
    if bool(args.recordings) != bool(args.recordings_sha256):
        parser.error("supply --recordings and --recordings-sha256 together")
    if bool(args.bank) != bool(args.bank_sha256):
        parser.error("supply --bank and --bank-sha256 together")
    try:
        with args.score.open("rb") as f:
            source = f.read(1048577)
        if len(source)>1048576:
            raise ValueError("score exceeds 1 MiB")
        if args.recordings:
            result = _recorded_packet(args,source)
        else:
            result = run(source, args.voice, args.singer, args.bank, args.bank_sha256,
                     nasal_links=args.nasal_links, nasal_curve=args.nasal_curve, start=args.start, frames=args.frames,
                     sustain_plan=args.sustain_plan,fill_untimed=args.fill_untimed)
        if args.sustain_plan:
            result, plan = result
        with args.output.open("xb") as f:
            f.write(result)
        if args.sustain_plan:
            print(json.dumps(plan,allow_nan=False))
        if args.recording_receipt:
            import struct
            rate,frames,origin=struct.unpack_from("<IIQ",result,8)
            print(json.dumps(dict(format="recorded-render/1",voiceId=args.voice,
                                  sourceSha256=sha256(source).hexdigest(),
                                  recordingsSha256=args.recordings_sha256,
                                  packetSha256=sha256(result).hexdigest(),rateHz=rate,
                                  firstFrame=origin,frames=frames)))
    except (ValueError, OSError, KeyError, TypeError, subprocess.SubprocessError) as exc:
        issues = getattr(exc, "notation", {}).get("diagnostics", [])
        print(str(issues or exc)[:450], file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
