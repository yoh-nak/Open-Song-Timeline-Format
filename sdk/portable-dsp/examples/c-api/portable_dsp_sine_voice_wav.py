# SPDX-License-Identifier: MIT
"""Render a machine-readable instrument program to standalone PCM16 or PCM24 WAV."""

import argparse
from array import array
from contextlib import ExitStack
from functools import partial
from itertools import groupby
import json
from pathlib import Path
import sys
import wave

from pcm16_wav import DEFAULT_BLOCK_FRAMES, new_pcm16_wav, new_pcm24_wav, write_pcm16_samples, write_pcm24_samples
from portable_dsp_delay import FixedDelay
from portable_dsp_native import ABI_VERSION
from portable_dsp_sine_voice import (SineEvent, SineVoice, SineVoicePool, supports_note_choke, supports_note_frequency,
                                     supports_note_gain)


MAX_EVENTS = 65536
MAX_BLOCK_FRAMES = 65536
MAX_PROGRAM_BYTES = 8 * 1024 * 1024
MAX_RIFF_AUDIO_BYTES = (0xFFFFFFFF - 36) & ~1
MAX_RAMP_FRAMES = 16777216
MAX_SAMPLE_RATE = 768000
MAX_NOTE_ID = 0xFFFFFFFF
MAX_SEND_DELAY_FRAMES = 65536
MAX_JSON_STORAGE_BYTES = min(sys.maxsize, (1 << 53) - 1)
ENCODINGS_BY_SAMPLE_BITS = {16: "pcm-s16le", 24: "pcm-s24le"}


def _integer_shape(minimum, maximum):
    return {"type": "integer", "minimum": minimum, "maximum": maximum}


def describe_sine_voice_wav(*, note_choke=False, note_gain=False, note_frequency=False):
    """Describe an offline instrument and its program and result schemas."""
    frame = _integer_shape(0, MAX_RIFF_AUDIO_BYTES // 2)
    event = {"frame": frame, "noteId": _integer_shape(0, MAX_NOTE_ID)}
    gain = {"type": "number", "minimum": 0, "maximum": 1}
    frequency = {"type": "number", "exclusiveMinimum": 0}
    kinds = [
        event | {"kind": {"const": "note-on"}, "frequencyHz": frequency,
                 "linearGain": gain},
        event | {"kind": {"const": "note-off"}},
    ]
    if note_choke:
        kinds.append(event | {"kind": {"const": "note-choke"}})
    if note_gain:
        kinds.append(event | {"kind": {"const": "note-gain"}, "linearGain": gain})
    if note_frequency:
        kinds.append(event | {"kind": {"const": "note-frequency"}, "frequencyHz": frequency})
    program = {
        "programVersion": {"const": 1},
        "sampleRateHz": _integer_shape(1, MAX_SAMPLE_RATE), "channels": {"enum": [1, 2]}, "frames": frame,
        "attackFrames": _integer_shape(0, MAX_RAMP_FRAMES), "releaseFrames": _integer_shape(0, MAX_RAMP_FRAMES),
        "events": {"type": "array", "maxItems": MAX_EVENTS, "items": {"oneOf": [
            {"type": "object", "properties": fields, "required": list(fields), "additionalProperties": False}
            for fields in kinds
        ]}},
    }
    output = {"sampleRateHz": program["sampleRateHz"], "channels": program["channels"],
              "outputFrames": frame, "eventCount": _integer_shape(0, MAX_EVENTS)}
    return {
        "descriptorVersion": 1, "name": "portable_dsp_wav_sine_voice",
        "description": "Render a sine voice from absolute sample-frame note events to an unused PCM16 or packed PCM24 WAV path.",
        "backend": {"abiVersion": ABI_VERSION, "requires": "sine-voice"},
        "outputAudio": {"container": "riff-wave", "encoding": "pcm-s16le",
                        "encodings": list(ENCODINGS_BY_SAMPLE_BITS.values()), "channels": [1, 2],
                        "waveFormatTag": 1, "encodingBySampleBits": {
                            str(bits): encoding for bits, encoding in ENCODINGS_BY_SAMPLE_BITS.items()
                        }},
        "inputSchema": {
            "type": "object", "required": ["program", "destination"], "additionalProperties": False,
            "properties": {
                "program": {"type": "object", "properties": program, "required": list(program),
                            "additionalProperties": False},
                "destination": {"type": "string", "minLength": 1, "description": "Unused output WAV path."},
                "blockFrames": _integer_shape(1, MAX_BLOCK_FRAMES) | {"default": DEFAULT_BLOCK_FRAMES},
                "sampleBits": {"type": "integer", "enum": list(ENCODINGS_BY_SAMPLE_BITS), "default": 16,
                               "description": "Integer PCM output width."},
            },
        },
        "outputSchema": {"type": "object", "properties": output | {"sampleBits": {"const": 24}},
                         "required": list(output), "additionalProperties": False},
    }


def describe_sine_delay_send_wav(*, note_choke=False, note_gain=False, note_frequency=False):
    """Describe the same instrument with direct and delayed output paths."""
    descriptor = describe_sine_voice_wav(note_choke=note_choke, note_gain=note_gain, note_frequency=note_frequency)
    descriptor["name"] = "portable_dsp_wav_sine_delay_send"
    descriptor["description"] = "Render a sine voice with direct and delayed gains into one PCM16 or packed PCM24 WAV."
    descriptor["backend"]["requires"] = "sine-voice-and-fixed-delay"
    controls = {
        "delayFrames": _integer_shape(1, MAX_SEND_DELAY_FRAMES),
        "dryGain": {"type": "number", "minimum": 0, "maximum": 1},
        "sendGain": {"type": "number", "minimum": 0, "maximum": 1},
    }
    for path in ("inputSchema", "outputSchema"):
        descriptor[path]["properties"].update(controls)
        descriptor[path]["required"].extend(controls)
    return descriptor


def describe_sine_voice_pool_wav(*, note_choke=False, note_gain=False, note_frequency=False):
    """Describe a fixed-capacity polyphonic note program renderer."""
    descriptor = describe_sine_voice_wav(note_choke=note_choke, note_gain=note_gain, note_frequency=note_frequency)
    descriptor["name"] = "portable_dsp_wav_sine_voice_pool"
    descriptor["description"] = "Render simultaneous sine notes from one absolute-frame program to PCM16 or packed PCM24 WAV."
    descriptor["backend"]["requires"] = "sine-voice-pool"
    controls = {
        "maxVoices": _integer_shape(1, MAX_JSON_STORAGE_BYTES),
        "maxStorageBytes": _integer_shape(1, MAX_JSON_STORAGE_BYTES),
    }
    for path in ("inputSchema", "outputSchema"):
        descriptor[path]["properties"].update(controls)
        descriptor[path]["required"].extend(controls)
    return descriptor


def _integer(value, minimum, maximum, name):
    if type(value) not in (int, float) or not minimum <= value <= maximum or value % 1 != 0:
        raise ValueError(f"{name} must be an integer in [{minimum}, {maximum}].")
    return int(value)


def _read_events(rows, frames, rate):
    if not isinstance(rows, list) or len(rows) > MAX_EVENTS:
        raise ValueError(f"Expected at most {MAX_EVENTS} note events.")
    events = []
    previous = 0
    for row in rows:
        if not isinstance(row, dict):
            raise ValueError("Expected a note event object.")
        kind = row.get("kind")
        fields = {"frame", "kind", "noteId"}
        if kind == "note-on" or kind == "note-frequency":
            fields.add("frequencyHz")
        if kind == "note-on" or kind == "note-gain":
            fields.add("linearGain")
        if kind not in ("note-on", "note-off", "note-choke", "note-gain", "note-frequency") or row.keys() != fields:
            raise ValueError("Unexpected fields or kind in a sine voice note event.")
        frame = _integer(row["frame"], previous, frames - 1, "Event frame")
        previous = frame
        note_id = _integer(row["noteId"], 0, MAX_NOTE_ID, "Note ID")
        frequency, gain = row.get("frequencyHz", 0), row.get("linearGain", 0)
        if kind == "note-on" and (
            type(frequency) not in (float, int) or not 0 < frequency < rate / 2
            or type(gain) not in (float, int) or not 0 <= gain <= 1
        ):
            raise ValueError("Note-on frequency must be below Nyquist and gain must be in [0, 1].")
        if kind == "note-gain" and (type(gain) not in (float, int) or not 0 <= gain <= 1):
            raise ValueError("Note-gain requires a numeric linearGain in [0, 1].")
        if kind == "note-frequency" and (type(frequency) not in (float, int) or not 0 < frequency < rate / 2):
            raise ValueError("Note-frequency requires a positive frequencyHz below Nyquist.")
        events.append(SineEvent(frame, kind, note_id, float(frequency), float(gain)))
    return events


def render_sine_voice_wav(library_path, destination, *, program, block_frames=DEFAULT_BLOCK_FRAMES, sample_bits=16):
    """Write a duration-bounded WAV and return its written frame count."""
    return _render_sine_wav(library_path, destination, program, block_frames, sample_bits=sample_bits)


def render_sine_delay_send_wav(library_path, destination, *, program, delay_frames, dry_gain, send_gain,
                               block_frames=DEFAULT_BLOCK_FRAMES, sample_bits=16):
    """Mix direct and delayed Float32 paths and quantize the sum once."""
    delay = _integer(delay_frames, 1, MAX_SEND_DELAY_FRAMES, "Send delay frames")
    for gain in (dry_gain, send_gain):
        if type(gain) not in (int, float) or not 0 <= gain <= 1:
            raise ValueError("Dry and send gains must be finite numbers in [0, 1].")
    prepare_send = partial(FixedDelay, library_path, delay_frames=delay)
    audio = _render_sine_wav(library_path, destination, program, block_frames, prepare_send, dry_gain, send_gain,
                             sample_bits=sample_bits)
    return audio | {"delayFrames": delay, "dryGain": dry_gain, "sendGain": send_gain}


def render_sine_voice_pool_wav(library_path, destination, *, program, max_voices, max_storage_bytes,
                               block_frames=DEFAULT_BLOCK_FRAMES, sample_bits=16):
    """Write concurrent voices to WAV and publish only on full success."""
    voices = _integer(max_voices, 1, MAX_JSON_STORAGE_BYTES, "Voice capacity")
    storage = _integer(max_storage_bytes, 1, MAX_JSON_STORAGE_BYTES, "Native storage budget")
    prepare_voice = partial(SineVoicePool, max_voices=voices, max_storage_bytes=storage)
    audio = _render_sine_wav(library_path, destination, program, block_frames,
                             prepare_voice=prepare_voice, sample_bits=sample_bits)
    return audio | {"maxVoices": voices, "maxStorageBytes": storage}


def _render_sine_wav(library_path, destination, program, block_frames, prepare_send=None, dry_gain=1, send_gain=0,
                     *, prepare_voice=SineVoice, sample_bits=16):
    block_frames = _integer(block_frames, 1, MAX_BLOCK_FRAMES, "Block frames")
    fields = {"programVersion", "sampleRateHz", "channels", "frames", "attackFrames", "releaseFrames", "events"}
    if not isinstance(program, dict) or program.keys() != fields:
        raise ValueError("Expected the sine voice program fields.")
    _integer(program["programVersion"], 1, 1, "Program version")
    rate = _integer(program["sampleRateHz"], 1, MAX_SAMPLE_RATE, "Sample rate")
    channels = _integer(program["channels"], 1, 2, "Channels")
    if type(sample_bits) not in (int, float) or sample_bits not in ENCODINGS_BY_SAMPLE_BITS:
        raise ValueError("Sample bits must be 16 or 24.")
    sample_bytes = int(sample_bits) // 8
    frames = _integer(program["frames"], 0, MAX_RIFF_AUDIO_BYTES // (channels * sample_bytes), "Output frames")
    new_wav, write_samples = ((new_pcm24_wav, write_pcm24_samples) if sample_bits == 24
                              else (new_pcm16_wav, write_pcm16_samples))
    attack = _integer(program["attackFrames"], 0, MAX_RAMP_FRAMES, "Attack")
    release = _integer(program["releaseFrames"], 0, MAX_RAMP_FRAMES, "Release")
    events = _read_events(program["events"], frames, rate)
    event_capacity = max(
        (sum(1 for _ in block) for _, block in groupby(events, key=lambda event: event.frame_offset // block_frames)),
        default=0,
    )
    stream = {"sample_rate_hz": rate, "max_block_frames": block_frames, "channels": channels}
    with ExitStack() as stack:
        output = stack.enter_context(new_wav(destination, channels=channels, rate=rate, frames=frames))
        voice = stack.enter_context(prepare_voice(library_path, **stream, attack_frames=attack,
                                                  release_frames=release, max_events=event_capacity))
        send = stack.enter_context(prepare_send(**stream)) if prepare_send is not None else None
        event_index = 0
        for start in range(0, frames, block_frames):
            length = min(block_frames, frames - start)
            block_events = []
            while event_index < len(events) and events[event_index].frame_offset < start + length:
                event = events[event_index]
                block_events.append(SineEvent(event.frame_offset - start, event.kind, event.note_id,
                                              event.frequency_hz, event.linear_gain))
                event_index += 1
            block = array("f", [0]) * (length * channels)
            voice.render(block, block_events)
            if send is not None:
                wet = array("f", block)
                send.process(wet)
                block = [dry * dry_gain + delayed * send_gain for dry, delayed in zip(block, wet, strict=True)]
            write_samples(output, block)
    result = {"sampleRateHz": rate, "channels": channels, "outputFrames": frames, "eventCount": len(events)}
    if sample_bits == 24:
        result["sampleBits"] = 24
    return result


def read_sine_voice_program(path):
    with Path(path).open("rb") as source:
        raw = source.read(MAX_PROGRAM_BYTES + 1)
    if len(raw) > MAX_PROGRAM_BYTES:
        raise ValueError("The sine program file exceeds the byte limit.")

    def unique_object(pairs):
        obj = dict(pairs)
        if len(obj) != len(pairs):
            raise ValueError("Duplicate key in a sine voice program.")
        return obj

    return json.loads(raw.decode("utf-8"), object_pairs_hook=unique_object)


def main(argv=None):
    argv = sys.argv[1:] if argv is None else list(argv)
    descriptors = {"--describe": describe_sine_voice_wav, "--describe-delay-send": describe_sine_delay_send_wav,
                   "--describe-voice-pool": describe_sine_voice_pool_wav}
    parser = argparse.ArgumentParser(description=__doc__)
    if len(argv) in (1, 2) and argv[0] in descriptors:
        voice_pool = argv[0] == "--describe-voice-pool"
        try:
            note_choke = len(argv) == 2 and supports_note_choke(argv[1], voice_pool=voice_pool)
            note_gain = len(argv) == 2 and supports_note_gain(argv[1], voice_pool=voice_pool)
            note_frequency = len(argv) == 2 and supports_note_frequency(argv[1], voice_pool=voice_pool)
        except (OSError, ValueError, RuntimeError, MemoryError) as error:
            parser.exit(1, f"{error}\n")
        print(json.dumps(descriptors[argv[0]](note_choke=note_choke, note_gain=note_gain, note_frequency=note_frequency)))
        return
    parser.add_argument("library")
    parser.add_argument("program")
    parser.add_argument("destination")
    parser.add_argument("--block-frames", type=int, default=DEFAULT_BLOCK_FRAMES)
    parser.add_argument("--sample-bits", type=int, choices=ENCODINGS_BY_SAMPLE_BITS, default=16)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--delay-send", nargs=3, metavar=("FRAMES", "DRY", "SEND"),
                      help="Mix a fixed-delay send and the direct sound with linear gains.")
    mode.add_argument("--voice-pool", nargs=2, type=int, metavar=("VOICES", "BYTES"),
                      help="Render simultaneous notes with a fixed voice and memory budget.")
    options = parser.parse_args(argv)
    try:
        program = read_sine_voice_program(options.program)
        wav_options = {"program": program, "block_frames": options.block_frames, "sample_bits": options.sample_bits}
        if options.delay_send is not None:
            delay, dry, send = options.delay_send
            result = render_sine_delay_send_wav(options.library, options.destination,
                                                delay_frames=int(delay), dry_gain=float(dry), send_gain=float(send),
                                                **wav_options)
        elif options.voice_pool is not None:
            voices, storage = options.voice_pool
            result = render_sine_voice_pool_wav(options.library, options.destination,
                                                max_voices=voices, max_storage_bytes=storage,
                                                **wav_options)
        else:
            result = render_sine_voice_wav(options.library, options.destination, **wav_options)
    except (OSError, ValueError, TypeError, RuntimeError, MemoryError, EOFError, wave.Error) as error:
        parser.exit(1, f"{error}\n")
    print(json.dumps(result))


if __name__ == "__main__":
    main()
