"""Score-only project output for bounded MIDI performances."""
from hashlib import sha256
import json
import re

from . import ByteSequence
from . import _score_midi as midi
from . import _package_conversion as package
from ._package import package_score
from ._zip import _write_stored_ostfp

TARGETS = ("ostfp@1.2.0", "ostfp@2.0.0")
OPTIONS = ("projectId", "title", "padToBar")


def routes():
    return [dict(route, target=dst, profile="midi-project-v1", scoreOnly=True,
                 projection=package.VERSIONS[dst], options=route["options"] + list(OPTIONS))
            for route in midi.routes() if route["target"] == midi.CORE for dst in TARGETS]


def encode(value):
    return json.dumps(value, ensure_ascii=False, separators=(",", ":")).encode()


def legacy(score, project_id, limit):
    # Construct only the 5.2 single-channel performance subset. The part
    # carries its channel, so event-local channel overrides are unnecessary.
    for part in score["tracks"]:
        clip = part["clips"][0]
        for event in clip["notes"] + clip["midiEvents"]:
            del event["channel"]
        if not clip["midiEvents"]:
            del clip["midiEvents"]
    core = encode(dict(format="OSTF", version="5.2.0", ppq=score["ppq"], song=score["song"],
                       timeline=score["timeline"], tracks=score["tracks"], soundSlots=score["soundSlots"],
                       harmony=score["harmony"], resources=[],
                       lyrics=dict(documents=[], units=[], phrases=[], alignments=[])))
    return core, store_legacy(core, project_id, score["song"]["title"], limit)


def store_legacy(core, project_id, title, limit):
    manifest = encode(dict(packageFormat="OSTFP", packageVersion="1.2.0", projectId=project_id,
                           title=title, assets=[], bindings=[], documents=[],
                           score=dict(path="score.ostf", format="OSTF", version="5.2.0",
                                      sha256=sha256(core).hexdigest())))
    output = _write_stored_ostfp("score.ostf", ByteSequence.capture(b"application/vnd.ostf-project+zip", limit),
                                 ByteSequence.capture(manifest, limit), ByteSequence.capture(core, limit),
                                 [], package.LIMITS)
    return output.copy_bytes()


def convert(req, data, require, budget):
    src, dst = req["source"], req["target"]
    opts = req.get("options", {})
    require(isinstance(opts, dict) and "trackIds" not in req, "unsupported", "OPTION", "/options")
    project_id = opts.get("projectId")
    require(isinstance(project_id, str) and re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]{0,127}", project_id),
            "invalid", "PROJECT_ID", "/options/projectId")
    pad = opts.get("padToBar", False)
    require(type(pad) is bool, "invalid", "OPTION", "/options/padToBar")
    settings = {k: v for k, v in opts.items() if k not in OPTIONS}
    meta, raw = midi.convert(src, midi.CORE, data, None, settings, require, budget)
    score = json.loads(raw)
    title = opts.get("title", score["song"]["title"])
    require(isinstance(title, str) and title.strip() and len(title.encode()) <= 4096,
            "invalid", "TITLE", "/options/title")
    score["song"]["title"] = title
    timeline = score["timeline"]
    end = timeline["duration"]
    if pad:
        first = timeline["meterChanges"][0]
        bar, remainder = divmod(score["ppq"] * 4 * first["numerator"], first["denominator"])
        require(bar and not remainder, "unsupported", "BAR_GRID", "/timeline/meterChanges/0")
        timeline["duration"] = (end + bar - 1) // bar * bar
        for part in score["tracks"]:
            part["clips"][0]["duration"] = timeline["duration"]
        if timeline["duration"] != end:
            meta["warnings"].append(dict(code="PADDED_END", path="/timeline/duration"))
    timeline["sections"] = [dict(id="section-1", name=title, start=0, duration=timeline["duration"])]
    if dst == "ostfp@1.2.0":
        core, output = legacy(score, project_id, budget)
    else:
        core = encode(score)
        output = package_score(core, package.LIMITS, project_id, title).original.copy_bytes()
    require(len(output) <= budget, "limit", "OUTPUT", "/")
    reopened, path = package.extract(output, dst, require, package.LIMITS)
    require(core == reopened, "failed", "READBACK", path)
    meta.update(target=dst, options=opts)
    meta["warnings"].append(dict(code="SCORE_ONLY", path="/"))
    meta["report"].update(profile="midi-project-v1", scorePath=path, scoreSha256=sha256(core).hexdigest(),
                          outputSha256=sha256(output).hexdigest(), paddedTicks=timeline["duration"] - end)
    return meta, output
