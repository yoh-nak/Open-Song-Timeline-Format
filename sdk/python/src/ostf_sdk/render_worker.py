"""One transaction over private worker pipes for host-rendered stereo float32."""
from fractions import Fraction
from hashlib import sha256
import json
import math
import struct
import sys
from tempfile import TemporaryFile

from .conversion_worker import Problem, require, receive, send

MAX_FRAMES = 120_000_000
MAX_BLOCK = 65536
MAX_OUTPUT = 1024**3
TARGETS = {
    "wav@1": ("wav", {16: "pcm_s16le", 24: "pcm_s24le", 32: "pcm_f32le"}),
    "aiff@1": ("aiff", {16: "pcm_s16be", 24: "pcm_s24be"}),
    "flac@1": ("flac", {16: "flac", 24: "flac"}),
    "vorbis@1": ("ogg", dict.fromkeys((96, 128, 160, 192, 224, 256), "libvorbis")),
    "opus@1": ("opus", dict.fromkeys((64, 96, 128, 160, 192, 256), "libopus")),
    "mp3@1": ("mp3", dict.fromkeys((128, 192, 256, 320), "libmp3lame")),
    "aac-m4a@1": ("ipod", dict.fromkeys((96, 128, 160, 192), "aac")),
}


def backend():
    try:
        import av
        return av if av.__version__ == "16.0.1" else None
    except (OSError, ImportError):
        return None


def capabilities():
    av = backend() if sys.byteorder == "little" else None
    routes = []
    for target, (container, codecs) in TARGETS.items():
        pcm = target in ("wav@1", "aiff@1", "flac@1")
        choices = []
        if av and container in av.formats_available:
            for value, name in codecs.items():
                try:
                    av.Codec(name, "w")
                except ValueError:
                    continue
                choices.append(value)
        routes.append(dict(target=target, rates=[48000] if target == "opus@1" else [44100, 48000],
                           unit="bits" if pcm else "kbps", values=choices))
    return dict(profile="rendered-audio-v1", source="f32le-stereo@1", maxFrames=MAX_FRAMES,
                maxBlockFrames=MAX_BLOCK, maxOutputBytes=MAX_OUTPUT, codec="av==16.0.1", routes=routes)


def validate(req):
    require(set(req) == {"v", "op", "target", "rate", "quality", "frames", "revision"},
            "invalid", "FIELDS", "/")
    require(type(req["frames"]) is int and 0 < req["frames"] <= MAX_FRAMES,
            "limit", "FRAMES", "/frames")
    require(isinstance(req["revision"], str) and 0 < len(req["revision"]) <= 256,
            "invalid", "REVISION", "/revision")
    routes = capabilities()["routes"]
    route = next((item for item in routes if item["target"] == req["target"]), None)
    require(route, "unsupported", "TARGET", "/target")
    require(route["values"], "unsupported", "CODEC_REQUIRED", "/target")
    for key, allowed in (("rate", route["rates"]), ("quality", route["values"])):
        require(type(req[key]) is int and req[key] in allowed, "unsupported", key.upper(), "/"+key)
    return route["unit"]


def read_op(reader):
    request, data = receive(reader)
    if request == {"v": 1, "op": "cancel"} and not data:
        raise Problem("cancelled", "CANCELLED", "/")
    return request, data


def blocks(reader, writer, total, digest):
    position = 0
    while position < total:
        send(writer, "ok", dict(nextFrame=position))
        req, data = read_op(reader)
        require(req == dict(v=1, op="block", at=position) and type(req["at"]) is int,
                "invalid", "SEQUENCE", "/at")
        size, remainder = divmod(len(data), 8)
        require(not remainder and 0 < size <= MAX_BLOCK and position+size <= total,
                "invalid", "BLOCK", "/frames")
        digest.update(data)
        yield position, size, data
        position += size


def frame_digest(file):
    file.seek(0)
    digest = sha256()
    while chunk := file.read(1024**2):
        digest.update(chunk)
    file.seek(0)
    return digest.hexdigest()


def encode(req, reader, writer, file, unit):
    av = backend()
    target, rate, quality = req["target"], req["rate"], req["quality"]
    container, codecs = TARGETS[target]
    digest = sha256()
    peak, over = 0.0, 0
    # AAC edit-list durations need a movie clock that represents individual samples.
    # Keep the first Vorbis packet off the final page even on short clips.
    options = {"aac-m4a@1": {"movie_timescale": str(rate)},
               "vorbis@1": {"page_duration": "1" if req["frames"] < 4096 else "10000"}}.get(target, {})
    with av.open(file, mode="w", format=container, options=options) as mux:
        stream = mux.add_stream(codecs[quality], rate=rate)
        stream.layout = "stereo"
        if target == "flac@1":
            stream.format = "s16" if quality == 16 else "s32"
        if unit == "kbps":
            stream.bit_rate = quality * 1000
        for pos, size, raw in blocks(reader, writer, req["frames"], digest):
            for (value,) in struct.iter_unpack("<f", raw):
                require(math.isfinite(value), "invalid", "NONFINITE", f"/frames/{pos}")
                peak = max(peak, abs(value))
                over += abs(value) > 1
            frame = av.AudioFrame(format="flt", layout="stereo", samples=size)
            frame.sample_rate = rate
            frame.time_base = Fraction(1, rate)
            frame.pts = pos
            frame.planes[0].update(raw)
            for packet in stream.encode(frame):
                mux.mux(packet)
            require(file.tell() <= MAX_OUTPUT, "limit", "OUTPUT", "/")
        for packet in stream.encode(None):
            mux.mux(packet)
    length = file.seek(0, 2)
    require(0 < length <= MAX_OUTPUT, "limit", "OUTPUT", "/")
    output_digest = frame_digest(file)
    decoded = 0
    with av.open(file, "r") as demux:
        require(len(demux.streams.audio) == 1, "failed", "STREAMS", "/")
        stream = demux.streams.audio[0]
        if target in ("aac-m4a@1", "vorbis@1"):
            require(stream.duration is not None and stream.duration * stream.time_base * rate == req["frames"],
                    "failed", "PRESENTATION_LENGTH", "/frames")
        for frame in demux.decode(audio=0):
            require(frame.sample_rate == rate and len(frame.layout.channels) == 2, "failed", "FORMAT", "/")
            decoded += frame.samples
    padding = decoded - req["frames"]
    require(decoded > 0 and (padding == 0 if unit == "bits" else 0 <= padding <= 2048),
            "failed", "LENGTH", "/")
    warnings = []
    if unit == "kbps":
        warnings.append(dict(code="LOSSY_CODEC", path="/target"))
    elif quality < 32:
        warnings.append(dict(code="QUANTIZATION", path="/quality"))
    if over:
        warnings.append(dict(code="OVER_FULL_SCALE", path="/frames", samples=over))
    if padding:
        warnings.append(dict(code="DECODED_LENGTH_DELTA", path="/frames", frames=padding))
    return dict(sourceSha256=digest.hexdigest(), outputSha256=output_digest, outputBytes=length,
                target=target, rate=rate, quality=quality, unit=unit, revision=req["revision"],
                frames=req["frames"], peak=peak, decodedFrames=decoded, warnings=warnings,
                presentationFrames=req["frames"], trailingFrames=padding)


def transaction(reader, writer, file):
    req, data = read_op(reader)
    require(not data, "invalid", "BODY", "/")
    if req == dict(v=1, op="capabilities"):
        send(writer, "ok", capabilities())
        return
    require(req.get("op") == "preview", "unsupported", "OPERATION", "/op")
    unit = validate(req)
    meta = encode(req, reader, writer, file, unit)
    send(writer, "lossy", meta)
    file.seek(0)
    offset = 0
    while offset < meta["outputBytes"]:
        part, body = read_op(reader)
        require(not body and part == dict(v=1, op="read", offset=offset) and type(part["offset"]) is int,
                "invalid", "SEQUENCE", "/offset")
        buf = file.read(1024**2)
        require(buf, "failed", "SHORT_READ", "/")
        send(writer, "ok", dict(offset=offset), buf)
        offset += len(buf)
    end, body = read_op(reader)
    require(not body and end == dict(v=1, op="read", offset=offset) and type(end["offset"]) is int,
            "invalid", "SEQUENCE", "/offset")
    send(writer, "ok", dict(offset=offset, complete=True))
    decision, body = read_op(reader)
    require(not body and json.dumps(decision, sort_keys=True) == json.dumps(dict(req, op="acceptLoss"), sort_keys=True),
            "stale", "PREVIEW_CHANGED", "/")
    current = sha256()
    for _ in blocks(reader, writer, req["frames"], current):
        pass
    require(current.hexdigest() == meta["sourceSha256"], "stale", "AUDIO_CHANGED", "/frames")
    send(writer, "ok", meta)


def serve(reader, writer):
    try:
        with TemporaryFile() as file:
            transaction(reader, writer, file)
        return
    except EOFError:
        return
    except Problem as exc:
        status, code, path = exc.status, exc.code, exc.path
    except Exception:
        status, code, path = "failed", "ENCODER", "/target"
    send(writer, status, dict(error=dict(code=code, path=path)))


if __name__ == "__main__":
    serve(sys.stdin.buffer, sys.stdout.buffer)
