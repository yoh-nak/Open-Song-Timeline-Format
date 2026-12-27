# SPDX-License-Identifier: MIT
"""Bounded native WAV projection for OSTFP 1.2 with a 5.2 score and 0.5 session."""
from dataclasses import dataclass
from hashlib import sha256
import json

from . import ByteSequence
from ._json import parse_json
from ._note_exchange import LIMIT
from ._zip import read_zip


@dataclass(frozen=True)
class Window:
    channel_id: str
    source_asset_id: str
    sample_rate_hz: int
    source_start_frame: int
    source_frame_count: int


def read(data, limits, score, require, *, allow_notes=False):
    members = read_zip(ByteSequence.capture(data, limits.max_archive_bytes), limits)
    manifest = json.loads(members["manifest.json"].copy_bytes())  # already checked by extract()
    docs = manifest["documents"]
    require(len(docs) == 1 and docs[0]["role"] == "productionSession" and
            docs[0]["family"] == "OSTF-Production-Session" and docs[0]["version"] == "0.5.0",
            "unsupported", "SESSION", "/documents")
    doc = docs[0]["path"]
    reserved = {"mimetype", "manifest.json", manifest["score"]["path"]}
    require(doc not in reserved and doc in members, "invalid", "SESSION_PATH", "/documents/0/path")
    raw = members[doc].copy_bytes()
    require(len(raw) <= LIMIT, "limit", "SESSION_SIZE", doc)
    require(sha256(raw).hexdigest() == docs[0]["sha256"], "invalid", "DIGEST", doc)
    parse_json(raw)
    session = json.loads(raw)
    require(session["profile"] == docs[0]["family"] and session["profileVersion"] == "0.5.0"
            and session["score"]["formatVersion"] == "5.2.0"
            and session["score"]["sha256"] == sha256(score).hexdigest(), "invalid", "BINDING", doc+"#/score")
    core = json.loads(score)
    for key, field in (("documentId", "id"), ("revisionId", "revisionId")):
        if key in session["score"]:
            require(session["score"][key] == core.get("document", {}).get(field) and session["score"][key],
                    "invalid", "BINDING", doc+"#/score/"+key)
    for field in ("audioModel", "audioTakeGroups", "sidechainConnections", "devices"):
        require(not session.get(field), "unsupported", "SESSION_STATE", doc+"#/"+field)
    require(not manifest.get("externalAssets"), "unsupported", "EXTERNAL", "manifest.json#/externalAssets")

    def index(rows, path, maximum):
        require(isinstance(rows, list), "invalid", "ARRAY", path)
        require(len(rows) <= maximum, "limit", "COUNT", path)
        result = {}
        for i, row in enumerate(rows):
            key = row["id"]
            require(isinstance(key, str) and key and key not in result, "invalid", "ID", f"{path}/{i}/id")
            result[key] = row
        return result

    require(session.get("audioRegions") or allow_notes, "unsupported", "NO_AUDIO", doc)
    require(isinstance(session.get("automation", []), list), "invalid", "ARRAY", doc+"#/automation")
    assets = index(manifest["assets"], "manifest.json#/assets", 64)
    sources = index(session["assets"], doc+"#/assets", 64)
    channels = index(session["channels"], doc+"#/channels", 81)
    regions = index(session["audioRegions"], doc+"#/audioRegions", 256)
    for i, ch in enumerate(channels.values()):
        cp = f"{doc}#/channels/{i}"
        require(type(ch["audioChannels"]) is int and ch["audioChannels"] in (1, 2)
                and type(ch["gainDb"]) in (int, float) and type(ch["pan"]) in (int, float)
                and type(ch["soloSafe"]) is bool and isinstance(ch["deviceIds"], list),
                "invalid", "CHANNEL_STATE", cp)
        require(ch["kind"] != "master" or "outputChannelId" not in ch, "unsupported", "OUTPUT", cp)
    require(len(manifest["bindings"]) <= 64, "limit", "COUNT", "/bindings")
    require(len({a["path"] for a in assets.values()}) == len(assets), "invalid", "ASSET_PATH", "/assets")
    bindings = {}
    paths = set()
    for i, binding in enumerate(manifest["bindings"]):
        path = f"manifest.json#/bindings/{i}"
        require(binding["documentPath"] == doc and binding["resourceKind"] == "productionAsset",
                "unsupported", "BINDING_KIND", path)
        key, asset = binding["resourceId"], binding["assetId"]
        require(key in sources and key not in bindings and asset in assets, "invalid", "BINDING", path)
        spec, descriptor = assets[asset], sources[key]
        name = spec["path"]
        require(name in members and name not in reserved and name != doc, "invalid", "ASSET_PATH", path)
        require(spec["purpose"] == descriptor["purpose"] == "audioSource"
                and spec["mediaType"] == descriptor["mediaType"] == "audio/wav", "unsupported", "WAVE", path)
        require(name not in paths, "unsupported", "SHARED_BINDING", path)
        blob = members[name]
        require(blob.identify().sha256 == spec["sha256"] == descriptor["sha256"], "invalid", "DIGEST", name)
        size = len(blob.copy_bytes())
        require(spec["sizeBytes"] == descriptor.get("byteLength", size) == size,
                "invalid", "ASSET_SIZE", name)
        for field in ("sampleRateHz", "audioChannels", "frameCount"):
            require(type(descriptor[field]) is int and descriptor[field] > 0, "invalid", "WAVE", path)
        bindings[key] = blob
        paths.add(name)
    require(set(bindings) == set(sources) and len(paths) == len(assets), "invalid", "BINDING", "/bindings")
    end = core["timeline"]["duration"]
    windows = []
    for i, row in enumerate(regions.values()):
        path = f"{doc}#/audioRegions/{i}"
        key = row["sourceAssetId"]
        require(key in sources and row["channelId"] in channels, "invalid", "BINDING", path)
        require(type(row["gainDb"]) in (int, float), "invalid", "LEVEL", path)
        for start, length, bound in (("startTick", "durationTicks", end),
                                     ("sourceStartFrame", "sourceFrameCount", sources[key]["frameCount"])):
            require(type(row[start]) is int and type(row[length]) is int and row[start] >= 0
                    and row[length] > 0 and row[start]+row[length] <= bound, "invalid", "RANGE", path+"/"+start)
        windows.append(Window(row["channelId"], key, sources[key]["sampleRateHz"],
                              row["sourceStartFrame"], row["sourceFrameCount"]))
    return doc, session, windows, bindings
