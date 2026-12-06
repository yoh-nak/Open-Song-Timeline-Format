"""Read oversized reference, AUv3, and Portable DSP auditions through MCP stdio."""

from argparse import ArgumentParser
from array import array
import asyncio
from base64 import b64decode
from contextlib import nullcontext
from hashlib import sha256
import json
from pathlib import Path
import struct
import subprocess
import sys
from tempfile import TemporaryDirectory
from time import monotonic, sleep

from jsonschema import Draft202012Validator

from block_automation_host import AUTOMATION, LINEAR_RAMP, OfflineStepOffer
from check_au_parameter_tree import LEAD, SOURCE_PCM, running_instances
from check_parameter_mcp import exchange, receive, send
from parameter_mcp import serve_parameter_mcp
from plugin_parameter_host import ReferenceParameterClient, ReferencePluginSession
from test_timed_offer import GainFixture


SAMPLES = [0.125] * 48000 + [-0.25] * 48000
NATIVE_BLOCK_FRAMES = 512
NATIVE_FRAMES = NATIVE_BLOCK_FRAMES * 96
PORTABLE_FRAMES = 48000
PORTABLE_INPUT = (0.5, -0.25)
PORTABLE_RAMP_MODES = {"portable-ramp", "portable-ramp-cabi"}


def host_audio(vary_input):
    if vary_input:
        left = (0.5, -0.125, 0.0, 0.25, -0.5)
        right = (-0.25, 0.375, 0.5, 0.0, 0.125, -0.5, 0.25)
        return tuple((left[frame % len(left)], right[frame % len(right)]) for frame in range(PORTABLE_FRAMES))
    return (PORTABLE_INPUT,) * PORTABLE_FRAMES


class PortableGainFixture(GainFixture):
    format = "portable-dsp"

    def __init__(self, linear):
        operation = "gain-timeline" if linear else "fixed-gain"
        self.plugin_id = f"org.ostf.portable-dsp.{operation}"


def fixture_settings(mode):
    if mode == "auv3":
        return NATIVE_FRAMES, 1, LEAD, [(1, 25), (NATIVE_FRAMES - 3, 50)]
    if mode == "portable-dsp":
        return PORTABLE_FRAMES, 2, "gain", [(1, 25), (PORTABLE_FRAMES - 3, 50)]
    if mode in PORTABLE_RAMP_MODES:
        return PORTABLE_FRAMES, 2, "gain", [(508, 8, 25), (516, 4, 50)]
    return 48000, 2, "gain", [(1, 25)]


def render_native(native, key, points):
    samples = []
    for start in range(0, NATIVE_FRAMES, NATIVE_BLOCK_FRAMES):
        block_points = [(frame - start, value) for frame, value in points if start <= frame < start + NATIVE_BLOCK_FRAMES]
        if block_points:
            fields = " ".join(f"{offset} {value}" for offset, value in block_points)
            reply = native._send("render-steps", f"{key} {len(block_points)} {fields}")
        else:
            reply = native._send("render-block")
        assert reply["status"] == "rendered" and len(reply["samples"]) == NATIVE_BLOCK_FRAMES
        samples.extend(reply["samples"])
    return samples


def render_portable(gain, points):
    samples = array("f", PORTABLE_INPUT) * PORTABLE_FRAMES
    view = memoryview(samples)
    start, value = 0, 75
    for end, next_value in [*points, (PORTABLE_FRAMES, 0)]:
        gain.apply(view[2 * start:2 * end], value / 100)
        start, value = end, next_value
    return list(samples)


def render_portable_ramp(probe, block_frames, points):
    # GainSmoother advances on the event frame. The OSTF ramp starts with the held value.
    events = [f"{offset + 1} {duration} {value / 100}" for offset, duration, value in points]
    reply = subprocess.run([str(probe), "--stdin", str(block_frames)], input="\n".join([str(len(events)), *events]),
                           capture_output=True, check=True, text=True, timeout=10)
    return [float.fromhex(sample) for sample in reply.stdout.splitlines()]


def render_cabi_ramp(library, block_frames, points, planar, source):
    from portable_dsp_gain_smoother import GainEvent, GainSmoother

    if planar:
        channels = [array("f", plane) for plane in zip(*source, strict=True)]
        views = [memoryview(channel) for channel in channels]
    else:
        samples = array("f", (sample for frame in source for sample in frame))
        view = memoryview(samples)
    with GainSmoother(library, max_block_frames=block_frames, channels=2, max_events=2, initial_gain=.75) as gain:
        for start in range(0, len(source), block_frames):
            end = min(start + block_frames, len(source))
            events = [GainEvent(frame + 1 - start, value / 100, duration)
                      for frame, duration, value in points if start <= frame + 1 < end]
            if planar:
                gain.process_planar([plane[start:end] for plane in views], events=events)
            else:
                gain.process(view[2 * start:2 * end], events)
    if planar:
        return [sample for channel in channels for sample in channel]
    return list(samples)


async def serve(acknowledged, renderer, mode, block_frames, planar, vary_input):
    gain = None
    if mode in {"portable-dsp", "portable-ramp-cabi"}:
        examples = Path(__file__).resolve().parents[3] / "sdk" / "portable-dsp" / "examples" / "c-api"
        sys.path.insert(0, str(examples))
    if mode == "portable-dsp":
        from portable_dsp_gain import FixedGain

        gain = FixedGain(renderer)
    probe = renderer if mode == "auv3" else None
    with running_instances(probe) if probe else nullcontext(None) as instances:
        await serve_audition(acknowledged, instances, gain, renderer, mode, block_frames, planar, vary_input)


async def serve_audition(acknowledged, instances, gain, renderer, mode, block_frames, planar, vary_input):
    native = instances["mix"] if instances else None
    portable = mode.startswith("portable-")
    linear = mode in PORTABLE_RAMP_MODES
    backend = native or (PortableGainFixture(linear) if portable else GainFixture())
    session = ReferencePluginSession("song", {"lead": backend}, lambda _: True, lambda *_: True)
    frames, channels, parameter, expected_points = fixture_settings(mode)
    source = host_audio(vary_input) if mode == "portable-ramp-cabi" else None
    runs = []

    def render(key, points):
        runs.append((key, points))
        if native:
            samples = render_native(native, key, points)
        elif mode == "portable-ramp-cabi":
            samples = render_cabi_ramp(renderer, block_frames, points, planar, source)
        elif linear:
            samples = render_portable_ramp(renderer, block_frames, points)
        elif gain:
            samples = render_portable(gain, points)
        else:
            samples = SAMPLES
        return {"status": "rendered", "samples": samples}

    block = {"id": "long-audition", "frameCount": frames}
    if linear:
        block["linearParameterIds"] = [parameter]
    offer = OfflineStepOffer(block, lambda: session.catalog("lead"),
                             lambda key: key == parameter, render, max_points=2, sample_rate=48000,
                             pcm_channels=channels, pcm_layout="interleaved" if portable and not planar else "planar",
                             operation=LINEAR_RAMP if linear else AUTOMATION)
    client = ReferenceParameterClient(session, lambda _: True, lambda *_: True, lambda *_: True,
                                      find_timed_offer=lambda _: offer)

    def run_on_host(operation, is_cancelled):
        result = operation()
        if isinstance(result, dict) and "audioArtifact" in result and not acknowledged.exists():
            acknowledged.touch()
            deadline = monotonic() + 10
            while not is_cancelled():
                assert monotonic() < deadline, "MCP client did not cancel the completed render"
                sleep(0.01)
        return result

    await serve_parameter_mcp(client, run_on_host=run_on_host)
    assert runs == [(parameter, expected_points)]
    if native:
        assert next(row["value"] for row in native.snapshot()["parameters"] if row["id"] == LEAD) == 50
        assert instances["copy"].render() == [sample * 0.75 for sample in SOURCE_PCM]


async def check(acknowledged, renderer, mode, block_frames, planar, vary_input):
    renderer_args = []
    if mode == "auv3":
        renderer_args = [str(renderer)]
    elif renderer:
        renderer_args = [f"--{mode}", str(renderer)]
    if mode in PORTABLE_RAMP_MODES:
        renderer_args += ["--dsp-block-frames", str(block_frames)]
    if planar:
        renderer_args.append("--dsp-planar")
    if vary_input:
        renderer_args.append("--dsp-vary-input")
    process = await asyncio.create_subprocess_exec(sys.executable, str(Path(__file__).resolve()), "--serve",
                                                   str(acknowledged), *renderer_args,
                                                   stdin=asyncio.subprocess.PIPE, stdout=asyncio.subprocess.PIPE)
    try:
        await exchange(process, "initialize", {
            "protocolVersion": "2025-11-25", "capabilities": {},
            "clientInfo": {"name": "ostf-audio-artifact-test", "version": "1"},
        }, 1)
        await exchange(process, "notifications/initialized", {})
        tools = (await exchange(process, "tools/list", {}, 2))["tools"]
        schemas = {tool["name"]: Draft202012Validator(tool["outputSchema"]) for tool in tools if "outputSchema" in tool}
        catalog_schema = schemas["ostf_read_catalog"]
        Draft202012Validator.check_schema(catalog_schema.schema)
        fixture = Path(__file__).resolve().parents[3] / "sdk" / "fixtures" / "tool-parameter-catalog.json"
        sample_catalog = json.loads(fixture.read_text(encoding="utf-8"))["catalog"]
        catalog_schema.validate({"catalog": sample_catalog})
        hidden = next(row for row in sample_catalog["parameters"] if not row["access"]["read"])
        hidden["value"] = False
        assert not catalog_schema.is_valid({"catalog": sample_catalog}), "Schema allowed an unreadable value"
        assert not catalog_schema.is_valid({"catalog": {}, "status": "denied"})
        sequence = 2

        async def call(method, *, error=False, **arguments):
            nonlocal sequence
            sequence += 1
            name = "ostf_" + method
            response = await exchange(process, "tools/call", {"name": name, "arguments": arguments}, sequence)
            assert response["isError"] is error, response
            result = response["structuredContent"]
            if name in schemas:
                schemas[name].validate(result)
            return result

        catalog = (await call("read_catalog", instanceId="lead"))["catalog"]
        assert catalog["instanceId"] == "lead" and catalog["parameters"]
        assert await call("read_catalog", instanceId="missing") == {"catalog": None}
        offer = (await call("read_timed_offer", instanceId="lead"))["offer"]
        frames, channels, parameter, points = fixture_settings(mode)
        portable = mode.startswith("portable-")
        assert offer["audioFormat"] == {"sampleRate": 48000, "frameCount": frames,
                                        "channelCount": channels,
                                        "layout": "interleaved" if portable and not planar else "planar"}
        if portable:
            instance, = (await call("list_instances"))["instances"]
            plugin_id = PortableGainFixture(mode in PORTABLE_RAMP_MODES).plugin_id
            assert instance["plugin"] == {"format": "portable-dsp", "pluginId": plugin_id}
        if mode in PORTABLE_RAMP_MODES:
            assert offer["operation"] == LINEAR_RAMP and offer["parameterIds"] == [parameter]
            timed_points = [{"frameOffset": frame, "durationFrames": duration, "value": value}
                            for frame, duration, value in points]
        else:
            timed_points = [{"frameOffset": frame, "value": value} for frame, value in points]
        fields = {key: offer[key] for key in ("projectId", "instanceId", "projectRevision", "catalogRevision")}
        fields.update(blockId=offer["block"]["id"], parameterId=parameter, before=75, unit="percent", points=timed_points)
        proposal = json.dumps({**{key: offer[key] for key in ("revision", "target", "operation")}, "input": fields})
        lookup = {"instanceId": "lead", "blockId": offer["block"]["id"]}
        assert await call("read_timed_audio_result", error=True, **lookup) == {"status": "not-found"}
        sequence += 1
        await send(process, "tools/call", {
            "name": "ostf_render_timed", "arguments": {"instanceId": "lead", "proposal": proposal},
        }, sequence)
        deadline = monotonic() + 10
        while not acknowledged.exists():
            assert monotonic() < deadline, "MCP render did not retain audio"
            await asyncio.sleep(0.01)
        await send(process, "notifications/cancelled", {"requestId": sequence})
        cancelled = await receive(process)
        assert cancelled["id"] == sequence and "error" in cancelled, cancelled
        result = await call("read_timed_audio_result", **lookup)
        assert await call("read_timed_audio_result", **lookup) == result
        assert result["audioFormat"] == offer["audioFormat"] and "samples" not in result
        artifact = result["audioArtifact"]
        collected = bytearray()
        for offset in range(0, artifact["byteLength"], artifact["maxChunkBytes"]):
            length = min(artifact["byteLength"] - offset, artifact["maxChunkBytes"])
            reply = await call("read_timed_audio", instanceId="lead", artifactId=artifact["id"],
                               byteOffset=offset, byteLength=length)
            assert reply["byteOffset"] == offset and reply["byteLength"] == length
            collected += b64decode(reply["dataBase64"], validate=True)
        expected = SAMPLES
        if mode == "auv3":
            gains = [0.75] + [0.25] * (frames - 4) + [0.5] * 3
            expected = [sample * gain for sample, gain in zip(SOURCE_PCM * (frames // 4), gains, strict=True)]
        elif mode == "portable-dsp":
            gains = [0.75] + [0.25] * (frames - 4) + [0.5] * 3
            expected = [sample * gain for gain in gains for sample in PORTABLE_INPUT]
        elif mode in PORTABLE_RAMP_MODES:
            gains = ([0.75] * 509 + [0.75 - i / 16 for i in range(1, 9)]
                     + [0.25 + i / 16 for i in range(1, 5)] + [0.5] * (frames - 521))
            source = host_audio(vary_input)
            expected = [sample * gain for frame, gain in zip(source, gains, strict=True) for sample in frame]
            if planar:
                expected = [sample * gain for plane in zip(*source, strict=True)
                            for sample, gain in zip(plane, gains, strict=True)]
        assert collected == struct.pack(f"<{len(expected)}d", *expected)
        assert sha256(collected).hexdigest() == artifact["sha256"]
        assert await call("render_timed", error=True, instanceId="lead", proposal=proposal) == {"status": "stale-block"}
        process.stdin.close()
        assert await asyncio.wait_for(process.wait(), timeout=10) == 0
    finally:
        if process.returncode is None:
            process.kill()
            await process.wait()
    label = {"auv3": "native AUv3", "portable-dsp": "Portable DSP C ABI", "portable-ramp": "Portable DSP C++ ramp",
             "portable-ramp-cabi": "Portable DSP C ABI ramp", "synthetic": "synthetic stereo"}[mode]
    if mode in PORTABLE_RAMP_MODES:
        label += f", {block_frames}-frame DSP blocks"
    if planar:
        label += ", planar"
    if vary_input:
        label += ", varying host input"
    print(f"MCP timed audio ({label}): cancelled the render reply, recovered the descriptor, "
          f"and verified all {len(collected)} PCM bytes.")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("probe", nargs="?", type=Path, help="AUv3 parameter-tree probe")
    parser.add_argument("--portable-dsp", type=Path, help="Installed Portable DSP C-ABI shared library")
    parser.add_argument("--portable-ramp", type=Path, help="Standalone Portable DSP gain-timeline example")
    parser.add_argument("--portable-ramp-cabi", type=Path, help="Installed Portable DSP gain smoother C ABI")
    parser.add_argument("--dsp-block-frames", type=int, help="Processing block size for the Portable DSP ramp example")
    parser.add_argument("--dsp-planar", action="store_true", help="Use planar buffers with --portable-ramp-cabi")
    parser.add_argument("--dsp-vary-input", action="store_true",
                        help="Supply distinct varying left and right host signals to --portable-ramp-cabi")
    parser.add_argument("--serve", type=Path, help="Internal acknowledgement path for the MCP subprocess")
    args = parser.parse_args()
    renderers = [(mode, path) for mode, path in
                 (("auv3", args.probe), ("portable-dsp", args.portable_dsp), ("portable-ramp", args.portable_ramp),
                  ("portable-ramp-cabi", args.portable_ramp_cabi))
                 if path is not None]
    if len(renderers) > 1:
        parser.error("choose one renderer")
    mode, path = renderers[0] if renderers else ("synthetic", None)
    renderer = path.resolve(strict=True) if path else None
    block_frames = 512 if args.dsp_block_frames is None else args.dsp_block_frames
    if args.dsp_block_frames is not None and (mode not in PORTABLE_RAMP_MODES or not 0 < block_frames <= PORTABLE_FRAMES):
        parser.error("--dsp-block-frames requires a Portable DSP ramp renderer and a value from 1 to 48000")
    if args.dsp_planar and mode != "portable-ramp-cabi":
        parser.error("--dsp-planar requires --portable-ramp-cabi")
    if args.dsp_vary_input and mode != "portable-ramp-cabi":
        parser.error("--dsp-vary-input requires --portable-ramp-cabi")
    if args.serve:
        asyncio.run(serve(args.serve, renderer, mode, block_frames, args.dsp_planar, args.dsp_vary_input))
    else:
        with TemporaryDirectory(prefix="ostf-timed-audio-") as directory:
            asyncio.run(check(Path(directory) / "retained", renderer, mode, block_frames,
                              args.dsp_planar, args.dsp_vary_input))
