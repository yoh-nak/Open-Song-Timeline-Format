"""Optional, in-memory lossless PCM transcoding for trusted host inputs."""
from hashlib import sha256
from io import BytesIO

from ._note_exchange import LIMIT

FORMATS = {"wav@1": "WAV", "aiff@1": "AIFF", "flac@1": "FLAC"}
PAIRS = [(s, t) for s in FORMATS for t in FORMATS if s != t]


def codec():
    try:
        import soundfile
    except (ImportError, OSError):
        return None
    return soundfile if soundfile.__version__ == "0.13.1" else None


def routes():
    available = codec() is not None
    return [dict(source=s, target=t, profile="pcm-v1", options=[], codec="soundfile==0.13.1",
                 codecInstalled=available, maxChannels=2, bits=[16, 24]) for s, t in PAIRS]


def transcode(src, dst, data, require, path="/", budget=LIMIT, *, large=False):
    sf = codec()
    require(sf is not None, "unsupported", "CODEC_REQUIRED", path)
    try:
        with sf.SoundFile(BytesIO(data)) as audio:
            require(audio.format == FORMATS[src], "invalid", "AUDIO_TYPE", path)
            rate, channels, frames, subtype = audio.samplerate, audio.channels, audio.frames, audio.subtype
            require(subtype in ("PCM_16", "PCM_24") and 1 <= channels <= 2 and 1 <= rate <= 384000,
                    "unsupported", "PCM_PROFILE", path)
            require(frames > 0, "invalid", "EMPTY_AUDIO", path)
            sample_bytes = 2 if subtype == "PCM_16" else 3
            if large:
                require(frames <= 8388608 and frames * channels * sample_bytes <= budget, "limit", "PCM_SIZE", path)
            else:
                require(frames * channels * 4 <= budget, "limit", "PCM_SIZE", path)
            pcm = bytes(audio.buffer_read(frames, dtype="int32"))
            require(len(pcm) == frames * channels * 4, "invalid", "SHORT_AUDIO", path)
    except (sf.SoundFileError, ValueError):
        require(False, "invalid", "AUDIO", path)
    buf = BytesIO()
    with sf.SoundFile(buf, "w", samplerate=rate, channels=channels, format=FORMATS[dst], subtype=subtype) as out:
        out.buffer_write(pcm, dtype="int32")
    output = buf.getvalue()
    require(len(output) <= budget, "limit", "OUTPUT", path)
    with sf.SoundFile(BytesIO(output)) as check:
        require((check.format, check.samplerate, check.channels, check.frames, check.subtype) ==
                (FORMATS[dst], rate, channels, frames, subtype)
                and bytes(check.buffer_read(frames, dtype="int32")) == pcm, "failed", "PCM_READBACK", path)
    return output, dict(rate=rate, channels=channels, frames=frames, subtype=subtype)


def convert(src, dst, data, require, budget=LIMIT):
    out, props = transcode(src, dst, data, require, budget=budget, large=budget > LIMIT)
    report = dict(profile="pcm-v1", sourceSha256=sha256(data).hexdigest(), outputSha256=sha256(out).hexdigest(),
                  projectionChecked=True, notPreserved=["container metadata", "cue points", "loop metadata"], **props)
    return dict(source=src, target=dst, options={}, trackIds=None, report=report,
                warnings=[dict(code="PCM_ONLY", path="/")]), out
