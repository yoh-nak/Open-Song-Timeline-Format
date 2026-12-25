"""OSTFPCM1 prepared-state writer. Run on a control worker, never in process()."""
import struct


def prepare_voice(source, saved, registry, voice_id, start, end, **options):
    """Return (CLAP state bytes, provenance) for one approved cast region.

    Set PYTHONPATH to the offline-singing and phoneme-window examples and sdk/python/src.
    Supply project and approved as for cast_fallback.bounce, or None for a complete live cast.
    """
    from cast_fallback import bounce
    if (not isinstance(voice_id, str) or not voice_id.strip()
            or type(start) is not int or type(end) is not int
            or not 0 <= start < end <= 2147483647*48000 or end-start > 60*48000):
        raise ValueError("invalid voice or absolute 48 kHz region")
    reply = bounce(source, saved, registry, start, end, voice_id=voice_id, **options)
    pcm = reply.pop("audio")
    if (reply["voiceId"] != voice_id or reply["startFrame"] != start
            or reply["frameCount"] != end-start or len(pcm) != 2*(end-start)):
        raise ValueError("voice PCM contract mismatch")
    return encode_voice(pcm, start, end-start), reply


def encode_voice(pcm, start, frames):
    """Encode a checked 48 kHz mono s16le stem with an absolute frame origin."""
    if (type(start) is not int or type(frames) is not int or start < 0
            or not 0 < frames <= 60*48000 or start+frames > 2147483647*48000
            or len(pcm) != 2*frames):
        raise ValueError("invalid voice PCM extent")
    return struct.pack("<8sIIQ", b"OSTFPCM1", 48000, frames, start) + pcm


def prepare_request(request, snapshots, registry, *, cache=None):
    """Resolve a copied CLAP request on a worker. Snapshot IDs are host-owned and never reused.

    snapshots[id] = (score_bytes, cast_bytes, options_for_prepare_voice).
    Return (ticket, OSTFPCM1 bytes, provenance). Keep tickets scoped to the instance.
    Use one RegionCache per session, serially on the worker, across immutable edits.
    The cache is host-owned and never part of a snapshot or plugin state.
    """
    import json
    from cast_routes import _unique
    keys = {"ticket", "snapshot", "start", "frames", "voice", "route"}
    if not isinstance(request, dict) or request.keys() != keys:
        raise ValueError("invalid render request")
    for key in ("ticket", "snapshot", "start", "frames"):
        if type(request[key]) is not int or not 0 <= request[key] < 2**64:
            raise ValueError("invalid render request integer")
    ticket, snapshot = request["ticket"], request["snapshot"]
    if not ticket or not snapshot or snapshot not in snapshots:
        raise ValueError("unknown snapshot or ticket")
    voice, route = request["voice"], request["route"]
    if not all(isinstance(v, str) and v.strip() and "\0" not in v for v in (voice, route)):
        raise ValueError("invalid voice or route")
    source, saved, options = snapshots[snapshot]
    cast = json.loads(saved.decode("utf8"), object_pairs_hook=_unique)
    if voice not in cast["voices"] or cast["voices"][voice]["route"] != route:
        raise ValueError("voice or route does not match snapshot")
    start = request["start"]
    if "cache" in options:
        raise ValueError("render cache belongs to the session")
    state, info = prepare_voice(source, saved, registry, voice, start, start+request["frames"],
                                cache=cache, **options)
    return ticket, state, dict(info, snapshot=snapshot, route=route)
