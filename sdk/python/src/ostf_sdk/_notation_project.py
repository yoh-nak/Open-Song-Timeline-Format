"""Checked notation projects. The 5.2 path accepts only the generated score subset."""
from hashlib import sha256
import json
import re

from . import _notation_worker as notation
from . import _package_conversion as package
from ._midi_project import encode, store_legacy
from ._package import package_score

OLD = "ostfp@1.2.0"
CURRENT = "ostfp@2.0.0"
INPUTS = (notation.XML, notation.MXL)
PROFILE = "notation-project-v1"
PAIRS = [(s, t) for s in INPUTS for t in (OLD, CURRENT)] + [(OLD, t) for t in INPUTS]


def routes():
    return [dict(source=s, target=t, profile=PROFILE, scoreOnly=True, maxParts=8,
                 options=[] if s == OLD else ["fallbackBpm", "projectId"],
                 projection=package.VERSIONS[OLD if s == OLD else t])
            for s, t in PAIRS]


def project_fields(score, writing, require):
    # The notation importer's closed, pitched subset has no performance state.
    fields = {"song", "timeline", "tracks", "harmony", "soundSlots", "resources", "lyrics", "notation", "ppq"}
    require(set(score) == fields | {"format", "version"} and not score["resources"] and not score["soundSlots"]
            and score["notation"]["profileVersion"] == "1.0.0" and 1 <= len(score["tracks"]) <= 8,
            "unsupported", "NOTATION_SUBSET", "/score")
    for i, part in enumerate(score["tracks"]):
        path = f"/tracks/{i}"
        channel = dict(mode="singleChannel", channel=i+1)
        require(part.get("trackType") == "melodic" and
                part.get("midi") == (None if writing else channel), "unsupported", "ROUTING", path)
        if writing:
            part["midi"] = channel
        else:
            del part["midi"]
        for j, clip in enumerate(part["clips"]):
            require("midiEvents" not in clip, "unsupported", "PERFORMANCE", f"{path}/clips/{j}")
            for k, note in enumerate(clip["notes"]):
                require("pitch" in note and "channel" not in note and
                        (("velocity" not in note) if writing else note.get("velocity") == 80),
                        "unsupported", "PERFORMANCE", f"{path}/clips/{j}/notes/{k}")
                if writing:
                    note["velocity"] = 80
                else:
                    del note["velocity"]
    return encode(dict(format="OSTF", version="5.2.0" if writing else "6.0.0",
                       **{key: score[key] for key in score if key in fields}))


def convert(req, data, require, budget):
    src, dst, opts = req["source"], req["target"], req.get("options", {})
    require(isinstance(opts, dict) and "trackIds" not in req, "unsupported", "OPTION", "/options")
    if src == OLD:
        require(not opts, "unsupported", "OPTION", "/options")
        core, path = package.extract(data, src, require, package.LIMITS)
        current = project_fields(json.loads(core), False, require)
        meta, output = notation.convert(notation.CORE, dst, current, require, {})
        meta["report"]["notPreserved"].extend(["assets", "session state", "companion documents"])
    else:
        project_id = opts.get("projectId", "notation-" + sha256(data).hexdigest())
        require(isinstance(project_id, str) and re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]{0,127}", project_id),
                "invalid", "PROJECT_ID", "/options/projectId")
        settings = {k: v for k, v in opts.items() if k != "projectId"}
        meta, core = notation.convert(src, notation.CORE, data, require, settings)
        score = json.loads(core)
        if dst == OLD:
            core = project_fields(score, True, require)
            output = store_legacy(core, project_id, score["song"]["title"], budget)
        else:
            output = package_score(core, package.LIMITS, project_id, score["song"]["title"]).original.copy_bytes()
        reopened, path = package.extract(output, dst, require, package.LIMITS)
        require(reopened == core, "failed", "READBACK", path)
        meta["report"]["projectId"] = project_id
    require(len(output) <= budget, "limit", "OUTPUT", "/")
    meta.update(source=src, target=dst, options=opts)
    meta["warnings"].append(dict(code="SCORE_ONLY", path="/"))
    if OLD in (src, dst):
        meta["warnings"].append(dict(code="DEFAULT_PERFORMANCE", path="/tracks"))
    meta["report"].update(profile=PROFILE, sourceSha256=sha256(data).hexdigest(), scorePath=path,
                          scoreSha256=sha256(core).hexdigest(), outputSha256=sha256(output).hexdigest())
    return meta, output
