"""Verify an exact offline DAW region against a trusted local singing render."""
from negotiate import _check_singer, exchange
from reuse import previous_by_voice
from ostf_sdk._singing_checkpoints import _checkpoints
from ostf_sdk._singing_transport import _place, _prepare, _wire


def render_region(folder, source_sha256, routes, start, end, *, singer_bindings=None,
                  pad_ended=False, allow_full=False):
    """Return aligned s16le stems for absolute frame interval [start, end).

    The host supplies trusted commands indexed by voice ID. No command comes
    from a song or receipt. Unchanged input and deterministic output only.
    With pad_ended, extend only past verified tails to the latest stem end.
    With allow_full, engines without checkpoints rerender the original job.
    Optional singer_bindings must cover all voices, including silent ones.
    """
    if type(pad_ended) is not bool or type(allow_full) is not bool:
        raise ValueError("invalid region policy")
    if type(start) is not int or type(end) is not int or start >= end:
        raise ValueError("invalid frame interval")
    voices = previous_by_voice(folder)
    if set(routes) != set(voices):
        raise ValueError("expected one route per voice")
    if singer_bindings is not None and (not isinstance(singer_bindings, dict)
                                        or set(singer_bindings) != set(voices)):
        raise ValueError("expected one singer binding per voice")
    common = next(iter(voices.values()))[0]["pcm"]
    ends = {v: job["pcm"]["startFrame"] + len(pcm)//2 for v, (job, pcm, _) in voices.items()}
    limit = max(ends.values()) if pad_ended else min(ends.values())
    if start < common["startFrame"] or end > limit:
        raise ValueError("outside mix extent" if pad_ended else "outside common stem extent")
    plans = {}
    for voice, (job, pcm, points) in voices.items():
        if job["sourceSha256"] != source_sha256:
            raise ValueError("unexpected render source")
        shape = job["pcm"]
        origin = shape["startFrame"]
        if singer_bindings is not None:
            _check_singer(voice, singer_bindings[voice], job["capabilities"])
        if (not points and not allow_full) or job["unsupported"]:
            raise ValueError("requires supported phonemes and checkpoints")
        # Never interpolate engine state. Preserve later notes and release
        # context even when the requested interval ends inside a phone.
        index = next((i for i in reversed(range(len(points or ())))
                      if points[i]["frame"] <= start), None)
        context = job
        if index is not None and points[index]["frame"] > origin:
            resume = points[index]
            left = resume["frame"]
            context = _prepare(dict(job, resume=resume, phonemes=job["phonemes"][index:],
                                    pcm=dict(shape, startFrame=left,
                                             frameCount=origin+shape["frameCount"]-left)),
                               job["capabilities"], strict=True)
        else:
            index = 0
        plans[voice] = context, points[index:] if points else None, pcm, origin

    for voice, (job, _, _, _) in plans.items():
        caps = exchange(routes[voice], dict(protocol=job["protocol"], operation="capabilities"))
        if _wire(caps) != _wire(job["capabilities"]):
            raise ValueError("engine capabilities changed for " + voice)

    stems = {}
    for voice, (job, points, pcm, origin) in plans.items():
        padding = max(0, end-max(start, ends[voice]))
        if start >= ends[voice]:
            stems[voice] = dict(renderStartFrame=None, requestId=None,
                                audio=bytes(2*padding), paddingFrames=padding)
            continue
        reply = exchange(routes[voice], job)
        audio = _place(job, reply)
        restored = _checkpoints(job, reply.get("checkpoints")) if points else None
        left = job["pcm"]["startFrame"]
        if restored != points or audio != pcm[2*(left-origin):]:
            raise ValueError("render differs from verified suffix for " + voice)
        stems[voice] = dict(renderStartFrame=left, requestId=job["requestId"],
                            audio=audio[2*(start-left):2*(end-left)] + bytes(2*padding))
        if pad_ended:
            stems[voice]["paddingFrames"] = padding
    return dict(pcm=dict(common, startFrame=start, frameCount=end-start), stems=stems)
