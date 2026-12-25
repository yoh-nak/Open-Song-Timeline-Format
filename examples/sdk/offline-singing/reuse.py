"""Local, trusted render receipts. A failed integrity check never enables reuse."""
import base64
import hashlib
import json
import re
import wave

from ostf_sdk._offline_singing import _accept, _voice_frame_count
from ostf_sdk._singing_checkpoints import _checkpoints, _resume, _resume_from, _stateful, _verify_overlap
from ostf_sdk._singing_range import _digest, _splice, _window
from ostf_sdk._singing_transport import _place, _wire


def receipt(job, samples, points=None):
    h = hashlib.sha256(_wire(job))
    h.update(samples)
    if points is not None:
        h.update(_wire(points))
    return h.hexdigest()


def previous(folder, index):
    old = json.loads((folder / f"{index}.request.json").read_bytes())
    report = json.loads((folder / f"{index}.report.json").read_bytes())
    size = old["pcm"]["frameCount"] + old["capabilities"]["timing"]["tailFrames"]
    if (not 0 < size <= 32 * 48000 or old["requestId"] != _digest(old)
            or report["requestId"] != old["requestId"]
            or report.get("endPitch") != old.get("endPitch")
            or report.get("voiceId") != old["voice"]["id"]
            or report.get("engineId") != old["capabilities"]["engineId"]
            or report["outputPcm"] != dict(old["pcm"], frameCount=size)):
        raise ValueError("stale singing receipt")
    with wave.open(str(folder / f"{index}.wav"), "rb") as f:
        if f.getparams()[:4] != (1, 2, 48000, size):
            raise ValueError("stale singing WAV format")
        pcm = f.readframes(size)
    points = _checkpoints(old, report.get("checkpoints")) if _stateful(old) else None
    if len(pcm) != 2 * size or report.get("renderSha256") != receipt(old, pcm, points):
        raise ValueError("stale singing PCM")
    return old, pcm, points


def validate_bodies(jobs, voice_ends):
    """A set has one origin and either a common end or independently verified ends."""
    body = jobs[0]["pcm"]
    for job in jobs:
        count = _voice_frame_count(job, body["startFrame"]) if voice_ends else body["frameCount"]
        if count <= 0 or job["pcm"] != dict(body, frameCount=count):
            raise ValueError("inconsistent singing PCM clock or body length")


def previous_by_voice(folder):
    """Read one bounded local render. Numeric positions belong to that render only."""
    files = {p.name for p in folder.iterdir()
             if re.fullmatch(r"[0-9]+\.(?:request\.json|report\.json|wav)", p.name)}
    count = len(files) // 3
    if not 1 <= count <= 8 or files != {
            f"{i}.{suffix}" for i in range(count) for suffix in ("request.json", "report.json", "wav")}:
        raise ValueError("expected 1–8 complete, consecutively numbered singing stems")
    voices = {}
    for index in range(count):
        result = previous(folder, index)
        job = result[0]
        voice = job["voice"]["id"]
        if not isinstance(voice, str) or not voice or voice in voices:
            raise ValueError("invalid or duplicate prior voice ID")
        if index == 0:
            source = job["sourceSha256"]
        elif job["sourceSha256"] != source:
            raise ValueError("prior stems must share one source")
        voices[voice] = result
    jobs = [result[0] for result in voices.values()]
    different_ends = len({job["pcm"]["frameCount"] for job in jobs}) > 1
    validate_bodies(jobs, different_ends)
    return voices


def _final_rest_plan(old, job, points):
    """A single detached last vowel can change pitch and end, never its onset."""
    caps = job["capabilities"]
    policy = caps["range"]
    ahead = caps["timing"]["lookaheadFrames"]
    if (caps.get("finalRestResize") != "isolated-vowel/1" or not points
            or policy.get("boundaryReuse") != "rest-edge/1"
            or policy["mode"] != "bounded-lookahead/1" or not policy.get("stateFormat")
            or ahead <= 0 or old["pcm"]["frameCount"] == job["pcm"]["frameCount"]):
        return None

    def fixed(request):
        if len(request["phonemes"]) < 2 or len(request["notes"]) < 2:
            return None
        prev, last = request["phonemes"][-2:]
        note = request["notes"][-1]
        pcm = request["pcm"]
        if (last["alphabet"] != "ipa" or last.get("namespace") is not None
                or last["symbol"] not in ("a","i","u","e","o","ɛ")
                or last["resolvedNoteId"] != note["id"]
                or any(e["resolvedNoteId"] == note["id"] for e in request["phonemes"][:-1])
                or prev["endFrame"] + ahead >= last["startFrame"]
                or prev["end_tick"] >= last["start_tick"]
                or request["notes"][-2]["endFrame"] >= note["startFrame"]
                or (last["startFrame"],last["endFrame"],last["start_tick"],last["end_tick"])
                    != (note["startFrame"],note["endFrame"],note["startTick"],note["endTick"])
                or last["endFrame"] != pcm["startFrame"] + pcm["frameCount"]):
            return None
        local = [curve for curve in request["pitchCurves"] if curve["targetNoteId"] == note["id"]]
        if local:
            curve = local[0]
            if (caps.get("finalRestPitch") != "note-cents/1" or len(local) != 1
                    or set(curve) != {"id","targetNoteId","unit","interpolation","points"}
                    or curve["unit"] != "cents" or curve["interpolation"] not in ("linear","step")
                    or not curve["points"]):
                return None
            tick = note["startTick"] - request["clipStartTick"] - 1
            frame = note["startFrame"] - 1
            for pt in curve["points"]:
                if set(pt) != {"at","frame","value"} or not (tick < pt["at"] <= note["endTick"] - request["clipStartTick"]
                        and frame < pt["frame"] <= note["endFrame"] and -100 <= pt["value"] <= 100):
                    return None
                tick, frame = pt["at"], pt["frame"]
        def omit(obj, *keys):
            return {k:v for k,v in obj.items() if k not in keys}
        return _wire(dict(omit(request,"sourceSha256","requestId"),
                          pitchCurves=[c for c in request["pitchCurves"] if c["targetNoteId"] != note["id"]],
                          pcm=omit(pcm,"frameCount"),
                          notes=request["notes"][:-1]+[omit(note,"midi","endTick","endFrame")],
                          phonemes=request["phonemes"][:-1]+[omit(last,"end_tick","endFrame")]))

    original = fixed(old)
    if original is None or original != fixed(job):
        return None
    return _resume_from(job, points, job["phonemes"][-1]["startFrame"])


def render(command, job, prior, exchange):
    resizing = False
    stateful = _stateful(job)
    points = prior[2] if prior and stateful else None
    if stateful:
        plan = _resume(prior[0], job, points) if prior else None
        if plan is None and prior:
            plan = _final_rest_plan(prior[0], job, points)
            resizing = plan is not None
    else:
        plan = _window(prior[0], job) if prior else None
    if plan is None:
        reply = exchange(command, job)
        placed = _place(job, reply)
        del reply["audio"]
        reply["mode"] = "full"
        if stateful:
            points = _checkpoints(job, reply.get("checkpoints"))
    else:
        caps = job["capabilities"]
        placed = prior[1]
        reply = dict(protocol=job["protocol"], requestId=job["requestId"], pcm=job["pcm"],
                     engineId=caps["engineId"], voiceId=job["voice"]["id"], timing=caps["timing"],
                     supportedIPA=caps["supportedIPA"], previousRequestId=prior[0]["requestId"],
                     diagnostics=[dict(e, code="unsupported-phoneme", action="silence")
                                  for e in job["unsupported"]], mode="reused")
        if "endPitch" in job:
            reply["endPitch"] = job["endPitch"]
        if plan:
            context, start, end = plan
            answer = exchange(command, context)
            rendered = _place(context, answer)
            if stateful:
                suffix = _checkpoints(context, answer.get("checkpoints"))
                points = points[:-len(suffix)] + suffix
                _verify_overlap(job, plan, placed, rendered)
                reply["resumedAt"] = context["pcm"]["startFrame"]
                reply["verifiedOverlapFrames"] = start - reply["resumedAt"]
            if resizing:
                # Replace through the new release, dropping any obsolete old tail.
                prefix = 2*(start-job["pcm"]["startFrame"])
                offset = 2*(start-context["pcm"]["startFrame"])
                if not 0 <= prefix <= len(placed) or len(rendered)-offset != 2*(end-start):
                    raise ValueError("invalid resized suffix")
                placed = placed[:prefix] + rendered[offset:]
            else:
                placed = _splice(job, placed, plan, rendered)
            reply.update(mode="partial", contextPcm=context["pcm"], contextRequestId=context["requestId"],
                         replacedFrames=[start, end])
        body = placed[:job["pcm"]["frameCount"] * 2]
        _accept(job, dict(reply, audio=base64.b64encode(body).decode()))
    if stateful:
        reply["checkpoints"] = _checkpoints(job, points)
    reply["renderSha256"] = receipt(job, placed, points)
    reply["outputPcm"] = dict(job["pcm"], frameCount=len(placed)//2)
    return job, reply, placed
