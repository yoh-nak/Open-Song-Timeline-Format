"""Score and native production host projections of bounded OSTFP bytes."""
from hashlib import sha256
import json

from . import ByteSequence
from ._json import parse_json
from ._note_exchange import LIMIT
from ._package import open_project, package_score
from ._zip import OstfpLimits, read_zip

VERSIONS = {"ostfp@1.1.0": "ostf@5.1.0", "ostfp@1.2.0": "ostf@5.2.0",
            "ostfp@1.4.0": "ostf@5.4.0", "ostfp@2.0.0": "ostf@6.0.0"}
WRITERS = {("ostf@5.4.0", "ostfp@1.4.0"), ("ostf@6.0.0", "ostfp@2.0.0")}
LIMITS = OstfpLimits(LIMIT, 256, LIMIT)
PROJECT_TARGETS = {"svp@113", "vsqx@4", "ustx@0.6", "smf@0", "smf@1", "chordpro@1",
                   "musicxml@4.0", "mxl@4.0", "score-pdf@1", "dawproject@1.0"}


def routes(base):
    result = [dict(source=s, target=t, options=["projectId", "title"], profile="package-score-v1")
              for s, t in sorted(WRITERS)]
    for package, core in VERSIONS.items():
        result.append(dict(source=package, target=core, options=[], profile="extract-score-v1"))
        for route in base:
            if route["source"] == core and route["target"] in PROJECT_TARGETS:
                if route["target"] in ("vsqx@4", "ustx@0.6") and route.get("profile") != "voices-v1":
                    continue
                entry = dict(route, source=package, projection=core, scoreOnly=True)
                if route.get("profile") == "voices-v1":
                    entry["vocalPackageSha256"] = True
                if package == "ostfp@2.0.0" and route["target"] == "dawproject@1.0":
                    entry.update(scoreOnly=False, defaultScoreOnly=True, productionProfile="production-daw-v1",
                                 nativeAudioRegions=256, staticMixer=True, maxSubmixes=8, maxReturns=8,
                                 sendTypes=["pre", "post"], panModes=["step", "linear"])
                result.append(entry)
    result.append(dict(source="ostfp@1.2.0", target="dawproject@1.0", profile="production-daw-v1",
                       productionProfile="production-daw-v1", scoreProfile="score-daw-v1", defaultScoreOnly=False,
                       options=["profile", "missingVelocity", "omitHostExtensions", "trackIds",
                                "compSelections", "includeEventEnds"],
                       scoreOnly=False, nativeAudioRegions=256, staticMixer=True, maxSubmixes=8, maxReturns=8,
                                 sendTypes=["pre", "post"], panModes=["step", "linear"]))
    return result


def extract(data, source, require, limits):
    members = read_zip(ByteSequence.capture(data, limits.max_archive_bytes), limits)
    require(members["mimetype"].copy_bytes() == b"application/vnd.ostf-project+zip",
            "invalid", "MIME", "mimetype")
    manifest = members["manifest.json"].copy_bytes()
    require(len(manifest) <= LIMIT, "limit", "MANIFEST_SIZE", "manifest.json")
    parse_json(manifest)
    doc = json.loads(manifest)
    core = VERSIONS[source]
    spec = doc["score"]
    require(doc["packageFormat"] == "OSTFP" and doc["packageVersion"] == source.split("@")[1]
            and spec["format"] == "OSTF" and spec["version"] == core.split("@")[1],
            "invalid", "BINDING", "manifest.json#/score")
    path = spec["path"]
    require(path in members and path not in ("manifest.json", "mimetype"), "invalid", "SCORE_PATH", "manifest.json#/score/path")
    score = members[path].copy_bytes()
    require(len(score) <= LIMIT, "limit", "SCORE_SIZE", path)
    require(sha256(score).hexdigest() == spec["sha256"], "invalid", "DIGEST", "manifest.json#/score/sha256")
    parse_json(score)
    parsed = json.loads(score)
    require(parsed["version"] == spec["version"] and parsed["format"] == "OSTF",
            "invalid", "SCORE_BINDING", path)
    if source in ("ostfp@2.0.0", "ostfp@1.4.0"):
        opened = open_project(data, limits)
        require(opened.score.original.copy_bytes() == score and opened.score_path == path,
                "failed", "READBACK", path)
    return score, path


def convert(req, data, require, prepare, budget=LIMIT):
    src, dst, opts = req["source"], req["target"], req.get("options", {})
    require(isinstance(opts, dict), "invalid", "OPTION", "/options")
    report = dict(sourceSha256=sha256(data).hexdigest(), projectionChecked=True, notPreserved=[])
    warnings = []
    if (src, dst) in WRITERS:
        require("trackIds" not in req and set(opts) <= {"projectId", "title"}, "unsupported", "OPTION", "/options")
        require(isinstance(opts.get("projectId"), str) and opts["projectId"], "invalid", "PROJECT_ID", "/options/projectId")
        parse_json(data)
        doc = json.loads(data)
        require(doc["version"] == src.split("@")[1], "invalid", "VERSION", "/version")
        package = package_score(data, LIMITS, opts["projectId"], opts.get("title", doc["song"]["title"]))
        output = package.original.copy_bytes()
        require(package.score.original.copy_bytes() == data, "failed", "READBACK", "/score")
        report.update(profile="package-score-v1", scorePath=package.score_path)
        warnings.append(dict(code="SCORE_ONLY", path="/"))
    else:
        core = VERSIONS[src]
        require(dst == core or dst in PROJECT_TARGETS, "unsupported", "ROUTE", "/target")
        snapshot = opts.get("vocalTrackSnapshot")
        bound = (dst in ("svp@113", "vsqx@4", "ustx@0.6") and isinstance(snapshot, dict)
                 and "packageSha256" in snapshot)
        if bound:
            key = "/options/vocalTrackSnapshot/packageSha256"
            digest = snapshot["packageSha256"]
            require(isinstance(digest, str) and len(digest) == 64 and all(c in "0123456789abcdef" for c in digest),
                    "invalid", "VOCAL_PACKAGE_DIGEST", key)
            require(digest == report["sourceSha256"], "stale", "VOCAL_PACKAGE_CHANGED", key)
        score, path = extract(data, src, require, OstfpLimits(budget, 256, budget))
        if (src == "ostfp@1.2.0" and dst == "dawproject@1.0"
                and opts.get("profile") != "score-daw-v1"):
            require(opts.get("profile", "production-daw-v1") == "production-daw-v1",
                    "unsupported", "PROFILE", "/options/profile")
            from ._production_daw import convert as mixed
            return mixed(dict(req, options=opts), data, score, path, budget, require)
        if src == "ostfp@2.0.0" and dst == "dawproject@1.0" and opts.get("profile") == "production-daw-v1":
            from ._production_daw import convert as mixed
            return mixed(req, data, score, path, budget, require)
        warnings.append(dict(code="SCORE_ONLY", path=path))
        if src in ("ostfp@1.1.0", "ostfp@1.2.0"):
            warnings.append(dict(code="LEGACY_PROJECTION", path="manifest.json"))
        if dst == core:
            require("trackIds" not in req and not opts, "unsupported", "OPTION", "/options")
            report["profile"] = "extract-score-v1"
            output = score
        else:
            if dst in ("ustx@0.6", "vsqx@4"):
                opts = {"profile": "voices-v1", **opts}
            nested = opts
            if bound:
                # Keep any host-provided Core digest for independent validation by voices-v1.
                inner = snapshot.copy()
                del inner["packageSha256"]
                inner.setdefault("sourceSha256", sha256(score).hexdigest())
                nested = dict(opts, vocalTrackSnapshot=inner)
                report["vocalPackageChecked"] = True
            if dst == "chordpro@1" and "displaySnapshot" in opts:
                from ._chordpro import check_display_source
                # Bind the host request to the archive before projecting its verified score.
                snapshot = opts["displaySnapshot"]
                check_display_source(snapshot, data, require)
                nested = dict(opts, displaySnapshot=dict(snapshot, sourceSha256=sha256(score).hexdigest()))
            meta, output = prepare(dict(req, source=core, options=nested), score)
            warnings.extend(meta["warnings"])
            report.update(meta["report"])
        report.update(sourceSha256=sha256(data).hexdigest(), scorePath=path, scoreSha256=sha256(score).hexdigest())
        report["notPreserved"] = [*report.get("notPreserved", []), "assets", "session state", "companion documents"]
    report["outputSha256"] = sha256(output).hexdigest()
    return dict(source=src, target=dst, options=opts, trackIds=req.get("trackIds"), warnings=warnings,
                report=report), output
