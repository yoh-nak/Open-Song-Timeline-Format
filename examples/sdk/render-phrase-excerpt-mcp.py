# SPDX-License-Identifier: MIT
"""Render a reviewed Core excerpt through the local Portable DSP MCP voice pool."""

from argparse import ArgumentParser
import asyncio
from contextlib import AsyncExitStack
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


HERE = Path(__file__).resolve().parent
ADAPTER = HERE.parents[1] / "sdk" / "portable-dsp" / "examples" / "c-api" / "portable_dsp_delay_wav_mcp.py"
POOL_TOOL = "portable_dsp_wav_sine_voice_pool"
WAV_METADATA = "io.github.yoh-nak/portable-dsp-audio"
PCM_ENCODINGS = {16: "pcm-s16le", 24: "pcm-s24le"}
ROUTING_OPTIONS = ("lead-track", "bass-track", "drum-track", "kick-slot", "snare-slot", "hat-slot")


def prepare(score, program_path, *, start_bar, display_bar, bars, drum_cues, note_velocity, parts, routing):
    command = [sys.executable, str(HERE / "preview-generated-phrase.py"), str(score), str(program_path), "--bars", str(bars)]
    if display_bar is not None:
        command.extend(("--display-bar", str(display_bar)))
    elif start_bar is not None:
        command.extend(("--start-bar", str(start_bar)))
    if drum_cues:
        command.append("--drum-cues")
    for part in parts or ():
        command.extend(("--part", part))
    if note_velocity:
        command.append("--note-velocity")
    for option, value in routing.items():
        if value is not None:
            command.extend((f"--{option}", value))
    result = subprocess.run(command, capture_output=True, text=True, encoding="utf-8", timeout=30)
    if result.returncode:
        raise ValueError(result.stderr.strip() or "The Core excerpt could not be prepared.")
    return json.loads(program_path.read_bytes()), json.loads(result.stdout)


def select_wav_output(voice_pool, program, sample_bits):
    selection = voice_pool.inputSchema.get("properties", {}).get("sampleBits", {})
    if sample_bits not in selection.get("enum", (16,)):
        raise RuntimeError(f"The local voice pool did not advertise PCM{sample_bits} output.")
    encoding = PCM_ENCODINGS[sample_bits]
    metadata = (voice_pool.meta or {}).get(WAV_METADATA, {})
    advertised = metadata.get("output", {}) if isinstance(metadata, dict) else None
    if not isinstance(advertised, dict):
        raise RuntimeError("The local voice pool announced invalid WAV output metadata.")
    encodings = advertised.get("encodingBySampleBits", {str(sample_bits): encoding})
    if (advertised.get("waveFormatTag", 1) != 1 or not isinstance(encodings, dict)
            or encodings.get(str(sample_bits)) != encoding):
        raise RuntimeError(f"The local voice pool announced an incompatible PCM{sample_bits} WAV format.")
    return {
        "container": "riff-wave", "encoding": encoding, "waveFormatTag": 1,
        "sampleBits": sample_bits, "sampleRateHz": program["sampleRateHz"], "channels": program["channels"],
    }


async def render(library, destination, program, *, block_frames, max_voices, max_storage_bytes, sample_bits,
                 describe_output=False):
    server = StdioServerParameters(command=sys.executable, args=[str(ADAPTER), str(library), str(destination.parent)])
    async with AsyncExitStack() as stack:
        streams = await stack.enter_async_context(stdio_client(server))
        session = await stack.enter_async_context(ClientSession(*streams))
        await session.initialize()
        tools = await session.list_tools()
        voice_pool = next((tool for tool in tools.tools if tool.name == POOL_TOOL), None)
        if voice_pool is None:
            raise RuntimeError("The local adapter did not advertise the Portable DSP sine voice pool.")
        output = select_wav_output(voice_pool, program, sample_bits)
        if describe_output:
            return {"outputAudio": output}
        arguments = {
            "program": program, "destination": destination.name, "blockFrames": block_frames,
            "maxVoices": max_voices, "maxStorageBytes": max_storage_bytes,
        }
        if "sampleBits" in voice_pool.inputSchema.get("properties", {}):
            arguments["sampleBits"] = sample_bits
        reply = await session.call_tool(POOL_TOOL, arguments)
    result = reply.structuredContent
    if reply.isError or not isinstance(result, dict):
        code = result.get("code") if isinstance(result, dict) else None
        raise RuntimeError(f"Portable DSP rendering failed: {code or 'no structured result'}")
    return result


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("library", type=Path, help="Installed Portable DSP C shared library")
    parser.add_argument("score", type=Path, help="Reviewed Core or OSTFP containing the reviewed Core Score")
    parser.add_argument("destination", type=Path, help="New WAV in an existing audio directory")
    start = parser.add_mutually_exclusive_group()
    start.add_argument("--start-bar", type=int, help="One-based bar counted from Source Tick zero (default: 1).")
    start.add_argument("--display-bar", type=int, help="Displayed number based on the score's timeline.barOrigin.")
    parser.add_argument("--bars", type=int, default=2)
    selection = parser.add_mutually_exclusive_group()
    selection.add_argument("--drum-cues", action="store_true", help="Add pitched drum cues to lead and bass.")
    selection.add_argument("--part", action="append", choices=("lead", "bass", "drums"),
                           help="Audition only this part. Repeat to include others.")
    parser.add_argument("--note-velocity", action="store_true", help="Scale each audition gain by its saved note velocity.")
    for option in ROUTING_OPTIONS:
        parser.add_argument(f"--{option}", help=f"Override the audition {option} ID.")
    parser.add_argument("--block-frames", type=int, default=4096)
    parser.add_argument("--voice-pool", type=int, nargs=2, metavar=("VOICES", "BYTES"), default=(4, 65536))
    parser.add_argument("--sample-bits", type=int, choices=PCM_ENCODINGS, default=16,
                        help="Output PCM bit depth (default: 16).")
    parser.add_argument("--describe-output", action="store_true",
                        help="Report the prepared excerpt and WAV format without rendering.")
    options = parser.parse_args()
    try:
        library = options.library.resolve(strict=True)
        destination = options.destination.parent.resolve(strict=True) / options.destination.name
        with TemporaryDirectory(prefix="ostf-phrase-excerpt-") as directory:
            program, excerpt = prepare(options.score, Path(directory) / "excerpt.json", start_bar=options.start_bar,
                                       display_bar=options.display_bar, bars=options.bars, drum_cues=options.drum_cues,
                                       note_velocity=options.note_velocity, parts=options.part,
                                       routing={option: getattr(options, option.replace("-", "_")) for option in ROUTING_OPTIONS})
        voices, storage = options.voice_pool
        result = asyncio.run(render(library, destination, program, block_frames=options.block_frames,
                                    max_voices=voices, max_storage_bytes=storage, sample_bits=options.sample_bits,
                                    describe_output=options.describe_output))
    except (OSError, RuntimeError, ValueError, subprocess.SubprocessError) as error:
        parser.exit(1, f"{error}\n")
    start_bar = 1 if options.start_bar is None else options.start_bar
    print(json.dumps(result | {"excerpt": {"startBar": start_bar, "barCount": options.bars, **excerpt}},
                     ensure_ascii=True))


if __name__ == "__main__":
    main()
