"""Re-render an unchanged body interval and verify it against a saved stem."""
import argparse
import json
from pathlib import Path
import wave

from negotiate import _prepare, _wire, exchange
from reuse import previous, render


def plan(job, points, start, stop):
    """Plan a half-open interval in absolute 48 kHz frames, excluding the tail."""
    shape = job["pcm"]
    if (shape["rateHz"],shape["channels"],shape["format"])!=(48000,1,"s16le"):
        raise ValueError("expected mono signed 16-bit PCM at 48 kHz")
    origin = shape["startFrame"]
    end = origin+shape["frameCount"]
    if (type(start) is not int or type(stop) is not int
            or not origin <= start < stop <= end):
        raise ValueError("expected a nonempty interval inside the PCM body")
    caps = job["capabilities"]
    if not points or caps.get("range", {}).get("mode")!="bounded-lookahead/1":
        raise ValueError("bounded checkpoints required")
    events = job["phonemes"]
    # In a rest, restore the preceding event, never the next onset.
    first = next((k for k in reversed(range(len(events)))
                  if events[k]["startFrame"]<=start), None)
    # Before the first event the engine owns the leading audio. Start at
    # the original PCM origin, without borrowing state from a future onset.
    context=dict(job)
    if first is None:
        if "resume" in job:
            raise ValueError("leading audio requires an original render")
        begin=origin
        first=0
    else:
        begin=events[first]["startFrame"]
        context["resume"]=points[first]
    limit = min(end, stop+caps["timing"]["lookaheadFrames"])
    phones = [p for p in events[first:] if p["startFrame"]<limit]
    if phones:
        limit = max(limit, phones[-1]["endFrame"])
    pcm = dict(shape, startFrame=begin, frameCount=limit-begin)
    return _prepare(dict(context, phonemes=phones, pcm=pcm), caps)


def excerpt(folder, index, start, stop, command):
    if type(index) is not int or index<0:
        raise ValueError("expected a nonnegative stem index")
    job, saved, states = previous(folder,index)
    context = plan(job,states,start,stop)
    caps = exchange(command, dict(protocol=job["protocol"], operation="capabilities"))
    if _wire(caps)!=_wire(job["capabilities"]):
        raise ValueError("engine capabilities changed")
    _, reply, audio = render(command,context,None,exchange)
    offset = start-context["pcm"]["startFrame"]
    pos = start-job["pcm"]["startFrame"]
    count = stop-start
    clip = audio[2*offset:2*(offset+count)]
    if clip!=saved[2*pos:2*(pos+count)]:
        raise ValueError("interval differs from the verified stem")
    return clip, dict(requestId=job["requestId"], contextRequestId=reply["requestId"],
                      contextPcm=context["pcm"], pcm=dict(job["pcm"],startFrame=start,frameCount=count),
                      voiceId=job["voice"]["id"], diagnostics=reply["diagnostics"])


def save(dest, clip, report):
    dest.mkdir(parents=True)
    with wave.open(str(dest/"excerpt.wav"),"wb") as output:
        output.setparams((1,2,48000,0,"NONE","not compressed"))
        output.writeframes(clip)
    (dest/"excerpt.json").write_text(json.dumps(report,indent=2)+"\n",encoding="utf8")


if __name__=="__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder",type=Path)
    parser.add_argument("index",type=int)
    parser.add_argument("start",type=int)
    parser.add_argument("stop",type=int)
    parser.add_argument("dest",type=Path)
    parser.add_argument("engine",nargs=argparse.REMAINDER)
    args = parser.parse_args()
    if not args.engine:
        parser.error("supply the trusted engine command after the destination")
    save(args.dest,*excerpt(args.folder,args.index,args.start,args.stop,args.engine))
