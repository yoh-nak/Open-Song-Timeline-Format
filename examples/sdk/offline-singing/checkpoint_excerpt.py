"""Re-render an unchanged body interval and verify it against a saved stem."""
import argparse
import json
from pathlib import Path
import wave
import subprocess

from negotiate import _prepare, _wire, exchange
from reuse import previous, receipt, render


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


def _empty_policy(code):
    if code is not None and (type(code) is not int or not 1<=code<=125):
        raise ValueError("expected an adapter exit code from 1 to 125")


def _context_audio(command,context,job,saved,states,empty_exit_code,transport):
    """Only a configured adapter refusal of a leading empty job permits playback."""
    _empty_policy(empty_exit_code)
    try:
        _,reply,audio=render(command,context,None,transport)
    except subprocess.CalledProcessError as exc:
        if (empty_exit_code is None or exc.returncode!=empty_exit_code
                or context["phonemes"] or "resume" in context
                or context["pcm"]["startFrame"]!=job["pcm"]["startFrame"]
                or context["pcm"]["frameCount"]>job["phonemes"][0]["startFrame"]-job["pcm"]["startFrame"]):
            raise
        # previous() verified this exact snapshot, including the checkpoint bytes.
        size=2*context["pcm"]["frameCount"]
        return saved[:size],dict(contextRequestId=context["requestId"],source="verified-stem",
                                 renderSha256=receipt(job,saved,states),
                                 diagnostics=[dict(code="empty-context-refused",exitCode=exc.returncode)])
    info=dict(contextRequestId=reply["requestId"],diagnostics=reply["diagnostics"])
    if empty_exit_code is not None:
        info["source"]="resynthesized"
    return audio,info


def excerpt(folder, index, start, stop, command, *, empty_exit_code=None):
    if type(index) is not int or index<0:
        raise ValueError("expected a nonnegative stem index")
    job, saved, states = previous(folder,index)
    context = plan(job,states,start,stop)
    caps = exchange(command, dict(protocol=job["protocol"], operation="capabilities"))
    if _wire(caps)!=_wire(job["capabilities"]):
        raise ValueError("engine capabilities changed")
    audio,info = _context_audio(command,context,job,saved,states,empty_exit_code,exchange)
    offset = start-context["pcm"]["startFrame"]
    pos = start-job["pcm"]["startFrame"]
    count = stop-start
    clip = audio[2*offset:2*(offset+count)]
    if clip!=saved[2*pos:2*(pos+count)]:
        raise ValueError("interval differs from the verified stem")
    return clip, dict(requestId=job["requestId"], **info,
                      contextPcm=context["pcm"], pcm=dict(job["pcm"],startFrame=start,frameCount=count),
                      voiceId=job["voice"]["id"])


def save(dest, clip, report):
    dest.mkdir(parents=True)
    with wave.open(str(dest/"excerpt.wav"),"wb") as output:
        output.setparams((1,2,48000,0,"NONE","not compressed"))
        output.writeframes(clip)
    (dest/"excerpt.json").write_text(json.dumps(report,indent=2)+"\n",encoding="utf8")


if __name__=="__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--empty-exit-code",type=int,choices=range(1,126),metavar="N",
                        help="trusted adapter refusal code for empty leading contexts only")
    parser.add_argument("folder",type=Path)
    parser.add_argument("index",type=int)
    parser.add_argument("start",type=int)
    parser.add_argument("stop",type=int)
    parser.add_argument("dest",type=Path)
    parser.add_argument("engine",nargs=argparse.REMAINDER)
    args = parser.parse_args()
    if not args.engine:
        parser.error("supply the trusted engine command after the destination")
    save(args.dest,*excerpt(args.folder,args.index,args.start,args.stop,args.engine,empty_exit_code=args.empty_exit_code))
