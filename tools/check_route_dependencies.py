"""Conservative reuse guard for local, self-contained OSTFP member analyses."""
from dataclasses import dataclass
from io import BytesIO
import json
import struct
import wave
from zipfile import ZIP_DEFLATED, ZIP_STORED, ZipFile, ZipInfo

import capability_routes as cr
from route_history import encode

LIMITS = cr.sdk.OstfpLimits(8 << 20, 64, 16 << 20)
READERS = {"1.4.0": cr.sdk.inspect_ostfp, "2.0.0": cr.sdk.inspect_native_ostfp_candidate}
CASES = (
    ("examples/5.4/03-musical-expression.ostfp", "1.4.0", ("expression",)),
    ("examples/5.4/04-portable-dsp.ostfp", "1.4.0", ("gain", "audio", "coefficients")),
    ("examples/sdk/portable-gain-audio-region.ostfp", "2.0.0", ("gain", "audio")),
)


@dataclass(frozen=True)
class Snapshot:
    edition: str
    project: str
    archive: str
    score: str
    members: tuple
    analysis: str


def inspect(source, edition, analysis):
    if edition not in READERS or not isinstance(analysis, str) or not analysis.strip():
        raise ValueError("unsupported edition or missing analysis scope")
    package = READERS[edition](source, LIMITS)
    if (package.unresolved_external_asset_ids or package.unbound_resources
            or package.required_opaque_document_paths):
        raise ValueError("incomplete local dependency coverage")
    members = tuple((path, package.read_member(path).identify().sha256)
                    for path in sorted(package.member_paths))
    manifest = json.loads(package.read_member("manifest.json").copy_bytes())
    return Snapshot(edition, manifest["projectId"], package.original.identify().sha256,
                    dict(members)[package.score_path], members, analysis), package


def capture(source, edition, analysis):
    return inspect(source, edition, analysis)[0]


def compare(previous, current):
    old, new = dict(previous.members), dict(current.members)
    changed = sorted(p for p in old.keys() | new.keys() if old.get(p) != new.get(p))
    same_scope = (previous.edition, previous.project, previous.analysis) == (
        current.edition, current.project, current.analysis)
    return dict(sameArchive=previous.archive == current.archive, sameScope=same_scope,
                sameScore=previous.score == current.score, changedMembers=changed,
                reusable=same_scope and not changed and previous.score == current.score)


@dataclass(frozen=True)
class Measurement:
    snapshot: Snapshot
    samples: int
    sum_squares: int


def measure(source, edition, previous=None):
    """Exact integer sum of squares across all channels of the sole local PCM16 source."""
    current, package = inspect(source, edition, "single-source-pcm16-sum-squares/1")
    if previous is not None and compare(previous.snapshot, current)["reusable"]:
        return Measurement(current, previous.samples, previous.sum_squares), "reuse"
    manifest = json.loads(package.read_member("manifest.json").copy_bytes())
    asset, = [a for a in manifest["assets"] if a["purpose"] == "audioSource"]
    data = package.read_member(asset["path"]).copy_bytes()
    samples, total = pcm_stats(data)
    return Measurement(current, samples, total), "measure"


def pcm_stats(data):
    with wave.open(BytesIO(data), "rb") as stream:
        if stream.getsampwidth() != 2 or stream.getcomptype() != "NONE":
            raise ValueError("expected PCM16")
        samples = stream.getnframes() * stream.getnchannels()
        pcm = stream.readframes(stream.getnframes())
        if not samples or len(pcm) != samples * 2:
            raise ValueError("invalid PCM length")
    total = sum(x * x for x, in struct.iter_unpack("<h", pcm))
    return samples, total


def pack(members):
    """Build deterministic test ZIPs in memory. Never write back to source."""
    buffer = BytesIO()
    with ZipFile(buffer, "w") as out:
        for path, data in members.items():
            out.writestr(ZipInfo(path), data, compress_type=ZIP_STORED if path == "mimetype" else ZIP_DEFLATED)
    return buffer.getvalue()


def variant(source, change):
    """Trusted fixture builder only. Rebind the exact paths used by these three fixtures."""
    with ZipFile(BytesIO(source)) as archive:
        members = {p: archive.read(p) for p in archive.namelist()}
    if change == "repack":
        return pack(members)
    manifest = json.loads(members["manifest.json"])
    if change == "expression":
        expression = json.loads(members["expression.json"])
        expression["lanes"][0]["points"][0]["value"] = 0.375
        members["expression.json"] = encode(expression)
    else:
        dsp = json.loads(members["dsp.json"])
        if change == "gain":
            dsp["graphs"][0]["nodes"][0]["gain"] = 0.625
        elif change in ("audio", "coefficients"):
            role = "productionAsset" if change == "audio" else "dspResource"
            binding, = [b for b in manifest["bindings"] if b["resourceKind"] == role
                        and b["resourceId"] != "settings"]
            asset, = [a for a in manifest["assets"] if a["id"] == binding["assetId"]]
            path = asset["path"]
            payload = bytearray(members[path])
            payload[-2 if change == "audio" else 0] ^= 1
            members[path] = bytes(payload)
            asset["sha256"] = cr.digest(payload)
            owner = json.loads(members["production.json"]) if change == "audio" else dsp
            resources = owner["assets" if change == "audio" else "resources"]
            resource, = [r for r in resources if r["id"] == binding["resourceId"]]
            resource["sha256"] = asset["sha256"]
            if change == "audio":
                members["production.json"] = encode(owner)
                dsp["productionSha256"] = cr.digest(members["production.json"])
        else:
            raise ValueError("unknown experiment")
        members["dsp.json"] = encode(dsp)
    for doc in manifest["documents"]:
        doc["sha256"] = cr.digest(members[doc["path"]])
    members["manifest.json"] = encode(manifest)
    return pack(members)


def audit():
    results = []
    measurements = []
    for path, edition, changes in CASES:
        source = (cr.ROOT / path).read_bytes()
        before = capture(source, edition, "local-member-review/1")
        for change in ("repack", *changes):
            after = capture(variant(source, change), edition, before.analysis)
            check = compare(before, after)
            passed = (check["sameScope"] and check["sameScore"] and not check["sameArchive"]
                      and check["reusable"] == (change == "repack"))
            results.append(dict(file=path, edition=edition, change=change, original=before.archive,
                                candidate=after.archive, passed=passed, **check))
        if "audio" in changes:
            first, _ = measure(source, edition)
            repacked, reuse = measure(variant(source, "repack"), edition, first)
            modified = variant(source, "audio")
            refreshed, action = measure(modified, edition, repacked)
            independent, _ = measure(modified, edition)
            measurements.append(dict(file=path, samples=first.samples, before=first.sum_squares,
                                     after=refreshed.sum_squares, repack=reuse, changed=action,
                                     passed=reuse == "reuse" and action == "measure"
                                     and refreshed == independent and refreshed.samples == first.samples
                                     and refreshed.sum_squares != first.sum_squares))
    return dict(contract="local-route-dependencies/1", reviewOnly=True, results=results,
                measurements=measurements, passed=all(row["passed"] for row in results + measurements))


if __name__ == "__main__":
    report = audit()
    print(json.dumps(report, indent=2))
    raise SystemExit(0 if report["passed"] else 1)
