"""One offline host transaction on stdin/stdout. Never loads a plugin or runs a command."""
import base64
import hashlib
import json
import sys

from negotiate import _mix_pcm, _mix_plan, _plan_voice, _project_score, _VERSION, _wire
from reuse import render, receipt

PROTOCOL = "singing-host/1"


def send(kind, **fields):
    sys.stdout.buffer.write(_wire(dict(protocol=PROTOCOL, kind=kind, **fields))+b"\n")
    sys.stdout.buffer.flush()


def receive():
    line = sys.stdin.buffer.readline(64*1024*1024+1)
    if not line.endswith(b"\n") or len(line) > 64*1024*1024:
        raise ValueError("missing or oversized message")
    data = json.loads(line)
    if not isinstance(data, dict) or data.get("protocol") != PROTOCOL:
        raise ValueError("host protocol mismatch")
    return data


def transaction():
    request = receive()
    mode = request.get("kind")
    if mode not in ("inspect", "render", "refresh"):
        raise ValueError("expected inspect, render or refresh")
    fields = {"protocol","kind","score"} | ({"planId"} if mode != "inspect" else set())
    if mode == "refresh":
        fields.add("previous")
    if set(request) != fields:
        raise ValueError("unexpected request fields")
    source = base64.b64decode(request["score"], validate=True)
    sequence = 0

    def exchange(voice, message):
        nonlocal sequence
        sequence += 1
        send("call", sequence=sequence, voiceId=voice, message=message)
        reply = receive()
        if (reply.get("kind") != "reply" or type(reply.get("sequence")) is not int
                or reply["sequence"] != sequence or reply.get("voiceId") != voice
                or not isinstance(reply.get("message"),dict)):
            raise ValueError("engine reply does not match call")
        return reply["message"]

    result = project(source, exchange, request.get("planId"), previous=request.get("previous"),
                     inspect_only=mode == "inspect")
    if result["kind"] == "audio":
        for item in [result, *result["stems"]]:
            item["audio"] = base64.b64encode(item["audio"]).decode("ascii")
    send(**result)


def project(source, exchange, expected, *, inspect_only, previous=None):
    """Shared preflight and placement. Keep PCM binary until the wire boundary."""
    voices, expansions = _project_score(source)
    jobs, plans = [], []
    seen = set()
    for voice in voices:
        key = voice["voice"]["id"]
        if key in seen:
            raise ValueError("duplicate voice ID")
        seen.add(key)
        caps = exchange(key,dict(protocol=_VERSION,operation="capabilities"))
        job, details = _plan_voice(voice, caps, {}, {}, expansions, False, False, limits=None)
        jobs.append((key,job))
        plans.append(dict(job=job, **details))
    if not jobs:
        raise ValueError("no singing voices")
    layout = _mix_plan(jobs)
    plan_id = hashlib.sha256(_wire([j["requestId"] for _,j in jobs])).hexdigest()
    blocked = any(job["unsupported"] for _,job in jobs)
    if inspect_only:
        return dict(kind="plan", planId=plan_id, sourceSha256=layout["sourceSha256"], ready=not blocked,
             voices=plans, pcm=layout["pcm"])
    if expected != plan_id:
        return dict(kind="error", code="stale-plan")
    if blocked:
        return dict(kind="error", code="unsupported-phoneme", voices=plans)
    # No audio leaves the worker until every reply passes the transport checks.
    # Only a host-local snapshot is eligible. Preserve Python number spelling
    # across the JS round trip by carrying the job and checkpoints as bytes.
    prior = {}
    if previous is not None:
        if not isinstance(previous, list) or len(previous) > 8:
            raise ValueError("invalid previous stems")
        for entry in previous:
            state = json.loads(base64.b64decode(entry["state"], validate=True))
            old, points = state["job"], state["points"]
            key = old["voice"]["id"]
            raw = base64.b64decode(entry["audio"], validate=True)
            size = old["pcm"]["frameCount"] + old["capabilities"]["timing"]["tailFrames"]
            if (key in prior or len(raw) != 2*size or
                    receipt(old, raw, points) != state["digest"]):
                raise ValueError("stale local render")
            prior[key] = old, raw, points
    results = [render(key,job,prior.get(key),exchange) for key,job in jobs]
    stems = [dict(voiceId=key, requestId=job["requestId"], engineId=report["engineId"],
                  pcm=report["outputPcm"], diagnostics=report["diagnostics"],
                  audio=raw)
             for (key,_),(job,report,raw) in zip(jobs,results,strict=True)]
    for stem,(job,_,_) in zip(stems,results,strict=True):
        if "voiceSelection" in job["capabilities"]:
            stem["voiceSelection"] = job["capabilities"]["voiceSelection"]
    if previous is not None:
        for stem,(job,report,_) in zip(stems,results,strict=True):
            state = dict(job=job, points=report.get("checkpoints"), digest=report["renderSha256"])
            stem["state"] = base64.b64encode(_wire(state)).decode("ascii")
            stem["update"] = {k:report[k] for k in ("mode","replacedFrames","resumedAt",
                              "verifiedOverlapFrames","previousRequestId") if k in report}
    return dict(kind="audio",planId=plan_id,sourceSha256=layout["sourceSha256"],stems=stems,
         pcm=layout["pcm"],audio=_mix_pcm(layout,results))


if __name__ == "__main__":
    try:
        transaction()
    except (ValueError, KeyError, TypeError, IndexError, OverflowError, AttributeError) as exc:
        send("error",code="invalid-exchange",detail=str(exc)[:256])
