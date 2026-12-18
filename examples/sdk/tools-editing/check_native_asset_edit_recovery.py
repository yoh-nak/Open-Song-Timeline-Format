# SPDX-License-Identifier: MIT
"""Compare the relocated Package C consumer with the Tools reference host."""

from argparse import ArgumentParser
from copy import copy
from hashlib import sha256
import json
import os
from pathlib import Path
import platform
import re
import subprocess
import sys
import sysconfig
from tempfile import TemporaryDirectory
from zipfile import ZipFile, ZipInfo

from companion_edit_fixtures import (
    PACKAGE_NOTE_SELECTION, write_expression_package, write_required_preset_package, write_routing_package,
)
from host import SqliteProject, run, sdk


def read_bounded(path, limit):
    with path.open("rb") as stream:
        data = stream.read(limit + 1)
    if len(data) > limit:
        raise ValueError(f"Fixture file exceeds its byte limit: {path.name}")
    return data


def compare_native(consumer, project, files, opening, optional_ids=()):
    args = [value for identifier, file in files.items() for value in (identifier, file)]
    native = json.loads(subprocess.check_output(
        [consumer, project, "--external-assets", *args], cwd=consumer.parent, timeout=30,
    ))
    fields = ("code", "targetId", "pointer", "cause")
    findings = [{field: entry[field] for field in fields} for entry in opening["findings"]
                if entry["code"] != "unresolved-external-asset"]
    if (native["originalIdentity"] != opening["originalIdentity"]
            or native["findings"] != findings or native["unresolvedOptionalAssetIds"] != list(optional_ids)):
        raise ValueError("Native and Python findings or archive identities differ.")
    return findings


def compare_opening(consumer, project, files, opening, versions, optional_ids=(), *, no_preview_candidate=False):
    args = [value for identifier, file in files.items() for value in (identifier, file)]
    native = json.loads(subprocess.check_output(
        [consumer, project, "--check-overlap", "--opening", "--external-assets", *args],
        cwd=consumer.parent, timeout=30,
    ))
    if "retainedAudioCandidates" in native and native["retainedAudioCandidates"] != opening["retainedAudioCandidates"]:
        raise ValueError("Native and Python saved-audio candidates differ.")
    blocked = opening["operations"]["read"]["status"] == "blocked"
    pending = "blocked" if blocked else "requires-check"
    expected = dict.fromkeys(("read", "edit", "preview", "offlineRender", "realTime"), pending)
    expected.update(preserve="ready", readScore="ready")
    if no_preview_candidate:
        expected["preview"] = "blocked"
        if native["operations"]["preview"] != opening["operations"]["preview"] or (
            native["operations"]["preview"]["reason"] != "no-bound-retained-audio-candidate"
        ):
            raise ValueError(
                f"Expected no retained audio candidate: Package C {native['operations']['preview']}, "
                f"edition reader {opening['operations']['preview']}; Package C findings {native['findings']}."
            )
    if (native["version"] != 1 or native["packageAbiVersion"] != 1
            or native["originalIdentity"] != opening["originalIdentity"]
            or native["findings"] != opening["findings"]
            or native["declaredVersions"] != versions or opening["declaredVersions"] != versions
            or native["unresolvedOptionalAssetIds"] != list(optional_ids)
            or {name: value["status"] for name, value in native["operations"].items()} != expected):
        raise ValueError(f"Unexpected native opening assessment: {native}")
    return native


def check_score_overview(project, native, reports):
    with ZipFile(project) as source_zip:
        descriptor = json.loads(source_zip.read("manifest.json"))["score"]
        score = source_zip.read(descriptor["path"])
    fields = json.loads(score)
    expected = {"memberPath": descriptor["path"], "version": fields["version"], "title": fields["song"]["title"],
                "ppq": fields["ppq"], "identity": {"sha256": sha256(score).hexdigest(), "byteLength": len(score)}}
    if expected["identity"]["sha256"] != descriptor["sha256"] or fields["version"] != descriptor["version"]:
        raise ValueError("The fixture did not preserve its reviewed Score member.")
    for report in (native, *reports):
        if (report["operations"]["readScore"] != native["operations"]["readScore"]
                or report["scoreOverview"] != expected):
            raise ValueError("The readers disagreed about the verified Score in the reviewed archive.")


def check_damaged_zip(consumer, project, directory, reference_node):
    # Remove part of the end-of-central-directory record without changing the prefix.
    limits = sdk.OstfpLimits(1_000_000, 64, 1_000_000)
    original = read_bounded(project, limits.max_archive_bytes)[:-8]
    damaged = directory / "truncated-archive.ostfp"
    damaged.write_bytes(original)
    identity = {"byteLength": len(original), "sha256": sha256(original).hexdigest()}
    native = json.loads(subprocess.check_output(
        [consumer, damaged, "--check-overlap", "--opening", "--external-assets"],
        cwd=consumer.parent, timeout=30,
    ))
    # Compare the host-facing capture and rejection contract on the same input.
    reports = [native, sdk.preflight_edition_ostfp(original, limits)]
    if reference_node is not None:
        script = Path(__file__).resolve().parents[1] / "read-ostfp-preflight.mjs"
        reports.append(json.loads(subprocess.check_output([reference_node, script, damaged], timeout=30)))
    for report in reports:
        finding, = report["findings"]
        if (finding["code"] != "SDK.INVALID_PACKAGE_HEADER" or report["declaredVersions"] is not None
                or report["originalIdentity"] != identity or report["operations"]["preserve"]["status"] != "ready"
                or any(report["operations"][operation]["status"] != "blocked"
                       for operation in ("read", "edit", "preview", "offlineRender", "realTime"))):
            raise ValueError(f"The truncated archive was not preserved and blocked: {report}")
    legacy = subprocess.run([consumer, damaged, "--external-assets"], capture_output=True, text=True,
                            cwd=consumer.parent, timeout=30)
    if (native["operations"]["readScore"]["status"] != "blocked" or legacy.returncode != 1 or legacy.stdout
            or legacy.stderr.strip() != "SDK.INVALID_PACKAGE_HEADER"
            or read_bounded(damaged, limits.max_archive_bytes) != original):
        raise ValueError("Native score, legacy refusal or archive preservation changed for a truncated archive.")
    return native


def check_invalid_manifest_declarations(consumer, project, directory, reference_node):
    cases = {}
    limits = sdk.OstfpLimits(1_000_000, 64, 1_000_000)
    with ZipFile(project) as source:
        original_manifest = json.loads(source.read("manifest.json"))
        fixtures = {
            "malformedJson": (b"{", None),
            "missingPackageVersion": (json.dumps({**original_manifest, "packageVersion": None}).encode(),
                                      "/packageVersion"),
            "missingScoreVersion": (json.dumps({
                **original_manifest, "score": {**original_manifest["score"], "version": None},
            }).encode(), "/score/version"),
        }
        script = Path(__file__).resolve().parents[1] / "read-ostfp-preflight.mjs"
        for name, (manifest, pointer) in fixtures.items():
            damaged = directory / f"{name}.ostfp"
            with ZipFile(damaged, "x") as output:
                for member in source.infolist():
                    data = manifest if member.filename == "manifest.json" else source.read(member)
                    output.writestr(copy(member), data)
            original = read_bounded(damaged, limits.max_archive_bytes)
            identity = {"byteLength": len(original), "sha256": sha256(original).hexdigest()}
            native = json.loads(subprocess.check_output(
                [consumer, damaged, "--check-overlap", "--opening", "--external-assets"],
                cwd=consumer.parent, timeout=30,
            ))
            finding, = native["findings"]
            if (finding["code"] != "SDK.INVALID_MANIFEST" or finding["memberPath"] != "manifest.json"
                    or finding.get("pointer") != pointer or native["operations"]["readScore"]["status"] != "blocked"):
                raise ValueError(f"{name}: invalid native Manifest diagnostic.")
            reports = [native, sdk.preflight_edition_ostfp(original, limits)]
            if reference_node is not None:
                reports.append(json.loads(subprocess.check_output([reference_node, script, damaged], timeout=30)))
            for report in reports:
                if (report["declaredVersions"] is not None or report["originalIdentity"] != identity
                        or not report["findings"] or report["operations"]["preserve"]["status"] != "ready"
                        or any(report["operations"][operation]["status"] != "blocked"
                               for operation in ("read", "edit", "preview", "offlineRender", "realTime"))):
                    raise ValueError(f"{name}: an invalid Manifest did not preserve the archive and block operations.")
            legacy = subprocess.run([consumer, damaged, "--external-assets"], capture_output=True, text=True,
                                    cwd=consumer.parent, timeout=30)
            if (legacy.returncode != 1 or legacy.stdout or legacy.stderr.strip() != "SDK.INVALID_MANIFEST"
                    or read_bounded(damaged, limits.max_archive_bytes) != original):
                raise ValueError(f"{name}: legacy refusal or archive preservation changed.")
            cases[name] = native
    return cases


def check_unsupported_opening(consumer, project, directory, reference_node):
    cases = {}
    limits = sdk.OstfpLimits(1_000_000, 64, 1_000_000)
    with ZipFile(project) as source:
        manifest = json.loads(source.read("manifest.json"))
        fixtures = (
            ("package", {**manifest, "packageVersion": "99.0.0"}, "/packageVersion"),
            ("score", {**manifest, "score": {**manifest["score"], "version": "5.4.0"}}, "/score/version"),
        )
        script = Path(__file__).resolve().parents[1] / "read-ostfp-preflight.mjs"
        for name, declaration, pointer in fixtures:
            unsupported = directory / f"unsupported-{name}.ostfp"
            with ZipFile(unsupported, "x") as destination:
                for member in source.infolist():
                    data = json.dumps(declaration).encode("utf-8") if member.filename == "manifest.json" else source.read(member)
                    destination.writestr(copy(member), data)
            original = read_bounded(unsupported, limits.max_archive_bytes)
            identity = {"byteLength": len(original), "sha256": sha256(original).hexdigest()}
            versions = {"package": declaration["packageVersion"], "score": declaration["score"]["version"]}
            native = json.loads(subprocess.check_output(
                [consumer, unsupported, "--opening", "--external-assets"], cwd=consumer.parent, timeout=30,
            ))
            reports = [native, sdk.preflight_edition_ostfp(original, limits)]
            if reference_node is not None:
                reports.append(json.loads(subprocess.check_output([reference_node, script, unsupported], timeout=30)))
            for report in reports:
                if (report["declaredVersions"] != versions or report["originalIdentity"] != identity
                        or [row["code"] for row in report["findings"]] != ["SDK.UNSUPPORTED_FORMAT"]
                        or report["operations"]["preserve"]["status"] != "ready"
                        or any(value["status"] != "blocked" for key, value in report["operations"].items()
                               if key != "preserve")):
                    raise ValueError(f"{name}: unsupported edition did not preserve the archive and block operations.")
            expected_finding = {"code": "SDK.UNSUPPORTED_FORMAT", "memberPath": "manifest.json", "pointer": pointer}
            for report in reports:
                finding, = report["findings"]
                if ({key: value for key, value in finding.items() if key != "cause"} != expected_finding
                        or not finding.get("cause")
                        or report.get("scoreOverview") is not None
                        or report["operations"]["preserve"] != native["operations"]["preserve"]
                        or any(native["operations"].get(key) != value for key, value in report["operations"].items())):
                    raise ValueError(f"{name}: opening reports disagree on the unsupported version or operation.")
            if read_bounded(unsupported, limits.max_archive_bytes) != original:
                raise ValueError(f"{name}: opening did not preserve the original archive.")
            cases[name] = {**native, "verifiedRuntimes": ["C", "Python", "JavaScript"] if reference_node
                           else ["C", "Python"]}
    return cases


def check_invalid_score_opening(consumer, project, directory, preset):
    invalid_score = directory / "invalid-score.ostfp"
    renamed_score = "scores/invalid.ostf"
    with ZipFile(project) as source, ZipFile(invalid_score, "x") as destination:
        manifest = json.loads(source.read("manifest.json"))
        score_path = manifest["score"]["path"]
        score = json.loads(source.read(score_path))
        score["song"]["title"] = 42
        score_bytes = json.dumps(score).encode("utf-8")
        manifest["score"].update(path=renamed_score, sha256=sha256(score_bytes).hexdigest())
        for member in source.infolist():
            data = source.read(member)
            if member.filename == "manifest.json":
                data = json.dumps(manifest).encode("utf-8")
            elif member.filename == score_path:
                member.filename = renamed_score
                data = score_bytes
            destination.writestr(member, data)

    limits = sdk.OstfpLimits(2_000_000, 32, 2_000_000)
    original = read_bounded(invalid_score, limits.max_archive_bytes)
    opening = sdk.preflight_edition_ostfp(original, limits,
                                        external_assets={"required-preset": read_bounded(preset, 4096)})
    native = json.loads(subprocess.check_output(
        [consumer, invalid_score, "--check-overlap", "--opening", "--external-assets", "required-preset", preset],
        cwd=consumer.parent, timeout=30,
    ))
    expected = [("SDK.INVALID_STRUCTURE", renamed_score)]
    for result in (opening, native):
        findings = [(row["code"], row["memberPath"]) for row in result["findings"]]
        operations = result["operations"]
        if (findings != expected
                or result["originalIdentity"] != {"byteLength": len(original), "sha256": sha256(original).hexdigest()}
                or operations["preserve"]["status"] != "ready"
                or any(value["status"] != "blocked" for name, value in operations.items() if name != "preserve")):
            raise ValueError(f"Failed to diagnose and preserve the invalid Score: {result}")
    # A missing preset can coexist with a defective embedded Score. Both are reported.
    without_preset = json.loads(subprocess.check_output(
        [consumer, invalid_score, "--check-overlap", "--opening", "--external-assets"],
        cwd=consumer.parent, timeout=30,
    ))
    combined = [(row["code"], row["memberPath"], row.get("targetId")) for row in without_preset["findings"]]
    if any("scoreOverview" in report for report in (native, without_preset)):
        raise ValueError("An invalid Score was reported as a verified overview.")
    if (combined != [("SDK.UNRESOLVED_RESOURCE", "manifest.json", "required-preset"),
                     ("SDK.INVALID_STRUCTURE", renamed_score, None)]
            or without_preset["operations"]["readScore"]["status"] != "blocked"
            or without_preset["operations"]["preserve"]["status"] != "ready"
            or without_preset["originalIdentity"] != native["originalIdentity"]):
        raise ValueError(f"Expected a separately blocked Score overview: {without_preset}")
    if read_bounded(invalid_score, limits.max_archive_bytes) != original:
        raise ValueError("The invalid Score assessment changed the archive.")
    return native


def check_embedded_score_header_opening(consumer, project, directory, preset, reference_node):
    results = {}
    limits = sdk.OstfpLimits(2_000_000, 32, 2_000_000)
    path = "scores/embedded-header.ostf"
    script = Path(__file__).resolve().parents[1] / "read-ostfp-preflight.mjs"
    assets = {"required-preset": read_bounded(preset, 4096)}
    blocked = {"status": "blocked", "reason": "edition-unreadable"}
    operations = dict.fromkeys(("read", "readScore", "edit", "preview", "offlineRender", "realTime"), blocked)
    operations["preserve"] = {"status": "ready", "reason": "exact-original-bytes"}
    runtimes = ["C", "Python", "JavaScript"] if reference_node else ["C", "Python"]
    with ZipFile(project) as source:
        manifest = json.loads(source.read("manifest.json"))
        score_path = manifest["score"]["path"]
        score = json.loads(source.read(score_path))
        for name, key, value in (("legacyVersion", "version", "5.4.0"),
                                 ("unknownVersion", "version", "99.0.0"),
                                 ("wrongFormat", "format", "OSTF-Lite")):
            # The header is checked before body fields, even for a recognized legacy version.
            data = json.dumps({**score, key: value, "song": {**score["song"], "title": 42}}).encode("utf-8")
            declared = {**manifest, "score": {**manifest["score"], "path": path, "sha256": sha256(data).hexdigest()}}
            variant = directory / f"embedded-header-{name}.ostfp"
            with ZipFile(variant, "x") as destination:
                for original in source.infolist():
                    member = copy(original)
                    if original.filename == score_path:
                        member.filename = path
                        content = data
                    elif original.filename == "manifest.json":
                        content = json.dumps(declared).encode("utf-8")
                    else:
                        content = source.read(original)
                    destination.writestr(member, content)

            original = read_bounded(variant, limits.max_archive_bytes)
            digest = sha256(original).hexdigest()
            native = json.loads(subprocess.check_output([
                consumer, variant, "--opening", "--expected-archive-sha256", digest,
                "--external-assets", "required-preset", preset,
            ], cwd=consumer.parent, timeout=30))
            reports = [native, sdk.preflight_edition_ostfp(
                original, limits, external_assets=assets, include_score_overview=True, expected_archive_sha256=digest,
            )]
            if reference_node:
                reports.append(json.loads(subprocess.check_output([
                    reference_node, script, variant, "--score-overview", "--expected-archive-sha256", digest,
                    "--asset", f"required-preset={preset}",
                ], timeout=30)))
            finding = {"code": "SDK.UNSUPPORTED_FORMAT", "memberPath": path, "pointer": f"/{key}",
                       "cause": "Expected OSTF Core 6.0.0."}
            for runtime, report in zip(runtimes, reports, strict=True):
                if (report["findings"] != [finding] or report["operations"] != operations
                        or report["declaredVersions"] != {"package": "2.0.0", "score": "6.0.0"}
                        or report["originalIdentity"] != {"sha256": digest, "byteLength": len(original)}
                        or report.get("scoreOverview") is not None):
                    raise ValueError(f"{name}: incorrect embedded header report from {runtime}: {report}")
            if read_bounded(variant, limits.max_archive_bytes) != original:
                raise ValueError(f"{name}: opening changed the original archive.")
            results[name] = {**native, "verifiedRuntimes": runtimes}
    return results


def check_stale_member_opening(consumer, handoff, directory, limits, reference_node):
    project = handoff / "handoff.ostfp"
    cases = {}
    with ZipFile(project) as source:
        manifest = json.loads(source.read("manifest.json"))
        score_path = manifest["score"]["path"]
        companion_path = manifest["documents"][0]["path"]
        missing = {
            "missingScore": ("/score/path", manifest["score"], None),
            "missingCompanion": ("/documents/0/path", manifest["documents"][0], manifest["documents"][0]["id"]),
            "missingAsset": ("/assets/0/path", manifest["assets"][0], manifest["assets"][0]["id"]),
        }
        duplicate = "duplicateAssetDeclaration"
        for kind, member_path in (
            ("score", score_path),
            ("companion", companion_path),
            ("asset", manifest["assets"][0]["path"]),
            ("companionAndInvalidScore", companion_path),
            *((kind, declaration["path"]) for kind, (_, declaration, _) in missing.items()),
            (duplicate, companion_path),
        ):
            replacements = {}
            if kind == "companionAndInvalidScore":
                score = json.loads(source.read(score_path))
                score["song"]["title"] = 42
                score_bytes = json.dumps(score).encode("utf-8")
                score_declaration = {**manifest["score"], "sha256": sha256(score_bytes).hexdigest()}
                replacements = {score_path: score_bytes,
                                "manifest.json": json.dumps({**manifest, "score": score_declaration}).encode("utf-8")}
            if kind == duplicate:
                assets = [dict(manifest["assets"][0], path=companion_path), *manifest["assets"][1:]]
                replacements = {"manifest.json": json.dumps(dict(manifest, assets=assets)).encode("utf-8")}
            stale = directory / f"stale-{kind}.ostfp"
            with ZipFile(stale, "x") as destination:
                for member in source.infolist():
                    if kind in missing and member.filename == member_path:
                        continue
                    data = replacements[member.filename] if member.filename in replacements else source.read(member)
                    if kind != duplicate and member.filename == member_path:
                        data = bytes([data[0] ^ 1]) + data[1:]
                    destination.writestr(copy(member), data)
            original = read_bounded(stale, limits.max_archive_bytes)
            opening = sdk.preflight_edition_ostfp(original, limits)
            native = json.loads(subprocess.check_output(
                [consumer, stale, "--check-overlap", "--opening", "--external-assets"],
                cwd=consumer.parent, timeout=30,
            ))
            digest_fields = {
                "score": ("/score/sha256", None),
                "companion": ("/documents/0/sha256", manifest["documents"][0]["id"]),
                "asset": ("/assets/0/sha256", manifest["assets"][0]["id"]),
            }
            digest_field = digest_fields.get("companion" if kind == "companionAndInvalidScore" else kind)
            expected = []
            if digest_field is not None:
                manifest_pointer, target_id = digest_field
                expected = [{"code": "SDK.INVALID_MANIFEST", "memberPath": member_path,
                             "cause": "Member SHA-256 mismatch.", "manifestPointer": manifest_pointer,
                             **({"targetId": target_id} if target_id is not None else {})}]
            if kind in missing:
                pointer, _, target_id = missing[kind]
                expected = [{
                    "code": "SDK.INVALID_MANIFEST", "memberPath": "manifest.json", "pointer": pointer,
                    "cause": f"Declared member {json.dumps(member_path)} is absent from the ZIP.",
                    **({"targetId": target_id} if target_id is not None else {}),
                }]
            if kind == duplicate:
                expected = [{
                    "code": "SDK.INVALID_MANIFEST", "memberPath": "manifest.json", "pointer": "/assets/0/path",
                    "cause": f"Declared member {json.dumps(member_path)} is declared more than once.",
                    "targetId": manifest["assets"][0]["id"],
                }]
            results = [opening, native]
            if reference_node is not None and kind != "companionAndInvalidScore":
                script = Path(__file__).resolve().parents[1] / "read-ostfp-preflight.mjs"
                results.append(json.loads(subprocess.check_output([reference_node, script, stale], timeout=30)))
            for result in results:
                operations = result["operations"]
                findings = expected
                if kind == "companionAndInvalidScore":
                    if result is native:
                        findings = [*expected, {"code": "SDK.INVALID_STRUCTURE", "memberPath": score_path,
                                                 "cause": "The embedded Score failed the bounded native inspection."}]
                    else:
                        # The edition reader checks the Score before reaching the damaged companion.
                        findings = [{"code": "SDK.INVALID_STRUCTURE", "memberPath": score_path,
                                     "cause": "Expected song.title and integer ppq in [1, 960000]."}]
                if (result["findings"] != findings
                        or result["originalIdentity"] != {"byteLength": len(original), "sha256": sha256(original).hexdigest()}
                        or operations["preserve"]["status"] != "ready"
                        or any(value["status"] != "blocked" for name, value in operations.items()
                               if name not in ("preserve", "readScore"))):
                    raise ValueError(f"{kind}: failed to diagnose and preserve a package with a damaged member: {result}")
            reads_score = kind in ("companion", "asset", "missingCompanion", "missingAsset", duplicate)
            if native["operations"]["readScore"] != (
                {"status": "ready", "reason": "bounded-score-overview"} if reads_score else
                {"status": "blocked", "reason": "edition-unreadable"}
            ):
                raise ValueError(f"{kind}: the separate Score overview was not gated by its own checks.")
            legacy = subprocess.run([consumer, stale, "--external-assets"], capture_output=True, text=True,
                                    cwd=consumer.parent, timeout=30)
            if (legacy.returncode != 1 or legacy.stdout or legacy.stderr.strip() != "SDK.INVALID_MANIFEST"
                    or read_bounded(stale, limits.max_archive_bytes) != original):
                raise ValueError(f"{kind}: legacy refusal or input preservation changed.")
            cases[kind] = native
    return cases


def check_repaired_production_pin(consumer, damaged, original, repaired, preset, limits):
    with ZipFile(damaged) as source:
        manifest = json.loads(source.read("manifest.json"))
        declaration = next(row for row in manifest["documents"] if row["role"] == "dsp")
        production = next(row for row in manifest["documents"] if row["role"] == "productionSession")
        dsp_path = declaration["path"]
        production_hash = sha256(source.read(production["path"])).hexdigest()
        if production_hash != production["sha256"]:
            raise ValueError("Cannot rebind to an unverified Production member.")
        dsp = json.loads(source.read(dsp_path))
        dsp["productionSha256"] = production_hash
        updated = json.dumps(dsp).encode("utf-8")
        declaration["sha256"] = sha256(updated).hexdigest()
        with ZipFile(repaired, "x") as destination:
            for member in source.infolist():
                data = source.read(member)
                if member.filename == "manifest.json":
                    data = json.dumps(manifest).encode("utf-8")
                elif member.filename == dsp_path:
                    data = updated
                destination.writestr(copy(member), data)
        with ZipFile(repaired) as destination:
            if source.namelist() != destination.namelist() or any(
                source.read(path) != destination.read(path)
                for path in source.namelist() if path not in ("manifest.json", dsp_path)
            ):
                raise ValueError("The repair altered an unrelated member.")

    repaired_bytes = read_bounded(repaired, limits.max_archive_bytes)
    assets = {"optional-preset": preset}
    opening = sdk.preflight_edition_ostfp(repaired_bytes, limits, external_assets={
        name: read_bounded(file, 4096) for name, file in assets.items()
    })
    if (opening["operations"]["read"]["status"] != "ready" or opening["findings"]
            or opening["originalIdentity"]["sha256"] == sha256(original).hexdigest()
            or read_bounded(damaged, limits.max_archive_bytes) != original):
        raise ValueError("The repaired package did not reopen independently of the preserved original.")
    native = compare_opening(consumer, repaired, assets, opening, {"package": "2.0.0", "score": "6.0.0"})
    return {"preservedIdentity": {"sha256": sha256(original).hexdigest(), "byteLength": len(original)},
            "native": native, "editionRead": opening["operations"]["read"]}


def check_repaired_preview(handoff, repaired, preset, directory, limits):
    receipt = handoff / "report.json"
    receipt_bytes = read_bounded(receipt, 65_536)
    reviewed = json.loads(receipt_bytes)
    coverage = reviewed["subjects"]["coverage"]
    script = Path(__file__).resolve().parents[1] / "ostfp_handoff_preview.py"
    environment = dict(os.environ, PYTHONPATH=str(Path(sdk.__file__).resolve().parents[1]))

    def preview(project, review_file, review_bytes, destination):
        command = [sys.executable, "-B", script, project, review_file, destination,
                   "--receipt-sha256", sha256(review_bytes).hexdigest(), "--external-preset", preset,
                   "--channel", coverage["sourceChannelId"], "--start-tick", str(coverage["startTick"]),
                   "--duration-ticks", str(coverage["durationTicks"])]
        result = subprocess.run(command, capture_output=True, text=True, env=environment, timeout=30)
        return result.returncode, json.loads(result.stdout)

    reference = directory / "reference-reviewed.wav"
    initial_code, initial = preview(handoff / "handoff.ostfp", receipt, receipt_bytes, reference)
    if initial_code != 0 or initial["status"] != "retained-audio":
        raise ValueError(f"The original reviewed handoff did not export: {initial}")
    original_wave = read_bounded(reference, limits.max_expanded_bytes)

    repacked = directory / "repacked-reviewed.ostfp"
    with ZipFile(handoff / "handoff.ostfp") as source, ZipFile(repacked, "x") as destination:
        for member in source.infolist():
            relocated = copy(member)
            relocated.date_time = (2000, 1, 1, 0, 0, 0)
            destination.writestr(relocated, source.read(member))
    repacked_output = directory / "repacked-reviewed.wav"
    repacked_code, repacked_result = preview(repacked, receipt, receipt_bytes, repacked_output)
    if (repacked_code != 0 or repacked_result["status"] != "retained-audio"
            or repacked_result["archiveIdentity"] == initial["archiveIdentity"]
            or repacked_result["receiptSha256"] != initial["receiptSha256"]
            or read_bounded(repacked_output, limits.max_expanded_bytes) != original_wave):
        raise ValueError(f"Repacking unchanged subjects invalidated their review: {repacked_result}")

    destination = directory / "repaired-reviewed.wav"
    refused_code, refused = preview(repaired, receipt, receipt_bytes, destination)
    if (refused_code != 2 or refused["code"] != "HANDOFF_SUBJECT_MISMATCH"
            or refused["changedSubjects"] != ["dsp"] or destination.exists()):
        raise ValueError(f"The old review did not reject the changed DSP bytes: {refused}")

    # The fixture supplies explicit review of the one changed subject. The replay
    # still verifies the remaining reviewed identities and saved audio.
    with ZipFile(repaired) as source:
        manifest = json.loads(source.read("manifest.json"))
        dsp_path = next(row["path"] for row in manifest["documents"] if row["role"] == "dsp")
        dsp = source.read(dsp_path)
    reviewed["subjects"]["dsp"] = {"sha256": sha256(dsp).hexdigest(), "byteLength": len(dsp)}
    reviewed_bytes = json.dumps(reviewed).encode("utf-8")
    reviewed_path = directory / "reviewed-repaired.json"
    reviewed_path.write_bytes(reviewed_bytes)
    final_code, final = preview(repaired, reviewed_path, reviewed_bytes, destination)
    if (final_code != 0 or final["status"] != "retained-audio"
            or final["archiveIdentity"] != refused["archiveIdentity"]
            or final["wavSha256"] != sha256(original_wave).hexdigest()
            or read_bounded(destination, limits.max_expanded_bytes) != original_wave):
        raise ValueError(f"The explicit new review did not reproduce the retained WAV: {final}")
    return {"unchangedSubjectsRepacked": repacked_result, "oldReviewRefusal": refused, "reviewedReplay": final}


def check_production_opening(consumer, handoff, directory, limits, reference_node):
    cases = {}
    with ZipFile(handoff / "handoff.ostfp") as source:
        for label, role, pointer, value, cause in (
            ("wrongType", "productionSession", "/channels", 42, "Expected an array of objects."),
            ("empty", "productionSession", "/channels", [], "Draft Production requires at least one channel."),
            ("scalarChannel", "productionSession", "/channels/1", None, "Expected a channel object."),
            ("wrongScoreVersion", "productionSession", "/score/formatVersion", "5.4.0",
             "Companion Score pin version disagrees with actual Score."),
            ("wrongScoreDigest", "productionSession", "/score/sha256", "0" * 64,
             "Companion version or Score pin disagrees with actual Score."),
            ("dspWrongScoreVersion", "dsp", "/score/formatVersion", "5.4.0",
             "Companion Score pin version disagrees with actual Score."),
            ("dspWrongScoreDigest", "dsp", "/score/sha256", "0" * 64,
             "Companion version or Score pin disagrees with actual Score."),
            ("wrongScoreDocument", "productionSession", "/score/documentId", "another-song",
             "Companion Score identity disagrees with actual Score."),
            ("wrongScoreRevision", "dsp", "/score/revisionId", "stale-revision",
             "Companion Score identity disagrees with actual Score."),
            ("wrongProductionDigest", "dsp", "/productionSha256", "0" * 64,
             "Companion Production pin disagrees with actual Production bytes."),
            ("matchingScoreDocument", "dsp", "/score/documentId", None, None),
            ("matchingScoreRevision", "dsp", "/score/revisionId", None, None),
        ):
            manifest = json.loads(source.read("manifest.json"))
            declaration = next(row for row in manifest["documents"] if row["role"] == role)
            member_path = declaration["path"]
            companion = json.loads(source.read(member_path))
            fields = pointer.split("/")[1:]
            target = companion if len(fields) == 1 else companion[fields[0]]
            if cause is None:
                score_document = json.loads(source.read(manifest["score"]["path"]))["document"]
                value = score_document["id" if fields[-1] == "documentId" else "revisionId"]
            if isinstance(target, list):
                target[int(fields[-1])] = value
            else:
                target[fields[-1]] = value
            companion_bytes = json.dumps(companion).encode("utf-8")
            declaration["sha256"] = sha256(companion_bytes).hexdigest()
            damaged = directory / f"production-{label}.ostfp"
            with ZipFile(damaged, "x") as destination:
                for member in source.infolist():
                    data = source.read(member)
                    if member.filename == "manifest.json":
                        data = json.dumps(manifest).encode("utf-8")
                    elif member.filename == member_path:
                        data = companion_bytes
                    destination.writestr(copy(member), data)
            original = read_bounded(damaged, limits.max_archive_bytes)
            if cause is None:
                preset = handoff / "external-preset.bin"
                opening = sdk.preflight_edition_ostfp(original, limits, external_assets={
                    "optional-preset": read_bounded(preset, 4096),
                })
                if opening["findings"] or opening["operations"]["read"]["status"] != "ready":
                    raise ValueError(f"{label}: a matching Score identity blocked opening: {opening}")
                cases[label] = compare_opening(
                    consumer, damaged, {"optional-preset": preset}, opening, {"package": "2.0.0", "score": "6.0.0"},
                )
                continue
            opening = sdk.preflight_edition_ostfp(original, limits)
            native = json.loads(subprocess.check_output(
                [consumer, damaged, "--check-overlap", "--opening", "--external-assets"],
                cwd=consumer.parent, timeout=30,
            ))
            expected = [{"code": "SDK.INVALID_MANIFEST", "memberPath": member_path,
                         "pointer": pointer, "cause": cause}]
            if not pointer.startswith("/channels"):
                expected[0]["targetId"] = declaration["id"]
            results = [opening, native]
            if label == "scalarChannel" and reference_node is not None:
                script = Path(__file__).resolve().parents[1] / "read-ostfp-preflight.mjs"
                results.append(json.loads(subprocess.check_output([reference_node, script, damaged], timeout=30)))
            for result in results:
                operations = result["operations"]
                if (result["findings"] != expected
                        or result["declaredVersions"] != {"package": "2.0.0", "score": "6.0.0"}
                        or result["originalIdentity"] != {"byteLength": len(original), "sha256": sha256(original).hexdigest()}
                        or operations["preserve"]["status"] != "ready"
                        or any(value["status"] != "blocked" for name, value in operations.items()
                               if name not in ("preserve", "readScore"))):
                    raise ValueError(f"{label}: failed to diagnose the Production Session: {result}")
            if (native["operations"]["readScore"]["status"] != "ready"
                    or read_bounded(damaged, limits.max_archive_bytes) != original):
                raise ValueError(f"{label}: the independent Score overview or original archive changed.")
            cases[label] = native
            if label == "wrongProductionDigest":
                repaired = directory / "production-repaired.ostfp"
                preset = handoff / "external-preset.bin"
                cases["reopenedProductionReference"] = check_repaired_production_pin(
                    consumer, damaged, original, repaired, preset, limits,
                )
                cases["reopenedProductionReference"]["retainedReview"] = check_repaired_preview(
                    handoff, repaired, preset, directory, limits,
                )
    return cases


def check_expression_opening(consumer, handoff, directory, limits):
    migrated = directory / "expression-migrated.ostfp"
    write_expression_package(migrated)
    with ZipFile(handoff / "handoff.ostfp") as package:
        production = json.loads(package.read("production.json"))
    # The retained fixture's master is independent of its source tracks and devices.
    master = next(channel for channel in production["channels"] if channel["kind"] == "master")
    cases = {}
    with ZipFile(migrated) as source:
        for label, pointer, cause in (
            ("matching", None, None),
            ("stale", "/productionSha256", "Companion Production pin disagrees with actual Production bytes."),
            ("wrongScoreVersion", "/score/formatVersion", "Companion Score pin version disagrees with actual Score."),
            ("wrongScoreDigest", "/score/sha256", "Companion version or Score pin disagrees with actual Score."),
        ):
            manifest = json.loads(source.read("manifest.json"))
            expression = next(row for row in manifest["documents"] if row["role"] == "expression")
            member_path = expression["path"]
            production_bytes = json.dumps({
                "profile": production["profile"], "profileVersion": production["profileVersion"],
                "score": {"formatVersion": "6.0.0", "sha256": manifest["score"]["sha256"]},
                "channels": [master],
            }).encode("utf-8")
            digest = sha256(production_bytes).hexdigest()
            manifest["documents"].append({
                "id": "production", "role": "productionSession", "path": "production.json",
                "family": production["profile"], "version": production["profileVersion"],
                "sha256": digest, "required": True,
            })
            document = json.loads(source.read(member_path))
            document["productionSha256"] = digest if label != "stale" else "0" * 64
            if label == "wrongScoreVersion":
                document["score"]["formatVersion"] = "5.4.0"
            elif label == "wrongScoreDigest":
                document["score"]["sha256"] = "0" * 64
            expression_bytes = json.dumps(document).encode("utf-8")
            expression["sha256"] = sha256(expression_bytes).hexdigest()
            replacements = {"manifest.json": json.dumps(manifest).encode("utf-8"), member_path: expression_bytes}
            project = directory / f"expression-{label}.ostfp"
            with ZipFile(project, "x") as destination:
                for member in source.infolist():
                    data = replacements.get(member.filename)
                    destination.writestr(copy(member), source.read(member) if data is None else data)
                production_member = ZipInfo("production.json", (2000, 1, 1, 0, 0, 0))
                production_member.create_system = 0
                destination.writestr(production_member, production_bytes)
            original = read_bounded(project, limits.max_archive_bytes)
            opening = sdk.preflight_edition_ostfp(original, limits)
            native = json.loads(subprocess.check_output(
                [consumer, project, "--check-overlap", "--opening", "--external-assets"],
                cwd=consumer.parent, timeout=30,
            ))
            expected = [] if pointer is None else [{
                "code": "SDK.INVALID_MANIFEST", "memberPath": member_path, "targetId": expression["id"],
                "pointer": pointer, "cause": cause,
            }]
            identity = {"byteLength": len(original), "sha256": sha256(original).hexdigest()}
            for result in (opening, native):
                if (result["findings"] != expected or result["originalIdentity"] != identity
                        or result["operations"]["preserve"]["status"] != "ready"):
                    raise ValueError(f"{label}: unexpected Expression opening assessment: {result}")
            python_read = "ready" if label == "matching" else "blocked"
            native_read = "requires-check" if label == "matching" else "blocked"
            if (opening["operations"]["read"]["status"] != python_read
                    or native["operations"]["read"]["status"] != native_read
                    or native["operations"]["readScore"]["status"] != "ready"
                    or read_bounded(project, limits.max_archive_bytes) != original):
                raise ValueError(f"{label}: the bounded Score overview or archive preservation changed.")
            cases[label] = native
    return cases


def check_optional_opening(consumer, handoff, wrong, limits, reference_node):
    project = handoff / "handoff.ostfp"
    original = read_bounded(project, limits.max_archive_bytes)
    cases = {}
    digest = sha256(original).hexdigest()
    script = Path(__file__).resolve().parents[1] / "read-ostfp-preflight.mjs"
    versions = {"package": "2.0.0", "score": "6.0.0"}
    for label, preset, code, pointer, status in (
        ("missing", None, "unresolved-external-asset", "/externalAssets/0", "ready"),
        ("mismatched", wrong, "SDK.STALE_ARTIFACT", "/externalAssets/0/sha256", "blocked"),
        ("verified", handoff / "external-preset.bin", None, None, "ready"),
        ("withdrawn", None, "unresolved-external-asset", "/externalAssets/0", "ready"),
    ):
        files = {"optional-preset": preset} if preset is not None else {}
        supplied = {identifier: read_bounded(file, 4096) for identifier, file in files.items()}
        opening = sdk.preflight_edition_ostfp(original, limits, external_assets=supplied,
                                             expected_archive_sha256=digest, include_score_overview=True)
        expected = [(code, "optional-preset", "manifest.json", pointer)] if code else []
        findings = [(row["code"], row["targetId"], row["memberPath"], row["pointer"])
                    for row in opening["findings"]]
        if findings != expected or opening["operations"]["read"]["status"] != status:
            raise ValueError(f"{label}: unexpected optional asset diagnosis or readiness.")
        optional_ids = ("optional-preset",) if preset is None else ()
        compare_native(consumer, project, files, opening, optional_ids)
        native = compare_opening(consumer, project, files, opening, versions, optional_ids)
        if status == "ready" and native.get("retainedAudioCandidates") != opening["retainedAudioCandidates"]:
            raise ValueError(f"{label}: optional asset finding changed the retained audio candidates.")
        if status == "blocked" and "retainedAudioCandidates" in native:
            raise ValueError(f"{label}: refused opening exposed retained audio candidates.")
        peers = [opening]
        if reference_node is not None:
            args = [value for key, path in files.items() for value in ("--asset", f"{key}={path}")]
            peer = json.loads(subprocess.check_output(
                [reference_node, script, project, "--expected-archive-sha256", digest, "--score-overview", *args],
                timeout=30,
            ))
            for field in ("originalIdentity", "declaredVersions", "operations", "retainedAudioCandidates", "findings"):
                if peer[field] != opening[field]:
                    raise ValueError(f"{label}: JavaScript and Python optional recovery disagree about {field}.")
            peers.append(peer)
        check_score_overview(project, native, peers)
        cases[label] = {**native, "verifiedRuntimes": ["C", "Python", "JavaScript"] if reference_node is not None
                        else ["C", "Python"]}
    if cases["missing"] != cases["withdrawn"]:
        raise ValueError("Withdrawing the verified optional asset did not restore the original readiness.")
    if read_bounded(project, limits.max_archive_bytes) != original:
        raise ValueError("The optional asset assessment changed the original archive.")
    return cases


def check_external_authorization(consumer, source, preset, directory, limits, reference_node):
    preset_bytes = read_bounded(preset, 4096)
    versions = {"package": "2.0.0", "score": "6.0.0"}
    finding = {"code": "SDK.INVALID_MANIFEST", "targetId": "optional-preset",
               "memberPath": "manifest.json", "pointer": "/externalAssets/0/authorizationRequired",
               "cause": "External asset must require explicit host authorization."}
    cases = {}
    controls = (("falseFlag", False), ("missingFlag", None), ("numericFlag", 1),
                ("duplicateExternal", "optional-preset"), ("embeddedCollision", "package-source-audio"))
    invalid_digests = {"shortDigest": "f" * 63, "uppercaseDigest": "A" * 64, "numericDigest": 1}
    for label, value in (*controls, *invalid_digests.items()):
        project = directory / f"invalid-external-declaration-{label}.ostfp"
        expected = finding
        supplied = {"optional-preset": preset_bytes}
        with ZipFile(source) as original_zip, ZipFile(project, "w") as mutated_zip:
            manifest = json.loads(original_zip.read("manifest.json"))
            descriptor, = manifest["externalAssets"]
            if descriptor["id"] != "optional-preset" or descriptor["authorizationRequired"] is not True:
                raise ValueError("The source must declare the reviewed preset and require host authorization.")
            if label in invalid_digests:
                descriptor["sha256"] = value
                expected = dict(finding, pointer="/externalAssets/0/sha256",
                                cause="External asset SHA-256 must be 64 lowercase hexadecimal characters.")
            elif isinstance(value, str):
                manifest["externalAssets"].append(dict(descriptor, id=value))
                cause = ("External asset ID is declared more than once." if label == "duplicateExternal"
                         else "External asset ID conflicts with an embedded asset ID.")
                expected = dict(finding, targetId=value, pointer="/externalAssets/1/id", cause=cause)
                supplied[value] = preset_bytes
            elif value is None:
                del descriptor["authorizationRequired"]
            else:
                descriptor["authorizationRequired"] = value
            for member in original_zip.infolist():
                payload = json.dumps(manifest).encode() if member.filename == "manifest.json" else original_zip.read(member)
                mutated_zip.writestr(member, payload)

        original = read_bounded(project, limits.max_archive_bytes)
        digest = sha256(original).hexdigest()
        opening = sdk.preflight_edition_ostfp(original, limits, external_assets=supplied,
                                             expected_archive_sha256=digest, include_score_overview=True)
        native = compare_opening(consumer, project, dict.fromkeys(supplied, preset), opening, versions)
        if (opening["findings"] != [expected]
                or any(opening["operations"][key]["status"] != "blocked"
                       for key in ("read", "edit", "preview", "offlineRender", "realTime"))
                or "retainedAudioCandidates" in native):
            raise ValueError(f"{label}: unexpectedly accepted an invalid external asset declaration.")
        peers = [opening]
        if reference_node is not None:
            script = Path(__file__).resolve().parents[1] / "read-ostfp-preflight.mjs"
            selections = [part for identifier in supplied for part in ("--asset", f"{identifier}={preset}")]
            peer = json.loads(subprocess.check_output(
                [reference_node, script, project, "--expected-archive-sha256", digest, "--score-overview", *selections],
                timeout=30,
            ))
            for key in ("findings", "operations", "originalIdentity", "declaredVersions"):
                if peer[key] != opening[key]:
                    raise ValueError(f"{label}: JavaScript opening differs at {key}.")
            peers.append(peer)
        check_score_overview(project, native, peers)
        if read_bounded(project, limits.max_archive_bytes) != original:
            raise ValueError(f"{label}: opening changed the original archive.")
        native["verifiedRuntimes"] = ["C", "Python", "JavaScript"] if reference_node is not None else ["C", "Python"]
        cases[label] = native
    return cases


def check_mixed_external_recovery(consumer, source, preset, wrong, directory, limits, reference_node):
    def variant(label, repaired):
        project = directory / f"mixed-external-{label}.ostfp"
        with ZipFile(source) as original, ZipFile(project, "w") as output:
            manifest = json.loads(original.read("manifest.json"))
            optional, = manifest["externalAssets"]
            required = dict(optional, onMissing="fail")
            unpinned = dict(required, id="unpinned")
            if not repaired:
                del unpinned["sha256"]
            manifest["externalAssets"] = [
                dict(required, id="missing"), dict(required, id="bad-authorization", authorizationRequired=repaired),
                dict(required, id="stale"), unpinned, optional,
            ]
            for member in original.infolist():
                payload = json.dumps(manifest).encode() if member.filename == "manifest.json" else original.read(member)
                output.writestr(member, payload)
        return project

    broken, repaired = variant("broken", False), variant("repaired", True)
    script = Path(__file__).resolve().parents[1] / "read-ostfp-preflight.mjs"
    version = {"package": "2.0.0", "score": "6.0.0"}
    expected = [
        ("SDK.UNRESOLVED_RESOURCE", "missing", "/externalAssets/0"),
        ("SDK.INVALID_MANIFEST", "bad-authorization", "/externalAssets/1/authorizationRequired"),
        ("SDK.STALE_ARTIFACT", "stale", "/externalAssets/2/sha256"),
        ("SDK.UNRESOLVED_RESOURCE", "unpinned", "/externalAssets/3/sha256"),
        ("SDK.UNRESOLVED_RESOURCE", "unknown", "/externalAssets"),
    ]
    supplied = {"stale": wrong, "unpinned": preset, "bad-authorization": preset, "unknown": preset}
    replacement = dict.fromkeys(("missing", "bad-authorization", "stale", "unpinned", "optional-preset"), preset)
    outcomes = {}
    for label, project, files, expected_findings in (
        ("blocked", broken, supplied, expected), ("reopened", repaired, replacement, []),
    ):
        original = read_bounded(project, limits.max_archive_bytes)
        digest = sha256(original).hexdigest()
        assets = {identifier: read_bounded(file, 4096) for identifier, file in files.items()}
        opening = sdk.preflight_edition_ostfp(original, limits, external_assets=assets, include_score_overview=True,
                                             expected_archive_sha256=digest)
        findings = [(row["code"], row["targetId"], row["pointer"]) for row in opening["findings"]]
        if findings != expected_findings or opening["operations"]["read"]["status"] != ("blocked" if findings else "ready"):
            raise ValueError(f"{label}: mixed asset recovery did not produce the reviewed findings.")
        optional_ids = ("optional-preset",) if label == "blocked" else ()
        native = compare_opening(consumer, project, files, opening, version, optional_ids)
        reports = [opening]
        if reference_node is not None:
            arguments = [part for identifier, file in files.items() for part in ("--asset", f"{identifier}={file}")]
            peer = json.loads(subprocess.check_output(
                [reference_node, script, project, "--score-overview", "--expected-archive-sha256", digest, *arguments],
                timeout=30,
            ))
            for key in ("findings", "operations", "declaredVersions", "originalIdentity"):
                if peer[key] != opening[key]:
                    raise ValueError(f"{label}: JavaScript mixed asset recovery differs at {key}.")
            reports.append(peer)
        check_score_overview(project, native, reports)
        if read_bounded(project, limits.max_archive_bytes) != original:
            raise ValueError(f"{label}: checking multiple assets changed the original archive.")
        native["verifiedRuntimes"] = ["C", "Python", "JavaScript"] if reference_node is not None else ["C", "Python"]
        outcomes[label] = native

    stale = sdk.preflight_edition_ostfp(read_bounded(repaired, limits.max_archive_bytes), limits,
                                       expected_archive_sha256=outcomes["blocked"]["originalIdentity"]["sha256"])
    if ([row["pointer"] for row in stale["findings"]] != ["/originalIdentity/sha256"]
            or stale["findings"][0]["code"] != "SDK.STALE_ARTIFACT"
            or outcomes["blocked"]["scoreOverview"] != outcomes["reopened"]["scoreOverview"]):
        raise ValueError("Reviewing the updated archive did not preserve its Score or reject the stale pin.")
    outcomes["stale"] = stale["findings"][0]
    return outcomes


def check_source_audio_without_retained_render(consumer, handoff, directory, limits, reference_node):
    project = directory / "source-audio-without-render.ostfp"
    audio = read_bounded(handoff / "external-audio.wav", limits.max_expanded_bytes)
    write_routing_package(project, audio=audio)
    original = read_bounded(project, limits.max_archive_bytes)
    opening = sdk.preflight_edition_ostfp(original, limits)
    expected = {"status": "blocked", "reason": "no-bound-retained-audio-candidate"}
    if opening["operations"]["read"]["status"] != "ready" or opening["operations"]["preview"] != expected:
        raise ValueError("The bound source audio fixture must open without offering retained renderer output.")
    native = compare_opening(consumer, project, {}, opening, {"package": "2.0.0", "score": "6.0.0"},
                             no_preview_candidate=True)
    if reference_node is not None:
        script = Path(__file__).resolve().parents[1] / "read-ostfp-preflight.mjs"
        peer = json.loads(subprocess.check_output([reference_node, script, project], timeout=30))
        if (peer["originalIdentity"] != native["originalIdentity"]
                or peer["operations"]["read"]["status"] != "ready" or peer["operations"]["preview"] != expected):
            raise ValueError("JavaScript offered a retained render for a plain source audio region.")
    if read_bounded(project, limits.max_archive_bytes) != original:
        raise ValueError("Assessing source audio changed the original archive.")
    return native


def check_retained_preview(consumer, handoff, expected_report_sha256, directory, require_opening=False, reference_node=None):
    report_bytes = read_bounded(handoff / "report.json", 4_000_000)
    if sha256(report_bytes).hexdigest() != expected_report_sha256:
        raise ValueError("The handoff report differs from the reviewed digest.")
    review = json.loads(report_bytes)["requiredPresetPreview"]
    identity = review["archiveIdentity"]
    receipt_sha256 = review["receiptSha256"]
    coverage = review["coverage"]
    project = handoff / "required-preset.ostfp"
    receipt = handoff / "required-preset-report.json"
    limits = sdk.OstfpLimits(2_000_000, 32, 2_000_000)
    original = read_bounded(project, limits.max_archive_bytes)
    if sdk.ByteSequence.capture(original, limits.max_archive_bytes).identify().as_dict() != identity:
        raise ValueError("The archive differs from the reviewed handoff.")
    wrong = directory / "preview-wrong-preset.bin"
    wrong.write_bytes(b"wrong preset")
    destination = directory / "retained.wav"
    example = Path(__file__).resolve().parents[1] / "ostfp_handoff_preview.py"
    arguments = [receipt, destination, "--channel", coverage["sourceChannelId"],
                 "--start-tick", str(coverage["startTick"]), "--duration-ticks", str(coverage["durationTicks"]),
                 "--expected-archive-sha256", identity["sha256"]]
    environment = dict(os.environ, PYTHONPATH=str(Path(sdk.__file__).resolve().parents[1]))

    def preview(digest, preset, archive=project):
        preset_args = ["--external-preset", preset] if preset is not None else []
        result = subprocess.run([sys.executable, "-B", example, archive, *arguments, "--receipt-sha256", digest, *preset_args],
                                env=environment, capture_output=True, text=True, timeout=30)
        return result.returncode, json.loads(result.stdout)

    cases = {}
    stale_receipt = None
    for label, preset, code, pointer in (
        ("missing", None, "SDK.UNRESOLVED_RESOURCE", "/externalAssets/0"),
        ("mismatched", wrong, "SDK.STALE_ARTIFACT", "/externalAssets/0/sha256"),
        ("verified", handoff / "external-preset.bin", None, None),
    ):
        files = {"required-preset": preset} if preset is not None else {}
        supplied = {identifier: read_bounded(file, 4096) for identifier, file in files.items()}
        opening = sdk.preflight_edition_ostfp(original, limits, external_assets=supplied,
                                              include_score_overview=require_opening)
        if opening["originalIdentity"] != identity:
            raise ValueError("Python assessment no longer identifies the reviewed archive.")
        findings = compare_native(consumer, project, files, opening)
        operations = opening["operations"]
        exit_code, selected = preview(receipt_sha256, preset)
        if code is None:
            if (findings or operations["read"]["status"] != "ready"
                    or operations["preview"]["status"] != "requires-check"
                    or exit_code != 0 or selected["status"] != "retained-audio"):
                raise ValueError("Verified input did not produce the reviewed retained preview.")
            wave = read_bounded(destination, limits.max_expanded_bytes)
            if selected["archiveIdentity"] != identity or sha256(wave).hexdigest() != review["wavSha256"]:
                raise ValueError("The preview WAV or its archive identity differs from the handoff.")
            stale_exit, stale_receipt = preview("0" * 64, preset)
            if (stale_exit != 2 or stale_receipt["code"] != "HANDOFF_RECEIPT_MISMATCH"
                    or read_bounded(destination, limits.max_expanded_bytes) != wave):
                raise ValueError("A stale receipt did not preserve the existing preview.")
        elif (len(findings) != 1 or (findings[0]["code"], findings[0]["targetId"], findings[0]["pointer"])
              != (code, "required-preset", pointer)
              or operations["read"]["status"] != "blocked" or operations["preview"]["status"] != "blocked"
              or exit_code != 2 or selected["code"] != "HANDOFF_PREVIEW_BLOCKED"
              or selected["findings"] != opening["findings"] or destination.exists()):
            raise ValueError(f"{label}: expected the specified refusal and no preview file.")
        if (operations["preserve"]["status"] != "ready" or operations["realTime"]["status"] == "ready"
                or read_bounded(project, limits.max_archive_bytes) != original):
            raise ValueError(f"{label}: preservation or real-time assessment changed unexpectedly.")
        cases[label] = {"operations": operations, "findings": findings, "preview": selected}
        if require_opening:
            native_opening = compare_opening(
                consumer, project, files, opening, {"package": "2.0.0", "score": "6.0.0"},
            )
            if label == "verified" and native_opening.get("retainedAudioCandidates") != opening["retainedAudioCandidates"]:
                raise ValueError("Native opening did not identify the verified retained candidate.")
            score_reports = [opening]
            if reference_node is not None:
                script = example.with_name("read-ostfp-preflight.mjs")
                asset_args = ["--asset", f"required-preset={preset}"] if preset is not None else []
                peer = json.loads(subprocess.check_output(
                    [reference_node, script, project, "--expected-archive-sha256", identity["sha256"],
                     "--score-overview", *asset_args], timeout=30,
                ))
                if (peer["originalIdentity"] != identity or peer["findings"] != opening["findings"]
                        or peer["operations"] != operations
                        or peer["retainedAudioCandidates"] != opening["retainedAudioCandidates"]):
                    raise ValueError(f"{label}: JavaScript disagreed about external asset recovery.")
                score_reports.append(peer)
                cases[label]["javascriptScoreOverview"] = peer.get("scoreOverview")
            check_score_overview(project, native_opening, score_reports)
            cases[label]["nativeOpening"] = native_opening
            cases[label]["scoreOverview"] = opening["scoreOverview"]
    result = {"handoffReportSha256": expected_report_sha256, "originalIdentity": identity,
              "receiptSha256": receipt_sha256, "cases": cases, "staleReceiptRefusal": stale_receipt}
    # Reassess after authorization is withdrawn, leaving the previously exported WAV intact.
    revoked_opening = sdk.preflight_edition_ostfp(original, limits)
    compare_native(consumer, project, {}, revoked_opening)
    revoked_exit, revoked = preview(receipt_sha256, None)
    if (revoked_exit != 2 or revoked["code"] != "HANDOFF_PREVIEW_BLOCKED"
            or revoked["findings"] != revoked_opening["findings"] or revoked["archiveIdentity"] != identity
            or revoked_opening["operations"]["preview"]["status"] != "blocked"):
        raise ValueError("Removing the previously authorized preset did not block preview.")
    # Change only the ZIP container. All retained subject bytes still match the receipt.
    changed = directory / "preview-changed-container.ostfp"
    changed.write_bytes(original)
    with ZipFile(changed, "a") as archive:
        archive.comment = b"Changed after the host reviewed the archive."
    changed_bytes = read_bounded(changed, limits.max_archive_bytes)
    stale_exit, stale_archive = preview(receipt_sha256, directory / "never-read.bin", changed)
    if (stale_exit != 2 or stale_archive.get("code") != "SDK.STALE_ARTIFACT"
            or stale_archive.get("targetId") != "archive" or stale_archive.get("pointer") != "/originalIdentity/sha256"
            or stale_archive.get("archiveIdentity") != {"sha256": sha256(changed_bytes).hexdigest(),
                                                       "byteLength": len(changed_bytes)}):
        raise ValueError("A changed archive was not refused before reading the external preset.")
    if (read_bounded(destination, limits.max_expanded_bytes) != wave
            or read_bounded(project, limits.max_archive_bytes) != original
            or read_bounded(changed, limits.max_archive_bytes) != changed_bytes):
        raise ValueError("A refused preview changed the original archive or existing WAV.")
    result["postRecoveryRefusals"] = {"presetWithdrawn": revoked, "archiveChanged": stale_archive}
    if reference_node is not None:
        peer_output = directory / "retained-javascript.wav"
        script = example.with_name("check-ostfp-handoff.mjs")
        subprocess.check_output([reference_node, script, handoff, "--python-reader", sys.executable,
                                 "--export-required-preview", peer_output], env=environment, timeout=60)
        peer_wave = read_bounded(peer_output, limits.max_expanded_bytes)
        if peer_wave != wave or read_bounded(project, limits.max_archive_bytes) != original:
            raise ValueError("The JavaScript receiver did not reproduce the Python WAV from the original archive.")
        result["javascriptReopenedWave"] = {"byteLength": len(peer_wave), "sha256": sha256(peer_wave).hexdigest()}
    if require_opening:
        result["optionalPresetOpening"] = check_optional_opening(consumer, handoff, wrong, limits, reference_node)
        result["externalAuthorizationOpening"] = check_external_authorization(
            consumer, handoff / "handoff.ostfp", handoff / "external-preset.bin", directory, limits, reference_node,
        )
        result["mixedExternalRecovery"] = check_mixed_external_recovery(
            consumer, handoff / "handoff.ostfp", handoff / "external-preset.bin", wrong, directory, limits, reference_node,
        )
        result["sourceAudioWithoutRetainedRender"] = check_source_audio_without_retained_render(
            consumer, handoff, directory, limits, reference_node,
        )
        result["unpinnedRetainedRender"] = check_unpinned_retained_render(
            consumer, handoff, directory, limits, reference_node,
        )
        result["retainedRegionOpening"] = check_retained_render_regions(
            consumer, handoff, directory, limits, reference_node,
        )
        result["staleMemberOpening"] = check_stale_member_opening(consumer, handoff, directory, limits, reference_node)
        result["productionOpening"] = check_production_opening(consumer, handoff, directory, limits, reference_node)
        result["expressionOpening"] = check_expression_opening(consumer, handoff, directory, limits)
    return result


def check_portable_preset_recovery(consumer, handoff, directory, reference_node):
    """Compare the opening decisions for the same archived linear DSP replay."""
    name = "portable-linear-required-preset"
    project = handoff / f"{name}.ostfp"
    receipt = handoff / f"{name}-report.json"
    limits = sdk.OstfpLimits(2_000_000, 32, 2_000_000)
    original = read_bounded(project, limits.max_archive_bytes)
    identity = sdk.ByteSequence.capture(original, limits.max_archive_bytes).identify().as_dict()
    receipt_bytes = read_bounded(receipt, 65536)
    receipt_sha256 = sha256(receipt_bytes).hexdigest()
    coverage = json.loads(receipt_bytes)["subjects"]["coverage"]
    preset = handoff / "external-preset.bin"
    preset_bytes = read_bounded(preset, 4096)
    examples = Path(__file__).resolve().parents[1]
    source_wave = directory / "portable-before-withdrawal.wav"
    reopened_wave = directory / "portable-after-recovery.wav"
    review = ["--expected-archive-sha256", identity["sha256"]]
    arguments = [*review, "--receipt-sha256", receipt_sha256, "--check-portable-render",
                 "--channel", coverage["sourceChannelId"], "--start-tick", str(coverage["startTick"]),
                 "--duration-ticks", str(coverage["durationTicks"])]
    environment = dict(os.environ, PYTHONPATH=str(Path(sdk.__file__).resolve().parents[1]))
    results = {}
    for phase, authorized, destination in (("verified", True, source_wave), ("withdrawn", False, source_wave),
                                           ("restored", True, reopened_wave)):
        files = {"required-preset": preset} if authorized else {}
        assets = {"required-preset": preset_bytes} if authorized else {}
        opening = sdk.preflight_edition_ostfp(original, limits, external_assets=assets, include_score_overview=True)
        native = compare_opening(consumer, project, files, opening, {"package": "2.0.0", "score": "6.0.0"})
        selections = ["--asset", f"required-preset={preset}"] if authorized else []
        javascript = json.loads(subprocess.check_output(
            [reference_node, examples / "read-ostfp-preflight.mjs", project, *review, "--score-overview", *selections],
            timeout=30,
        ))
        check_score_overview(project, native, (opening, javascript))
        if any(javascript[key] != opening[key] for key in ("originalIdentity", "operations", "findings")):
            raise ValueError(f"{phase}: the script readers disagreed.")
        expected = "requires-check" if authorized else "blocked"
        if any(opening["operations"][operation]["status"] != expected
               for operation in ("edit", "preview", "offlineRender", "realTime")):
            raise ValueError(f"{phase}: the opening report offered an unexpected operation.")
        chosen = ["--external-preset", preset] if authorized else []
        preview = subprocess.run(
            [sys.executable, "-B", examples / "ostfp_handoff_preview.py", project, receipt, destination, *arguments, *chosen],
            env=environment, capture_output=True, check=False, timeout=30,
        )
        selected = json.loads(preview.stdout)
        if selected["archiveIdentity"] != identity or selected["receiptSha256"] != receipt_sha256:
            raise ValueError(f"{phase}: preview used a different archive or receipt.")
        if authorized:
            plan = selected["portableRender"]["preflight"]
            if (preview.returncode != 0 or selected["status"] != "retained-audio"
                    or plan["archiveIdentity"] != identity or plan["invocation"]["status"] != "ready"
                    or plan["invocation"]["operation"] != "offline-render"):
                raise ValueError(f"{phase}: the reviewed selection did not produce an offline render.")
        elif (preview.returncode != 2 or selected["code"] != "HANDOFF_PREVIEW_BLOCKED"
              or selected["findings"] != opening["findings"] or "portableRender" in selected):
            raise ValueError("Withdrawing the preset did not prevent offline processing.")
        wav = read_bounded(destination, limits.max_expanded_bytes)
        wave_identity = {"sha256": sha256(wav).hexdigest(), "byteLength": len(wav)}
        if authorized and selected["wavSha256"] != wave_identity["sha256"]:
            raise ValueError(f"{phase}: the WAV differs from the preview report.")
        results[phase] = {"nativeOpening": native, "scriptOperations": opening["operations"],
                          "preview": selected, "waveIdentity": wave_identity}
    if (results["verified"] != results["restored"]
            or results["verified"]["waveIdentity"] != results["withdrawn"]["waveIdentity"]
            or read_bounded(project, limits.max_archive_bytes) != original
            or read_bounded(receipt, 65536) != receipt_bytes):
        raise ValueError("Recovery changed the reviewed archive, receipt or WAV.")
    return results


def compare_host_input_refusal(consumer, project, identity, files, finding, reference_node=None):
    expected = {"status": "host-input-refused", "findings": [finding]}
    args = ["--expected-archive-sha256", identity]
    native_assets = [value for identifier, file in files for value in (identifier, file)]
    script_assets = [value for identifier, file in files for value in ("--asset", f"{identifier}={file}")]
    examples = Path(__file__).resolve().parents[1]
    commands = [
        [consumer, project, "--opening", *args, "--external-assets", *native_assets],
        [sys.executable, "-B", examples / "read-ostfp-preflight.py", project, "--score-overview", *args, *script_assets],
    ]
    if reference_node is not None:
        commands.append([reference_node, examples / "read-ostfp-preflight.mjs", project, "--score-overview", *args, *script_assets])
    score_overview = None
    for command in commands:
        # The relocated native program loads its adjacent DLL. Scripts inherit
        # the caller directory so relative Python or SDK roots keep their meaning.
        cwd = consumer.parent if command[0] == consumer else None
        result = subprocess.run(command, cwd=cwd, capture_output=True, timeout=30, check=False)
        refusal = json.loads(result.stdout)
        baseline = refusal.pop("assessmentWithoutSuppliedAssets", None)
        if result.returncode != 1 or result.stderr or refusal != expected:
            raise ValueError(f"Unexpected host refusal from {Path(command[0]).name}: "
                             f"{result.stdout[:500]!r} {result.stderr[:500]!r}")
        if finding["targetId"] == "archive":
            if baseline is not None:
                raise ValueError("The stale archive must not receive a recovery assessment.")
        else:
            asset_arguments = native_assets if command[0] == consumer else script_assets
            without_assets = command[:-len(asset_arguments)]
            initial = json.loads(subprocess.check_output(without_assets, cwd=cwd, timeout=30))
            if (baseline != initial or initial["operations"]["preserve"]["status"] != "ready"
                    or initial["originalIdentity"]["sha256"] != identity
                    or initial["operations"]["readScore"]["status"] != "ready"):
                raise ValueError(f"{Path(command[0]).name}: local refusal lost the initial archive assessment.")
            if score_overview is None:
                score_overview = initial["scoreOverview"]
            elif initial["scoreOverview"] != score_overview:
                raise ValueError(f"{Path(command[0]).name}: local refusal changed the verified Score overview.")
    return expected


def check_archive_freshness(consumer, project, preset, directory, reference_node=None):
    identity = sha256(project.read_bytes()).hexdigest()
    expected = ["--expected-archive-sha256", identity, "--external-assets"]
    unguarded = subprocess.check_output(
        [consumer, project, "--opening", "--external-assets", "required-preset", preset],
        cwd=consumer.parent, timeout=30,
    )
    guarded = subprocess.check_output(
        [consumer, project, "--opening", *expected, "required-preset", preset], cwd=consumer.parent, timeout=30,
    )
    if guarded != unguarded:
        raise ValueError("Checking a matching archive identity changed the native opening report.")

    stale = directory / "archive-changed-after-review.ostfp"
    stale.write_bytes(project.read_bytes())
    with ZipFile(stale, "a") as archive:
        archive.comment = b"Changed since the host selected the preset."
    stale_bytes = stale.read_bytes()
    nonexistent = directory / "must-not-be-opened.bin"
    report = compare_host_input_refusal(consumer, stale, identity, [("required-preset", nonexistent)],
                                        {"code": "SDK.STALE_ARTIFACT", "targetId": "archive",
                                         "pointer": "/originalIdentity/sha256",
                                         "cause": "The archive changed since the previous assessment."}, reference_node)
    local_file_refusals = {}
    for label, assets in (
        ("missingFirst", [("required-preset", nonexistent)]),
        ("missingSecond", [("required-preset", preset), ("required-audio", nonexistent)]),
    ):
        position = len(assets) - 1
        local_file_refusals[label] = compare_host_input_refusal(
            consumer, project, identity, assets,
            {"code": "SDK.UNRESOLVED_RESOURCE", "targetId": assets[position][0],
             "pointer": f"/suppliedAssets/{position}", "cause": "The host-supplied file could not be read."},
            reference_node,
        )
    oversized = directory / "asset-over-native-input-limit.bin"
    with oversized.open("xb") as stream:
        stream.truncate(64 * 1024 * 1024 + 1)
    try:
        local_file_refusals["overLimit"] = compare_host_input_refusal(
            consumer, project, identity, [("required-preset", preset), ("required-audio", oversized)],
            {"code": "SDK.RESOURCE_LIMIT", "targetId": "required-audio", "pointer": "/suppliedAssets/1",
             "cause": "The host-supplied files exceed the assessment limits."}, reference_node,
        )
    finally:
        oversized.unlink()
    if stale.read_bytes() != stale_bytes or sha256(project.read_bytes()).hexdigest() != identity:
        raise ValueError("The guard modified an input archive.")
    return report, local_file_refusals


def check(consumer, directory, require_opening=False, require_freshness=False, reference_node=None):
    project = directory / "working.ostfp"
    output = directory / "output"
    output.mkdir()
    preset = directory / "preset.bin"
    wrong = directory / "wrong.bin"
    preset.write_bytes(b"synthetic preset")
    wrong.write_bytes(b"wrong preset")
    write_required_preset_package(project, preset.read_bytes())
    original = project.read_bytes()
    identity = {"byteLength": len(original), "sha256": sha256(original).hexdigest()}
    selection = {**PACKAGE_NOTE_SELECTION, "mode": "preview-apply"}
    results = {}

    def unexpected_exchange(*args):
        raise ValueError("The Tools host contacted a Tool before dependency review.")

    for label, file, code, pointer in (
        ("missing", None, "SDK.UNRESOLVED_RESOURCE", "/externalAssets/0"),
        ("mismatched", wrong, "SDK.STALE_ARTIFACT", "/externalAssets/0/sha256"),
        ("verified", preset, None, None),
    ):
        assets = {} if file is None else {"required-preset": file}
        host = {}
        decision = run(project, selection, output, host, SqliteProject(output),
                       exchange=unexpected_exchange, expected_sha256=identity["sha256"], asset_paths=assets)
        opening = host["opening"]
        findings = compare_native(consumer, project, assets, opening)
        read_status = opening["operations"]["read"]["status"]
        if opening["originalIdentity"] != identity:
            raise ValueError(f"{label}: the assessment did not identify the reviewed archive.")
        if code is None:
            if (findings or read_status != "ready" or decision != "dependency-review-required"
                    or host["diagnostic"] != "TOOLS.PROJECT_DEPENDENCIES_REQUIRE_CHECK"
                    or not host["packageDependencies"]["packageReviewRequired"]):
                raise ValueError("Verified asset did not leave the expected package review.")
        elif (len(findings) != 1 or (findings[0]["code"], findings[0]["targetId"], findings[0]["pointer"])
              != (code, "required-preset", pointer) or read_status != "blocked"
              or decision != "asset-recovery-required"):
            raise ValueError(f"{label}: expected a blocking asset diagnostic.")
        if host["undoDepth"] != [0, 0, 0] or project.read_bytes() != original or any(output.iterdir()):
            raise ValueError(f"{label}: the source, Undo history or output was modified.")
        results[label] = {"findings": findings, "read": read_status, "edit": decision}
        if require_opening:
            results[label]["nativeOpening"] = compare_opening(
                consumer, project, assets, opening, {"package": "2.0.0", "score": "6.0.0"},
                no_preview_candidate=code is None,
            )
            if code is None and reference_node is not None:
                script = Path(__file__).resolve().parents[1] / "read-ostfp-preflight.mjs"
                peer = json.loads(subprocess.check_output(
                    [reference_node, script, project, "--expected-archive-sha256", identity["sha256"],
                     "--asset", f"required-preset={preset}"], timeout=30,
                ))
                if (peer["originalIdentity"] != identity
                        or peer["operations"]["preview"] != results[label]["nativeOpening"]["operations"]["preview"]):
                    raise ValueError("JavaScript disagreed about the absent retained preview candidate.")

    if require_freshness:
        results["archiveFreshness"], results["localAssetReadRefusals"] = check_archive_freshness(
            consumer, project, preset, directory, reference_node,
        )
    if require_opening:
        results["damagedZipOpening"] = check_damaged_zip(consumer, project, directory, reference_node)
        results["invalidManifestDeclarations"] = check_invalid_manifest_declarations(
            consumer, project, directory, reference_node,
        )
        unsupported = check_unsupported_opening(consumer, project, directory, reference_node)
        results["unsupportedOpening"] = unsupported["package"]
        results["incompatibleScoreOpening"] = unsupported["score"]
        results["invalidScoreOpening"] = check_invalid_score_opening(consumer, project, directory, preset)
        results["embeddedScoreHeaderOpening"] = check_embedded_score_header_opening(
            consumer, project, directory, preset, reference_node,
        )

    return {
        "platform": platform.system(), "architecture": platform.machine() or sysconfig.get_platform(),
        "sdkVersion": sdk.SDK_VERSION, "abiVersion": 1,
        "consumerSha256": sha256(consumer.read_bytes()).hexdigest(),
        "originalIdentity": identity, "cases": results,
    }


def check_unpinned_retained_render(consumer, handoff, directory, limits, reference_node):
    project = directory / "unpinned-retained-render.ostfp"
    preset = handoff / "external-preset.bin"
    with ZipFile(handoff / "required-preset.ostfp") as source, ZipFile(project, "x") as output:
        manifest = json.loads(source.read("manifest.json"))
        declarations = {row["role"]: row for row in manifest["documents"]}
        production = json.loads(source.read(declarations["productionSession"]["path"]))
        dsp = json.loads(source.read(declarations["dsp"]["path"]))
        # Keep a saved render declaration while detaching the device's live graph.
        device = next(row for row in production["devices"] if row["id"] == dsp["renderAlternatives"][0]["deviceId"])
        del device["portableDspGraphId"]
        del dsp["productionSha256"]
        replacements = {}
        for role, document in (("productionSession", production), ("dsp", dsp)):
            declaration = declarations[role]
            data = json.dumps(document).encode("utf-8")
            replacements[declaration["path"]] = data
            declaration["sha256"] = sha256(data).hexdigest()
            if "byteLength" in declaration:
                declaration["byteLength"] = len(data)
        replacements["manifest.json"] = json.dumps(manifest).encode("utf-8")
        for member in source.infolist():
            data = replacements.get(member.filename)
            output.writestr(copy(member), source.read(member) if data is None else data)
    dsp_declaration = declarations["dsp"]
    return compare_retained_render_refusal(
        consumer, project, preset, limits, reference_node, dsp_declaration["path"],
        "/productionSha256", dsp_declaration["id"],
    )


def check_retained_render_regions(consumer, handoff, directory, limits, reference_node):
    results = {}
    preset = handoff / "external-preset.bin"
    cases = (
        ("missingRegion", {"regionIds": ["missing-render-region"]}, "/regionIds/0",
         "Retained render references a missing Production audio Region."),
        ("differentAudio", {"regionIds": ["source-region"]}, "/regionIds/0",
         "Retained render Region refers to a different audio asset."),
        ("missingAudioAsset", {"audioAssetId": "absent-retained-asset", "regionIds": []}, "/audioAssetId",
         "Retained render audio asset is not declared in Production."),
        ("unboundAudioAsset", None, "/audioAssetId", "Retained render audio asset has no Manifest binding."),
        ("wrongAudioKind", {"audioAssetId": "native-state", "regionIds": []}, "/audioAssetId",
         "Retained render asset is not declared as an audio source."),
        ("missingDevice", {"deviceId": "absent-render-device"}, "/deviceId",
         "Retained render references a missing Production device."),
        ("missingGraph", {"graphId": "absent-render-graph"}, "/graphId",
         "Retained render references a missing Portable DSP graph."),
        ("missingSourceChannel", {"coverage": {"sourceChannelId": "absent-render-source",
                                              "startTick": 0, "durationTicks": 960}}, "/coverage/sourceChannelId",
         "Retained render references a missing Production source channel."),
        ("duplicateRegion", {"regionIds": ["retained-region", "retained-region"]}, "/regionIds/1",
         "Retained render lists the same Production audio Region more than once."),
        ("coverageOverflow", {"coverage": {"sourceChannelId": "source", "startTick": 9_007_199_254_740_990,
                                          "durationTicks": 2}}, "/coverage",
         "Retained render coverage exceeds the supported Tick range."),
        ("coverageMissingStart", {"coverage": {"sourceChannelId": "source", "durationTicks": 960}}, "/coverage",
         "Retained render coverage exceeds the supported Tick range."),
        ("coverageTextDuration", {"coverage": {"sourceChannelId": "source", "startTick": 0,
                                              "durationTicks": "960"}}, "/coverage",
         "Retained render coverage exceeds the supported Tick range."),
        ("coverageMissingObject", {}, "/coverage", "Expected a retained render coverage object."),
        ("coverageTextObject", {"coverage": "0-960"}, "/coverage", "Expected a retained render coverage object."),
        ("approximation", {"relationship": "approximation"}, "/relationship",
         "Retained render approximation requires separate review."),
        ("authorDeclaration", {"basis": "author-declaration"}, "/basis",
         "Retained render author declaration requires separate review."),
        ("noSavedRegion", {"regionIds": []}, None, None),
        ("mutedSavedRegion", {}, None, None),
        ("inactiveCompRender", {}, None, None),
        ("activeCompRender", {}, None, None),
        ("conflictingCompMembership", {}, None, None),
        ("compRegionWrongChannel", {}, None, None),
        ("compRegionWrongMute", {}, None, None),
        ("missingCompRegion", {}, None, None),
        ("missingActiveComp", {}, None, None),
        ("invalidTakeGroupChannel", {}, None, None),
        ("invalidRetainedRegionMute", {}, None, None),
        ("missingRetainedRegionMute", {}, None, None),
    )
    membership_findings = {
        "compRegionWrongChannel": (
            "conflicting-region", "/comps/0/outputAudioRegionIds/0", "retained-region",
            "Saved Take or Comp Region belongs to a different channel.",
        ),
        "compRegionWrongMute": (
            "conflicting-region", None, "retained-region",
            "Saved Region mute flag disagrees with Take or Comp selection.",
        ),
        "conflictingCompMembership": (
            "conflicting-region", "/comps/0/outputAudioRegionIds/0", "retained-region",
            "Production audio Region belongs to more than one saved Take or Comp entry.",
        ),
        "missingCompRegion": (
            "missing-region", "/comps/0/outputAudioRegionIds/1", "missing-comp-region",
            "Saved Take or Comp refers to a missing Production audio Region.",
        ),
        "missingActiveComp": (
            "missing-active-comp", "/activeCompId", "render-take-group",
            "Saved active Comp is missing from the audio Take Group.",
        ),
        "invalidTakeGroupChannel": (
            "invalid-take-group-channel", "/channelId", "render-take-group",
            "Saved audio Take Group requires a Track or Audio Track channel.",
        ),
    }
    for name in ("invalidRetainedRegionMute", "missingRetainedRegionMute"):
        membership_findings[name] = (
            "SDK.INVALID_MANIFEST", None, "retained-region",
            "Saved audio Region requires a boolean mute flag.",
        )
    malformed_alternatives = {
        "objectAlternativeList": ({}, "/renderAlternatives", "Expected a retained render alternatives array."),
        "textAlternativeRow": (["audio"], "/renderAlternatives/0", "Expected a retained render alternative object."),
        "nullAfterValidAlternative": (None, "/renderAlternatives/1", "Expected a retained render alternative object."),
    }
    cases += tuple((name, {}, None, None) for name in malformed_alternatives)
    for name, updates, pointer_suffix, cause in cases:
        project = directory / f"retained-render-{name}.ostfp"
        with ZipFile(handoff / "required-preset.ostfp") as source, ZipFile(project, "x") as output:
            manifest = json.loads(source.read("manifest.json"))
            declaration = next(row for row in manifest["documents"] if row["role"] == "dsp")
            dsp = json.loads(source.read(declaration["path"]))
            alternative, = dsp["renderAlternatives"]
            replacements = {}
            if name in membership_findings or name in ("mutedSavedRegion", "inactiveCompRender", "activeCompRender"):
                production, = (row for row in manifest["documents"] if row["role"] == "productionSession")
                document = json.loads(source.read(production["path"]))
                if document.get("audioTakeGroups"):
                    raise ValueError("The muted fixture requires an ordinary Production audio Region.")
                region, = (row for row in document["audioRegions"] if row["id"] in alternative["regionIds"])
                if region["mute"] is not False:
                    raise ValueError("The original saved Region must start unmuted.")
                region["mute"] = name != "activeCompRender"
                if name != "mutedSavedRegion":
                    take_region = {**region, "id": "retained-take-region", "mute": True}
                    document["audioRegions"].append(take_region)
                    clock = {key: region[key] for key in ("startTick", "durationTicks")}
                    document["audioTakeGroups"] = [{
                        "id": "render-take-group", "channelId": region["channelId"], **clock,
                        "takes": [{"id": "take", "kind": "take", "audioRegionIds": [take_region["id"]]}],
                        "activeCompId": "comp" if name == "activeCompRender" else None,
                        "comps": [{
                            "id": "comp", "outputMode": "regions", "outputAudioRegionIds": [region["id"]],
                            "compRegions": [{"id": "comp-segment", "kind": "source", **clock,
                                             "takeId": "take", "audioRegionId": take_region["id"]}],
                        }],
                    }]
                if name in membership_findings:
                    group, = document["audioTakeGroups"]
                    if name == "conflictingCompMembership":
                        group["takes"][0]["audioRegionIds"].append(region["id"])
                    elif name == "compRegionWrongChannel":
                        region["channelId"] = next(row["id"] for row in document["channels"]
                                                   if row["kind"] in ("track", "audioTrack")
                                                   and row["id"] != group["channelId"])
                    elif name == "compRegionWrongMute":
                        region["mute"] = False
                    elif name == "missingCompRegion":
                        group["comps"][0]["outputAudioRegionIds"].append("missing-comp-region")
                    elif name == "missingActiveComp":
                        group["activeCompId"] = "absent-comp"
                    elif name == "invalidTakeGroupChannel":
                        group["channelId"] = "absent-channel"
                    elif name == "invalidRetainedRegionMute":
                        region["mute"] = "false"
                    elif name == "missingRetainedRegionMute":
                        del region["mute"]
                payload = json.dumps(document).encode("utf-8")
                replacements[production["path"]] = payload
                production["sha256"] = dsp["productionSha256"] = sha256(payload).hexdigest()
                if "byteLength" in production:
                    production["byteLength"] = len(payload)
            if updates is None:
                production, = (row["path"] for row in manifest["documents"] if row["role"] == "productionSession")
                bindings = manifest["bindings"]
                manifest["bindings"] = [row for row in bindings
                                        if (row["documentPath"], row["resourceKind"], row["resourceId"])
                                        != (production, "productionAsset", alternative["audioAssetId"])]
                if len(manifest["bindings"]) != len(bindings) - 1:
                    raise ValueError("Expected one binding for the fixture's retained audio asset.")
            else:
                alternative.update(updates)
                if name == "coverageMissingObject":
                    del alternative["coverage"]
                if name in malformed_alternatives:
                    value, _, _ = malformed_alternatives[name]
                    dsp["renderAlternatives"] = [alternative, None] if value is None else value
                data = json.dumps(dsp).encode("utf-8")
                declaration["sha256"] = sha256(data).hexdigest()
                if "byteLength" in declaration:
                    declaration["byteLength"] = len(data)
                replacements[declaration["path"]] = data
            replacements["manifest.json"] = json.dumps(manifest).encode("utf-8")
            for member in source.infolist():
                payload = replacements.get(member.filename)
                output.writestr(copy(member), source.read(member) if payload is None else payload)
        if name in malformed_alternatives:
            _, pointer, cause = malformed_alternatives[name]
            results[name] = compare_retained_render_refusal(
                consumer, project, preset, limits, reference_node, declaration["path"],
                pointer, declaration["id"], native_cause=cause, code="SDK.INVALID_MANIFEST",
            )
            continue
        if pointer_suffix is None:
            original = read_bounded(project, limits.max_archive_bytes)
            files = {"required-preset": preset}
            if name in membership_findings:
                native = json.loads(subprocess.check_output(
                    [consumer, project, "--check-overlap", "--opening", "--external-assets", "required-preset", preset],
                    cwd=consumer.parent, timeout=30,
                ))
                code, pointer, target, cause = membership_findings[name]
                location = (f"/audioRegions/{document['audioRegions'].index(region)}/mute"
                            if pointer is None else "/audioTakeGroups/0" + pointer)
                expected_finding = {"code": code, "memberPath": production["path"],
                                    "pointer": location, "targetId": target, "cause": cause}
                if (native["findings"] != [expected_finding] or "retainedAudioCandidates" in native
                        or native["operations"]["preserve"]["status"] != "ready"
                        or read_bounded(project, limits.max_archive_bytes) != original):
                    raise ValueError("Ambiguous Take Group membership must leave native candidate identities unresolved.")
                if name in ("invalidRetainedRegionMute", "missingRetainedRegionMute"):
                    opening = sdk.preflight_edition_ostfp(
                        original, limits, external_assets={"required-preset": preset.read_bytes()})
                    peers = [opening]
                    if reference_node is not None:
                        script = Path(__file__).resolve().parents[1] / "read-ostfp-preflight.mjs"
                        peers.append(json.loads(subprocess.check_output(
                            [reference_node, script, project, "--expected-archive-sha256", native["originalIdentity"]["sha256"],
                             "--asset", f"required-preset={preset}"], timeout=30,
                        )))
                    blocked = {"status": "blocked", "reason": "edition-unreadable"}
                    for peer in (native, *peers):
                        if (peer["findings"] != [expected_finding] or peer["originalIdentity"] != native["originalIdentity"]
                                or any(peer["operations"][op] != blocked
                                       for op in ("read", "edit", "preview", "offlineRender", "realTime"))
                                or peer["operations"]["preserve"] != native["operations"]["preserve"]):
                            raise ValueError(f"The edition opening disagreed about the invalid Region mute flag in {name}.")
                    native["verifiedRuntimes"] = ["C", "Python", "JavaScript"] if reference_node is not None else ["C", "Python"]
                results[name] = native
                continue
            opening = sdk.preflight_edition_ostfp(original, limits, external_assets={"required-preset": preset.read_bytes()})
            active = name == "activeCompRender"
            native = compare_opening(consumer, project, files, opening, {"package": "2.0.0", "score": "6.0.0"},
                                     no_preview_candidate=not active)
            if (opening["findings"] or opening["operations"]["read"]["status"] != "ready"
                    or opening["operations"]["preview"] != native["operations"]["preview"]):
                raise ValueError(f"Unexpected edition opening assessment for {name}.")
            expected_regions = ["retained-region"] if active else []
            candidates = native.get("retainedAudioCandidates")
            if (candidates != opening["retainedAudioCandidates"]
                    or [candidate["savedRegionIds"] for candidate in candidates or []] != [expected_regions]):
                raise ValueError(f"Native opening disagreed about saved Region identities for {name}.")
            if reference_node is not None:
                script = Path(__file__).resolve().parents[1] / "read-ostfp-preflight.mjs"
                peer = json.loads(subprocess.check_output(
                    [reference_node, script, project, "--expected-archive-sha256", native["originalIdentity"]["sha256"],
                     "--asset", f"required-preset={preset}"], timeout=30,
                ))
                if (peer["findings"] or peer["originalIdentity"] != native["originalIdentity"]
                        or peer["operations"]["read"]["status"] != "ready"
                        or peer["operations"]["preview"] != native["operations"]["preview"]
                        or peer["retainedAudioCandidates"] != opening["retainedAudioCandidates"]):
                    raise ValueError(f"JavaScript disagreed about the preview candidate for {name}.")
            if project.read_bytes() != original:
                raise ValueError("Assessing placement changed the source archive.")
            results[name] = native
        else:
            results[name] = compare_retained_render_refusal(
                consumer, project, preset, limits, reference_node, declaration["path"],
                "/renderAlternatives/0" + pointer_suffix, alternative["id"], native_cause=cause,
                code="SDK.INVALID_MANIFEST" if name in ("coverageMissingObject", "coverageTextObject")
                else "SDK.UNRESOLVED_RESOURCE",
            )
    return results


def compare_retained_render_refusal(
    consumer, project, preset, limits, reference_node, member_path, pointer, target, *, native_cause=None,
    code="SDK.UNRESOLVED_RESOURCE",
):
    original = read_bounded(project, limits.max_archive_bytes)
    identity = {"byteLength": len(original), "sha256": sha256(original).hexdigest()}
    opening = sdk.preflight_edition_ostfp(original, limits, external_assets={"required-preset": preset.read_bytes()},
                                          include_score_overview=True)
    native = json.loads(subprocess.check_output(
        [consumer, project, "--check-overlap", "--opening", "--external-assets", "required-preset", preset],
        cwd=consumer.parent, timeout=30,
    ))
    expected = {"code": code, "cause": "Draft retained-render association requires separate review."}
    expected_native = dict(expected, memberPath=member_path, pointer=pointer, targetId=target)
    if native_cause is not None:
        expected_native["cause"] = native_cause
    if native["findings"] != [expected_native]:
        raise ValueError("Package C did not identify the invalid retained render association.")
    rejected = [opening]
    if reference_node is not None:
        script = Path(__file__).resolve().parents[1] / "read-ostfp-preflight.mjs"
        rejected.append(json.loads(subprocess.check_output(
            [reference_node, script, project, "--expected-archive-sha256", identity["sha256"],
             "--asset", f"required-preset={preset}", "--score-overview"], timeout=30,
        )))
    if native["operations"]["readScore"]["status"] != "ready":
        raise ValueError("Package C did not preserve access to the verified Score.")
    check_score_overview(project, native, rejected)
    for report in [*rejected, native]:
        if (report["findings"] != [expected_native]
                or report["originalIdentity"] != identity
                or report["operations"]["preserve"]["status"] != "ready"
                or any(report["operations"][op]["status"] != "blocked"
                       for op in ("read", "edit", "preview", "offlineRender", "realTime"))):
            raise ValueError("The readers disagreed about the retained render association.")
    if read_bounded(project, limits.max_archive_bytes) != original:
        raise ValueError("Assessing the retained render changed the source archive.")
    return native


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("consumer", type=Path, help="Path to the installed Package C consumer executable.")
    parser.add_argument("--retained-handoff", type=Path, help="Directory of the exported OSTFP handoff fixture.")
    parser.add_argument("--handoff-report-sha256", help="Reviewed SHA-256 of the handoff fixture's report.json.")
    parser.add_argument("--portable-preset-recovery", action="store_true",
                        help="Reassess a linear DSP replay after withdrawal and restoration of its preset.")
    parser.add_argument("--require-opening", action="store_true", help="Check the additive native opening API.")
    parser.add_argument("--require-freshness", action="store_true", help="Check the archive-identity guard and host file refusals.")
    parser.add_argument("--reference-node", help="Also compare against the JavaScript reference host.")
    args = parser.parse_args()
    if args.reference_node and not args.require_freshness:
        parser.error("--reference-node requires --require-freshness.")
    if bool(args.retained_handoff) != bool(args.handoff_report_sha256) or (
        args.handoff_report_sha256 is not None and not re.fullmatch("[0-9a-f]{64}", args.handoff_report_sha256)
    ):
        parser.error("Supply --retained-handoff and its lowercase --handoff-report-sha256 together.")
    if args.portable_preset_recovery and not (args.retained_handoff and args.require_opening and args.reference_node):
        parser.error("--portable-preset-recovery requires the retained fixture and both opening readers.")
    consumer = args.consumer.resolve(strict=True)
    with TemporaryDirectory() as workspace:
        directory = Path(workspace)
        report = check(consumer, directory, args.require_opening, args.require_freshness, args.reference_node)
        if args.retained_handoff is not None:
            report["cases"]["retainedPreview"] = check_retained_preview(
                consumer, args.retained_handoff.resolve(strict=True), args.handoff_report_sha256,
                directory, args.require_opening, args.reference_node,
            )
        if args.portable_preset_recovery:
            report["cases"]["portablePresetRecovery"] = check_portable_preset_recovery(
                consumer, args.retained_handoff.resolve(strict=True), directory, args.reference_node,
            )
        print(json.dumps(report, indent=2))
