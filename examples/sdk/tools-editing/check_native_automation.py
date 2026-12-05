"""Render the same confirmed automation proposal through native gain fixtures."""

import json
from pathlib import Path
import subprocess
import sys
from types import SimpleNamespace

from block_automation_host import OfflineStepOffer
from check_native_parameter import HERE, require
from ostf_sdk import (
    check_draft_tool_parameter_proposal, parse_draft_tool_parameter_catalog, parse_draft_tool_proposal_request,
)
from parameter_pipe import dispatch_parameter_frame
from plugin_parameter_host import ReferenceParameterClient, ReferencePluginSession


def encode(value):
    return json.dumps(value, allow_nan=False).encode()


def automation_command(executable, module, *, vst3=False, seek=False):
    command = [str(Path(path).resolve(strict=True)) for path in (executable, module)]
    if vst3:
        command.append("--fixture")
    command.append("--automation-seek" if seek else "--automation-session")
    return command


def encode_plan(fields):
    return "\n".join([f"{fields['before']} {len(fields['points'])}", *(
        f"{int(point['frameOffset'])} {point['value']}" for point in fields["points"]
    )])


def rendered_blocks(output, *, vst3=False):
    prefix = "automation samples "
    lines = output.splitlines()
    if vst3:
        lines = [line[len(prefix):] for line in lines if line.startswith(prefix)]
    return [[float(value) for value in line.split()] for line in lines]


def render_probe_block(command, fields, *, vst3):
    result = subprocess.run(command, input=encode_plan(fields), text=True, capture_output=True, check=True, timeout=10)
    blocks = rendered_blocks(result.stdout, vst3=vst3)
    require(len(blocks) == 1, "the native probe did not report one rendered block")
    return blocks[0]


def native_step_offer(command, catalog, block, launched, *, vst3):
    """Connect the authored gain catalog to the existing offline native probe."""
    parameter, = catalog["parameters"]
    snapshot = {"catalogRevision": catalog["catalogRevision"], "parameters": [{**parameter, "writable": False}]}
    backend = SimpleNamespace(format=catalog["plugin"]["format"], plugin_id=catalog["plugin"]["pluginId"],
                              snapshot=lambda: snapshot)
    instance = catalog["instanceId"]
    session = ReferencePluginSession(catalog["projectId"], {instance: backend}, lambda _: True, lambda *_: True)

    def render(_parameter, points):
        launched.append(points)
        fields = {"before": parameter["value"], "points": [
            {"frameOffset": offset, "value": value} for offset, value in points
        ]}
        *samples, held = render_probe_block(command, fields, vst3=vst3)
        return {"status": "rendered", "samples": samples, "heldValue": held}

    offer = OfflineStepOffer(block, lambda: session.catalog(instance), lambda key: key == parameter["id"], render,
                             max_points=2, sample_rate=48000, pcm_channels=1 if vst3 else 2)
    return session, offer


def replay_bound_pipe(command, catalog, block, request, expected, *, vst3):
    """Use the shared connection-bound route with the existing native step probe."""
    parameter, = catalog["parameters"]
    instance = catalog["instanceId"]
    launched = []
    prompts = []
    session, offer = native_step_offer(command, catalog, block, launched, vst3=vst3)

    def confirm(action, key, _source):
        prompts.append((action, key))
        return True

    caller = ReferenceParameterClient(session, lambda _: True, lambda *_: True, confirm,
                                      find_timed_offer=lambda _: offer)
    other = ReferenceParameterClient(session, lambda _: True, lambda *_: True, confirm,
                                     find_timed_offer=lambda _: offer)

    def exchange(client, method, **fields):
        return dispatch_parameter_frame(client, encode({"method": method, "instanceId": instance, **fields}) + b"\n")

    try:
        descriptor = exchange(caller, "read-timed-offer")["offer"]
        require(descriptor["operation"] == request["operation"] and descriptor["parameterIds"] == [parameter["id"]],
                "step operation was not discovered")
        audio_format = {"sampleRate": 48000, "frameCount": 4, "channelCount": 1 if vst3 else 2, "layout": "planar"}
        require(descriptor["audioFormat"] == audio_format, "offered PCM format differs")
        source = encode(request).decode()
        require(exchange(other, "render-timed", proposal=source) == {"status": "denied"},
                "the second connection used the issued block")
        require(exchange(caller, "preview-timed-render", proposal=source) == {"status": "checked"},
                "timed preview failed")
        require(not launched and not prompts, "discovery or preview dispatched")
        response = exchange(caller, "render-timed", proposal=source)
        require(response == {"status": "rendered", "samples": expected[:-1], "heldValue": expected[-1],
                             "audioFormat": audio_format},
                "the shared route returned different PCM or held value")
        require(exchange(caller, "render-timed", proposal=source) == {"status": "stale-block"},
                "a consumed offer was accepted twice")
        require(len(launched) == 1 and prompts == [("render-timed", instance)],
                "the shared route rendered more than once")
    finally:
        caller.close()
        other.close()


def step_fixture(*, vst3):
    context = {"projectId": "song-session", "instanceId": "vocal-gain", "projectRevision": 1, "catalogRevision": 1}
    block = {"id": "reference-block-41", "frameCount": 4}
    grants = {"read": True, "automate": True, "write": False, "modulate": False}
    catalog = {
        **context, "revision": 1,
        "plugin": {
            "format": "vst3" if vst3 else "clap",
            "pluginId": "E9754965F53D424490F2FCCC39C4437B" if vst3 else "org.ostf.portable-dsp.gain-preview",
        },
        "parameters": [{"id": "gain", "name": "Gain", "type": "number", "unit": "percent", "value": 100,
                        "minimum": 0, "maximum": 100, "access": grants}],
    }
    return catalog, block


def replay(executable, module, *, vst3=False, saved_input=None):
    command = automation_command(executable, module, vst3=vst3)
    catalog, block = step_fixture(vst3=vst3)
    context = {key: catalog[key] for key in ("projectId", "instanceId", "projectRevision", "catalogRevision")}
    grants = catalog["parameters"][0]["access"]
    request = {
        "revision": 1, "target": "plugin-parameter", "operation": "automate-typed-plugin-parameter",
        "input": {**context, "blockId": block["id"], "parameterId": "gain", "unit": "percent", **(
            saved_input if saved_input is not None else
            {"before": 100, "points": [{"frameOffset": 1, "value": 50}, {"frameOffset": 3, "value": 25}]}
        )},
    }
    issued_block = block
    launches = 0

    def check(confirmed=False):
        nonlocal issued_block, launches
        parsed = parse_draft_tool_proposal_request(encode(request))
        status = check_draft_tool_parameter_proposal(
            parse_draft_tool_parameter_catalog(encode(catalog)), parsed, issued_block,
        )
        result = subprocess.run(
            ["node", str(HERE / "typed-parameter-gate.mjs")],
            input=encode({"cases": [{"catalog": catalog, "request": request, "block": issued_block}]}),
            capture_output=True, check=True, timeout=10,
        )
        require(json.loads(result.stdout) == [status], "the automation gates disagreed")
        if not confirmed or status != "checked":
            return status
        issued_block = None
        launches += 1
        fields = parsed["input"]
        return render_probe_block(command, fields, vst3=vst3)

    require(check() == "checked" and launches == 0, "preview dispatched")
    grants["automate"] = False
    require(check(confirmed=True) == "denied" and launches == 0, "revoked grant dispatched")
    grants["automate"] = True
    expected = [1, .5, .5, .25, 25] if vst3 else [1, .5, .5, .25, -1, -.5, -.5, -.25, 25]
    require(check(confirmed=True) == expected, "native frames or carried gain differ")
    require(check(confirmed=True) == "stale-block" and launches == 1, "consumed block dispatched again")
    replay_bound_pipe(command, catalog, block, request, expected, vst3=vst3)

    # Verify the adapter's own guard against a mismatch between the view and the real plug-in.
    stale = subprocess.run(command, input="75 1\n1 50\n", text=True, capture_output=True, timeout=10)
    stale_rejected = (stale.returncode == 4 and "stale automation gain" in stale.stderr and
                      "automation samples " not in stale.stdout) if vst3 else stale.returncode == 3 and not stale.stdout
    require(stale_rejected, "native adapter accepted a stale before value")
    print(f"{'VST3' if vst3 else 'CLAP'} automation: frames 1 and 3 applied; "
          "both SDKs and the bound pipe agreed; replay and native stale gain were refused.")


if __name__ == "__main__":
    arguments = sys.argv[1:]
    vst3 = bool(arguments and arguments[0] == "--vst3")
    paths = arguments[1:] if vst3 else arguments
    if len(paths) != 2:
        raise SystemExit("usage: check_native_automation.py [--vst3] HOST GAIN_MODULE")
    replay(*paths, vst3=vst3)
