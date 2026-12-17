# SPDX-License-Identifier: MIT
"""Offline speech candidates for a selected PCM16 WAV channel, in source frames."""

import argparse
import base64
import hashlib
import json
from pathlib import Path
import subprocess
import wave

from pcm16_wav import _open_pcm_wav, resolve_pcm_frame_range


def _label(value):
    if not isinstance(value, str) or not value.strip():
        raise ValueError("Missing transcript label or text.")
    return value


def _locate(pcm, fragment, cursor):
    if not fragment or len(fragment) % 2:
        raise ValueError("Missing or incomplete phrase PCM.")
    # Search only whole int16 sample boundaries. Repeated audio is ambiguous.
    position = pcm.find(fragment, cursor)
    match = None
    while position >= 0:
        if position % 2 == 0:
            if match is not None:
                raise ValueError("Ambiguous phrase PCM.")
            match = position
        position = pcm.find(fragment, position + 1)
    if match is None:
        raise ValueError("Phrase PCM does not match the selected channel in order.")
    return match


def _words(items, rate, start, end):
    words = []
    previous = start
    for item in items:
        ticks, duration = item["startTicks"], item["durationTicks"]
        if type(ticks) is not int or type(duration) is not int or ticks < 0 or duration <= 0:
            raise ValueError("Invalid word timing.")
        # Round absolute boundaries once, avoiding accumulated duration rounding.
        begin = start + (ticks * rate + 5_000_000) // 10_000_000
        stop = start + ((ticks + duration) * rate + 5_000_000) // 10_000_000
        confidence = item["confidence"]
        if not previous <= begin < stop <= end:
            raise ValueError("Overlapping word or word outside its phrase.")
        if type(confidence) not in (int, float) or not 0 <= confidence <= 1:
            raise ValueError("Invalid word confidence.")
        words.append(dict(text=_label(item["text"]), startFrame=begin, endFrameExclusive=stop,
                          confidence=confidence))
        previous = stop
    return words


def _read_selection(source, channel, start_frame, frame_count):
    with _open_pcm_wav(source, (2,)) as (wav, _, channels, rate):
        start, count = resolve_pcm_frame_range(wav.getnframes(), start_frame, frame_count)
        if type(channel) is not int or not 0 <= channel < channels:
            raise ValueError("Select an existing zero-based channel.")
        if not 8000 <= rate <= 48000 or not 0 < count <= 60 * rate:
            raise ValueError("Select up to 60 seconds of 8–48 kHz PCM16.")
        wav.setpos(start)
        raw = wav.readframes(count)
        if len(raw) != count * channels * 2:
            raise ValueError("Truncated WAV selection.")
        if channels == 2:
            mono = bytearray(count * 2)
            mono[::2], mono[1::2] = raw[2 * channel::4], raw[2 * channel + 1::4]
            raw = bytes(mono)

    return raw, rate, start, count


def transcribe_wav(source, *, layer_id, language, provider, channel=0, start_frame=0, frame_count=None):
    """Return unadopted speech candidates. The provider receives mono PCM16 LE, Hz and language."""
    _label(layer_id)
    _label(language)
    raw, rate, start, count = _read_selection(source, channel, start_frame, frame_count)
    report = provider(raw, rate, language)
    if report["language"].casefold() != language.casefold():
        raise ValueError("Recognition language mismatch.")
    phrases = []
    cursor = 0
    for item in report["phrases"]:
        fragment = base64.b64decode(item["pcm"], validate=True)
        offset = _locate(raw, fragment, cursor)
        cursor = offset + len(fragment)
        begin, end = start + offset // 2, start + cursor // 2
        phrases.append(dict(text=_label(item["text"]), startFrame=begin, endFrameExclusive=end,
                            words=_words(item["words"], rate, begin, end)))
    return dict(resultVersion=1, status="candidate" if phrases else "no-recognition",
                layerId=layer_id, channel=channel, sampleRateHz=rate, startFrame=start,
                endFrameExclusive=start + count, pcmSha256=hashlib.sha256(raw).hexdigest(),
                language=language, engine=_label(report["engine"]), phrases=phrases)


def windows_provider(pcm, rate, language):
    executable = Path(__file__).with_name("SpeechProvider.exe")
    result = subprocess.run([str(executable), str(rate), language], input=pcm,
                            capture_output=True, timeout=135, check=True)
    return json.loads(result.stdout)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source")
    parser.add_argument("--layer-id", required=True)
    parser.add_argument("--language", required=True)
    parser.add_argument("--channel", type=int, default=0)
    parser.add_argument("--start-frame", type=int, default=0)
    parser.add_argument("--frame-count", type=int)
    try:
        report = transcribe_wav(**vars(parser.parse_args()), provider=windows_provider)
        print(json.dumps(report, allow_nan=False))
    except (OSError, ValueError, wave.Error, subprocess.SubprocessError) as error:
        parser.error(str(error))
