"""Print selected beat-based audio clips to deterministic PCM24 WAV assets."""
from base64 import b64decode, b64encode
from fractions import Fraction
from hashlib import sha256
from io import BytesIO
import math
import wave

from ._media_limits import ASSET_BYTES, MEDIA_BYTES
from ._note_exchange import LIMIT


def render_one(clip, raw, edit, clock, budget, require, path, work, volume=None, *, silence=False):
    beat_at, seconds = clock
    audio = clip.find("Audio")
    require(clip.get("contentTimeUnit") == "seconds", "unsupported", "CONTENT_UNIT", path)
    with wave.open(BytesIO(raw)) as src:
        rate, channels, width = src.getframerate(), src.getnchannels(), src.getsampwidth()
        require(width in (2, 3) and channels in (1, 2), "unsupported", "PCM_FORMAT", path)
        size = src.getnframes()
        pcm = src.readframes(size)
    db = edit.get("gainDb", 0)
    require(type(db) in (int, float) and math.isfinite(db) and -100 <= db <= 24,
            "invalid", "GAIN", path + "/gainDb")
    gain = 0 if db == -100 else 10 ** (db / 20)
    at = Fraction(clip.attrib["time"])
    end = at + Fraction(clip.attrib["duration"])
    start_frame = int(seconds(at) * rate + Fraction(1, 2))
    require(start_frame < 2**40, "limit", "CLOCK", path)
    count = int(seconds(end) * rate + Fraction(1, 2)) - start_frame
    require(count > 0, "invalid", "EMPTY_RENDER", path)
    require(count * channels * 3 + 44 <= budget, "limit", "RENDER_BYTES", path)

    def source_frame(attr):
        exact = Fraction(clip.get(attr, "0")) * rate
        nearest = int(exact + Fraction(1, 2))
        require(abs(exact - nearest) <= Fraction(1, 1000000), "unsupported", "SOURCE_GRID", path)
        return nearest

    first = source_frame("playStart")
    span = edit.get("sourceFrames", size - first)
    require(type(span) is int and 0 < span <= size - first, "invalid", "AUDIO_RANGE", path)
    loop = "loopStart" in clip.attrib
    processed = None
    timing = {}
    if "warp" in edit or "pitchRanges" in edit:
        from ._clip_warp import transform
        require(not loop, "unsupported", "DOUBLE_LOOP", path)
        processed, timing = transform(pcm, width, channels, rate, first, span, edit, at, start_frame, count,
                                      clock, require, path, work)
    last = first + span
    if loop:
        require("sourceFrames" not in edit, "unsupported", "LOOP_TRIM", path)
        left, last = source_frame("loopStart"), source_frame("loopEnd")
        require(left < last <= size, "invalid", "AUDIO_RANGE", path)
        if first >= last:
            first = left + (first - left) % (last - left)
    fade_in = float(clip.get("fadeInTime", 0))
    fade_out = float(clip.get("fadeOutTime", 0))
    buf = bytearray(count * channels * 3)
    start_beat, end_beat = float(at), float(end)
    frame = first
    clipped = 0
    # A silent print keeps the validated duration and channel layout.
    for i in range(0 if silence else count):
        if processed is None and frame >= last:
            if not loop:
                break
            frame = left
        envelope = gain
        if fade_in or fade_out or volume is not None:
            beat = beat_at((start_frame + i) / rate)
            if volume is not None:
                envelope *= volume.gain(beat)
            if fade_in:
                envelope *= min(1., max(0., (beat - start_beat) / fade_in))
            if fade_out:
                envelope *= min(1., max(0., (end_beat - beat) / fade_out))
        for ch in range(channels):
            if processed is None:
                pos = (frame * channels + ch) * width
                sample = int.from_bytes(pcm[pos:pos+width], "little", signed=True) << (24 - width * 8)
            else:
                sample = processed[i * channels + ch] * 8388608
            value = round(sample * envelope)
            if not -8388608 <= value <= 8388607:
                clipped += 1
                value = max(-8388608, min(8388607, value))
            dest = (i * channels + ch) * 3
            buf[dest:dest+3] = value.to_bytes(3, "little", signed=True)
        frame += 1
    output = BytesIO()
    with wave.open(output, "wb") as wav:
        wav.setparams((channels, 3, rate, 0, "NONE", ""))
        wav.writeframes(buf)
    result = output.getvalue()
    with wave.open(BytesIO(result)) as check:
        require(check.getparams()[:4] == (channels, 3, rate, count) and check.readframes(count) == buf,
                "failed", "RENDER_READBACK", path)
    for key in ("loopStart", "loopEnd", "fadeInTime", "fadeOutTime", "fadeTimeUnit"):
        clip.attrib.pop(key, None)
    clip.set("playStart", "0")
    audio.set("duration", format(count / rate, ".17g"))
    report = dict(clip=edit["clip"], frames=count, sampleRate=rate, clippedSamples=clipped,
                  paddedFrames=0 if loop else max(0, count - span), sha256=sha256(result).hexdigest())
    if volume is not None:
        report["printedVolume"] = dict(parameter=volume.parameter, unit=volume.unit,
                                        points=len(volume.times))
    if silence:
        report['silenced'] = True
    report.update(timing)
    return result, report


def render_clips(root, model, edits, clock, large, require, warnings, print_volume=False, *, silence_muted=False):
    require(isinstance(edits, list) and 1 <= len(edits) <= 64, "invalid", "EDITS", "/options/renderClips")
    volumes = {}
    if print_volume:
        from ._volume_render import volume_plan
        volumes = volume_plan(root, edits, require)
        warnings.append(dict(code="PRINTED_VOLUME", path="/options/renderVolumeAutomation"))
    clips = list(root.iter("Clip"))
    seconds_clips = {c for group in root.iter("Clips") if group.get("timeUnit") == "seconds" for c in group}
    assets = model["assets"]
    budget = MEDIA_BYTES if large else LIMIT
    work = [32 * 1024 * 1024, 4096, 128 * 1024 * 1024]  # source samples, passes, DSP work
    done = set()
    results = []
    for i, edit in enumerate(edits):
        path = f"/options/renderClips/{i}"
        require(isinstance(edit, dict) and set(edit) <= {"clip", "sourceSha256", "gainDb", "sourceFrames",
                                                           "warp", "pitchRanges"},
                "unsupported", "EDIT", path)
        index = edit.get("clip")
        require(type(index) is int and 0 <= index < len(clips) and index not in done,
                "invalid", "CLIP", path + "/clip")
        done.add(index)
        clip = clips[index]
        if clip.find("Warps") is not None:
            from ._daw_timing import for_render
            edit = for_render(clip, edit, require, path)
        file = clip.find("Audio/File")
        require(file is not None and clip not in seconds_clips, "unsupported", "AUDIO_CLIP", path)
        source = assets[file.attrib["path"]]
        raw = source if large else b64decode(source, validate=True)
        require(edit.get("sourceSha256") == sha256(raw).hexdigest(), "stale", "ASSET_CHANGED", path + "/sourceSha256")
        data, report = render_one(clip, raw, edit, clock, min(budget, ASSET_BYTES), require, path, work,
                                  volumes.get(index), silence=silence_muted and clip.get("enable") == "false")
        budget -= len(data)
        name = "audio/" + report["sha256"] + ".wav"
        encoded = data if large else b64encode(data).decode("ascii")
        require(name not in assets or assets[name] == encoded, "invalid", "ASSET_COLLISION", path)
        assets[name] = encoded
        file.set("path", name)
        results.append(report)
        if "pitchPreserved" in report:
            warnings.append(dict(code="PRINTED_TIMING", path=path))
        if report["clippedSamples"]:
            warnings.append(dict(code="PCM_CLIPPED", path=path))
    used = {file.attrib["path"] for file in root.iter("File")}
    model["assets"] = {name: assets[name] for name in sorted(used)}
    require(sum(len(raw) if large else len(b64decode(raw)) for raw in model["assets"].values())
            <= (MEDIA_BYTES if large else LIMIT), "limit", "MEDIA_BYTES", "/assets")
    warnings.append(dict(code="RENDERED_CLIPS", path="/options/renderClips"))
    return results
