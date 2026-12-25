"""Offline mono stem replacement. The receiver needs only the Python standard library."""
from hashlib import sha256


def make_stem_patch(before, after, voice_id):
    """Compare two verified render directories by voice, never by stem index."""
    from reuse import previous_by_voice

    def load(folder):
        voices = previous_by_voice(folder)
        if voice_id not in voices:
            raise ValueError("missing stem")
        return voices[voice_id]

    (old, x, _), (new, y, _) = load(before), load(after)
    shape = old["pcm"]
    if (shape != new["pcm"] or len(x) != len(y) or
            (shape["rateHz"], shape["format"], shape["channels"]) != (48000,"s16le",1)):
        raise ValueError("incompatible stem layout")
    return _stem_span(voice_id, shape["startFrame"], old["requestId"], new["requestId"], x, y)


def _stem_span(voice_id, origin, before_id, after_id, x, y):
    """Two previously verified, aligned 48 kHz mono s16le regions."""
    from negotiate import _pcm_difference
    diff = _pcm_difference(x, y, origin)
    start = diff["startFrame"] if diff["changedFrameCount"] else origin
    end = diff["endFrame"] if diff["changedFrameCount"] else origin
    return dict(format="stem-patch/1", voiceId=voice_id, origin=origin, frames=len(x)//2,
                beforeId=before_id, afterId=after_id,
                beforeSha256=sha256(x).hexdigest(), afterSha256=sha256(y).hexdigest(),
                startFrame=start, endFrame=end), y[2*(start-origin):2*(end-origin)]


def apply_stem_patch(pcm, header, payload, *, voice_id, origin, before_id, after_id, after_sha256):
    """Return new immutable PCM or raise ValueError. Host supplies trusted target metadata."""
    fields = {"format","voiceId","origin","frames","beforeId","afterId","beforeSha256",
              "afterSha256","startFrame","endFrame"}
    if (not isinstance(header,dict) or set(header)!=fields or header["format"]!="stem-patch/1"
            or type(pcm) is not bytes or type(payload) is not bytes or type(origin) is not int
            or not isinstance(voice_id,str) or not voice_id
            or any(type(header[k]) is not int for k in ("origin","frames","startFrame","endFrame"))
            or any(not isinstance(v,str) or not v for v in (before_id,after_id,after_sha256))):
        raise ValueError("invalid stem patch")
    if (header["voiceId"]!=voice_id or header["origin"]!=origin
            or header["beforeId"]!=before_id or header["afterId"]!=after_id
            or header["afterSha256"]!=after_sha256 or header["beforeSha256"]!=sha256(pcm).hexdigest()):
        raise ValueError("stale stem patch")
    start, end = header["startFrame"]-origin, header["endFrame"]-origin
    if (not 0 < header["frames"] <= 32*48000 or len(pcm)!=2*header["frames"]
            or not 0 <= start <= end <= header["frames"] or len(payload)!=2*(end-start)
            or (start==end and start!=0)):
        raise ValueError("invalid stem interval")
    result = pcm[:2*start]+payload+pcm[2*end:]
    if sha256(result).hexdigest()!=after_sha256:
        raise ValueError("stem patch result mismatch")
    return result


def make_stem_suffix(before, after, voice_id):
    """Replace a resized mono stem from its first differing sample to the new end."""
    from reuse import previous_by_voice

    old, x, _ = previous_by_voice(before)[voice_id]
    new, y, _ = previous_by_voice(after)[voice_id]
    origin = old["pcm"]["startFrame"]
    for job, pcm in ((old,x), (new,y)):
        shape = job["pcm"]
        if ((shape["startFrame"], shape["rateHz"], shape["channels"], shape["format"])
                != (origin, 48000, 1, "s16le") or not 0 < len(pcm) <= 2*32*48000 or len(pcm)%2):
            raise ValueError("incompatible suffix layout")
    if len(x) == len(y):
        raise ValueError("use a fixed-length patch")
    first = next((i for i, (a,b) in enumerate(zip(x,y)) if a != b), min(len(x),len(y)))//2
    return dict(format="stem-suffix/1", voiceId=voice_id, origin=origin, frames=len(x)//2,
                beforeId=old["requestId"], afterId=new["requestId"],
                beforeSha256=sha256(x).hexdigest(), afterSha256=sha256(y).hexdigest(),
                startFrame=origin+first, endFrame=origin+len(y)//2), y[2*first:]
