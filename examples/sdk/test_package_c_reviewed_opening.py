# SPDX-License-Identifier: MIT
"""Exercise the reviewed opening ABI with the existing OSTFP recovery fixture."""

from argparse import ArgumentParser
from base64 import b64encode
from copy import copy
import ctypes as c
from hashlib import sha256
from io import BytesIO
import json
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile, ZipInfo

from ostf_sdk import OstfpLimits, preflight_edition_ostfp


class Limits(c.Structure):
    _fields_ = [
        (name, c.c_uint64) for name in (
            "archive", "expanded", "members", "manifest", "member", "supplied", "supplied_count",
        )
    ]


class Asset(c.Structure):
    _fields_ = [("id", c.c_char_p), ("id_size", c.c_uint64), ("bytes", c.c_void_p), ("size", c.c_uint64)]


def with_opaque_companion(archive, role, required, *, family="org.example.layout", data=None, binding=None):
    output = BytesIO()
    path = "supplements/consumer-layout.json"
    if data is None:
        data = b'{"layout":"third-party layout information"}'
    with ZipFile(BytesIO(archive)) as incoming, ZipFile(output, "w") as outgoing:
        manifest = json.loads(incoming.read("manifest.json"))
        pointer = f"/documents/{len(manifest['documents'])}/required"
        manifest["documents"].append({
            "id": "test-layout", "path": path, "role": role, "family": family,
            "version": "1.0.0", "sha256": sha256(data).hexdigest(), "required": required,
        })
        if binding is not None:
            manifest["bindings"].append({"documentPath": path, **binding})
        for entry in incoming.infolist():
            payload = json.dumps(manifest).encode() if entry.filename == "manifest.json" else incoming.read(entry)
            outgoing.writestr(copy(entry), payload)
        # Archive identity is compared across runners. Do not inherit the host clock or ZIP creator OS.
        companion = ZipInfo(path)
        companion.create_system = 3
        companion.external_attr = 0o100644 << 16
        outgoing.writestr(companion, data)
    return output.getvalue(), {
        "code": "opaque-required-document", "cause": "A required companion has no semantic reader.",
        "memberPath": path, "manifestPointer": pointer, "targetId": "test-layout",
    }



def with_shared_resource_id(archive, *, bind_dsp, dsp_metadata=None, binding_override=None, duplicate_binding=False):
    """Keep the same resource ID in distinct local document namespaces."""
    output = BytesIO()
    with ZipFile(BytesIO(archive)) as incoming, ZipFile(output, "w") as outgoing:
        manifest = json.loads(incoming.read("manifest.json"))
        score_descriptor = manifest["score"]
        documents = {row["role"]: row for row in manifest["documents"]}
        production_descriptor = documents["productionSession"]
        dsp_descriptor = documents["dsp"]
        state = next(asset for asset in manifest["assets"] if asset["id"] == "packaged-native-state")
        resource = {"id": "shared-state", "kind": "other", "uri": "state/shared.bin",
                    "sha256": state["sha256"], "byteLength": state["sizeBytes"], "mediaType": state["mediaType"]}

        score = json.loads(incoming.read(score_descriptor["path"]))
        score["resources"].append({key: resource[key] for key in ("id", "kind", "uri", "sha256")})
        score_bytes = json.dumps(score).encode()
        score_descriptor["sha256"] = sha256(score_bytes).hexdigest()
        score_pin = {"formatVersion": score_descriptor["version"], "sha256": score_descriptor["sha256"]}
        production = json.loads(incoming.read(production_descriptor["path"]))
        production["score"].update(score_pin)
        production_bytes = json.dumps(production).encode()
        production_descriptor["sha256"] = sha256(production_bytes).hexdigest()
        dsp = json.loads(incoming.read(dsp_descriptor["path"]))
        dsp["score"].update(score_pin)
        dsp["productionSha256"] = production_descriptor["sha256"]
        dsp["resources"].append({**resource, **(dsp_metadata or {})})
        dsp_bytes = json.dumps(dsp).encode()
        dsp_descriptor["sha256"] = sha256(dsp_bytes).hexdigest()
        expression_path = "expression.json"
        expression = {"profile": "OSTF-Musical-Expression", "profileVersion": "1.1.0", "id": "expression-test",
                      "score": score_pin, "resources": [resource], "vocabularies": [], "lanes": []}
        expression_bytes = json.dumps(expression).encode()
        manifest["documents"].append({
            "id": "expression-test", "role": "expression", "path": expression_path,
            "family": expression["profile"], "version": expression["profileVersion"],
            "sha256": sha256(expression_bytes).hexdigest(), "required": False,
        })
        if bind_dsp:
            binding = {"documentPath": dsp_descriptor["path"], "resourceKind": "dspResource",
                       "resourceId": resource["id"], "assetId": state["id"], **(binding_override or {})}
            manifest["bindings"].append(binding)
            if duplicate_binding:
                manifest["bindings"].append(binding)
        changed = {"manifest.json": json.dumps(manifest).encode(), score_descriptor["path"]: score_bytes,
                   production_descriptor["path"]: production_bytes, dsp_descriptor["path"]: dsp_bytes}
        for entry in incoming.infolist():
            outgoing.writestr(copy(entry), changed[entry.filename] if entry.filename in changed
                              else incoming.read(entry))
        entry = ZipInfo(expression_path)
        entry.create_system = 3
        entry.external_attr = 0o100644 << 16
        outgoing.writestr(entry, expression_bytes)
    return output.getvalue()


def check_playback_recovery(archive, receipt, preset, wrong_preset, native):
    from retained_playback_host import PlaybackRefused, RetainedPlaybackHost, receiver

    assets = {"required-preset": preset}
    pin = sha256(receipt).hexdigest()
    inventory = {"format": receiver.inventory_contract.INVENTORY_FORMAT,
                 "rendererKind": "clap", "rendererIds": []}
    with TemporaryDirectory() as scratch:
        database = Path(scratch) / "playback.sqlite"
        host = RetainedPlaybackHost(database)
        host.open(archive)

        def apply(indent=None):
            scan = json.dumps(inventory, indent=indent).encode()
            approval = host.review(receipt, pin, scan, assets=assets)
            return host.apply(approval, receipt, pin, scan, assets=assets)

        apply()
        applied = apply(indent=2)
        wav = host.copy_playback(applied)

        def compare(revision):
            reopened = RetainedPlaybackHost(database)
            checkpoint = database.read_bytes()
            for case, supplied in (("missing", {}), ("mismatch", {"required-preset": wrong_preset})):
                try:
                    reopened.recheck_external_assets(revision, supplied)
                except PlaybackRefused as exc:
                    report = exc.report
                else:
                    raise AssertionError(f"The checkpoint accepted a {case} preset.")
                assert report["code"] == "HANDOFF_PREVIEW_BLOCKED", report
                assert report["previewAssessment"] == native[case]["operations"]["preview"], report
                for key in ("code", "targetId", "manifestPointer", "memberPath", "pointer"):
                    assert [row.get(key) for row in report["findings"]] == [
                        row.get(key) for row in native[case]["findings"]
                    ], (case, key, report)
            recovered = reopened.recheck_external_assets(revision, assets)
            assert recovered["archiveIdentity"] == native["recovered"]["originalIdentity"]
            assert recovered["previewAssessment"] == native["recovered"]["operations"]["preview"]
            assert recovered["verifiedExternalAssets"] == native["recovered"]["verifiedExternalAssets"]
            assert reopened.copy_playback(revision) == wav
            assert database.read_bytes() == checkpoint

        compare(applied)
        compare(host.undo(applied))
        return {"stages": ["reopen", "reopen-after-undo"], "wavSha256": sha256(wav).hexdigest()}


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("library", type=Path)
    parser.add_argument("archive", type=Path)
    parser.add_argument("preset", type=Path)
    parser.add_argument("--javascript-sdk", type=Path, default=Path("sdk/typescript/dist/index.js"))
    parser.add_argument("--playback-receipt", type=Path, help="Also replay a saved retained playback review.")
    parser.add_argument("--required-assets-project", type=Path)
    parser.add_argument("--required-audio", type=Path)
    args = parser.parse_args()
    if (args.required_assets_project is None) != (args.required_audio is None):
        parser.error("Pass --required-assets-project and --required-audio together.")
    if not __debug__:
        parser.error("Run this acceptance replay without Python optimization.")
    lib = c.CDLL(str(args.library.resolve()))
    prefix = [c.c_void_p, c.c_uint64, c.POINTER(Asset), c.c_uint64, c.POINTER(Limits)]
    outputs = [c.c_void_p, c.c_uint64, c.POINTER(c.c_uint64)]
    reviewed = lib.ostf_package_preflight_reviewed_opening_v1
    reviewed.argtypes = [*prefix, c.c_char_p, c.c_uint64, *outputs]
    reviewed.restype = c.c_int32
    unpinned = lib.ostf_package_preflight_opening_v1
    unpinned.argtypes = [*prefix, *outputs]
    unpinned.restype = c.c_int32
    strict_assets = lib.ostf_package_preflight_external_assets_v1
    strict_assets.argtypes = [*prefix, *outputs]
    strict_assets.restype = c.c_int32

    archive = args.archive.read_bytes()
    preset = args.preset.read_bytes()
    pin = sha256(archive).hexdigest().encode("ascii")
    limit = Limits(2_000_000, 2_000_000, 32, 65536, 2_000_000, 65536, 32)
    source = c.create_string_buffer(archive)
    preset_buffer = c.create_string_buffer(preset)
    asset_id = b"required-preset"
    verified = Asset(asset_id, len(asset_id), c.addressof(preset_buffer), len(preset))
    original = (source, len(archive), c.byref(verified), 1, c.byref(limit))

    def read(function, inputs):
        size = c.c_uint64()
        assert function(*inputs, None, 0, c.byref(size)) == 1
        out = c.create_string_buffer(size.value)
        assert function(*inputs, out, size.value, c.byref(size)) == 0
        return json.loads(out.raw)

    expected = read(unpinned, original)
    matched = read(reviewed, (*original, pin, len(pin)))
    assert matched == expected
    assert matched["operations"]["readScore"]["status"] == "ready"
    # Freeze only the public fields. Future additive keys can be ignored by clients.
    handoffs = {
        "read": "edition-companion-validation-required",
        "edit": "edit-scope-and-dependencies-required",
        "preview": "retained-audio-subjects-and-decoder-required",
        "offlineRender": "render-invocation-and-resources-required",
        "realTime": "runtime-abi-and-host-evidence-required",
    }
    for operation, reason in handoffs.items():
        row = matched["operations"][operation]
        assert (row["status"], row["reason"]) == ("requires-check", reason)
    candidate, = matched["retainedAudioCandidates"]
    required = {
        "id": "retained-alternative", "deviceId": "fx", "graphId": "portable-alternative",
        "assetId": "retained-audio", "assetStatus": "bound", "savedRegionIds": ["retained-region"],
        "relationship": "unassessed", "issues": [],
    }
    assert {key: candidate[key] for key in required} == required
    with ZipFile(BytesIO(archive)) as project:
        manifest = json.loads(project.read("manifest.json"))
    index = next(index for index, row in enumerate(manifest["externalAssets"]) if row["id"] == "required-preset")
    verified_recovery = [{"id": "required-preset", "pointer": f"/externalAssets/{index}",
                          "identity": {"byteLength": len(preset), "sha256": sha256(preset).hexdigest()}}]
    assert matched["verifiedExternalAssets"] == verified_recovery

    # These bytes are neither the reviewed archive nor a valid ZIP. The asset ID
    # has an invalid character that would fail if asset contents were inspected.
    replacement = b"replaced archive"
    invalid_id = Asset(b"?", 1, c.addressof(preset_buffer), len(preset))
    stale = read(reviewed, (replacement, len(replacement), c.byref(invalid_id), 1, c.byref(limit), pin, len(pin)))
    assert stale["originalIdentity"] == {"sha256": sha256(replacement).hexdigest(), "byteLength": len(replacement)}
    assert stale["declaredVersions"] is None and not stale.get("scoreOverview")
    assert stale["findings"] == [{"code": "SDK.STALE_ARTIFACT", "targetId": "archive",
                                 "pointer": "/originalIdentity/sha256",
                                 "cause": "The archive changed since the previous assessment."}]
    assert stale["operations"]["preserve"]["status"] == "ready"
    assert all(operation == {"status": "blocked", "reason": "archive-review-required"}
               for name, operation in stale["operations"].items() if name != "preserve")

    wrong_preset = bytes([preset[0] ^ 1]) + preset[1:]
    wrong_preset_buffer = c.create_string_buffer(wrong_preset)
    wrong_asset = Asset(asset_id, len(asset_id), c.addressof(wrong_preset_buffer), len(wrong_preset))
    native = {
        "recovered": matched,
        "missing": read(reviewed, (source, len(archive), None, 0, c.byref(limit), pin, len(pin))),
        "mismatch": read(reviewed, (source, len(archive), c.byref(wrong_asset), 1, c.byref(limit), pin, len(pin))),
        "stale": stale,
        "damaged": read(unpinned, (replacement, len(replacement), None, 0, c.byref(limit))),
    }
    for case in ("missing", "mismatch", "stale", "damaged"):
        assert "verifiedExternalAssets" not in native[case], case
        assert "retainedAudioCandidates" not in native[case], case
        assert all(native[case]["operations"][operation]["status"] == "blocked"
                   for operation in handoffs), case
    script_limits = OstfpLimits(max_archive_bytes=limit.archive, max_expanded_bytes=limit.expanded,
                                max_members=limit.members)
    options = {"include_score_overview": True, "expected_archive_sha256": pin.decode("ascii")}
    python = {
        "recovered": preflight_edition_ostfp(archive, script_limits,
                                            external_assets={"required-preset": preset}, **options),
        "missing": preflight_edition_ostfp(archive, script_limits, **options),
        "mismatch": preflight_edition_ostfp(archive, script_limits,
                                           external_assets={"required-preset": wrong_preset}, **options),
        "stale": preflight_edition_ostfp(replacement, script_limits, external_assets={"?": preset}, **options),
        "damaged": preflight_edition_ostfp(replacement, script_limits, include_score_overview=True),
    }
    embedded = {}
    cases = (
        ("score", "score", ("sha256",)),
        ("documents", "documents", ("sha256",)),
        ("assets", "assets", ("sha256",)),
        ("asset-size", "assets", ("sizeBytes",)),
        ("asset-size-and-digest", "assets", ("sizeBytes", "sha256")),
    )
    for name, kind, fields in cases:
        output = BytesIO()
        with ZipFile(BytesIO(archive)) as incoming, ZipFile(output, "w") as outgoing:
            manifest = json.loads(incoming.read("manifest.json"))
            descriptor = manifest[kind] if kind == "score" else manifest[kind][0]
            if "sizeBytes" in fields:
                descriptor["sizeBytes"] += 1
            if "sha256" in fields:
                descriptor["sha256"] = "0" * 64
            for entry in incoming.infolist():
                payload = json.dumps(manifest).encode() if entry.filename == "manifest.json" else incoming.read(entry)
                outgoing.writestr(copy(entry), payload)
        changed = output.getvalue()
        changed_pin = sha256(changed).hexdigest()
        native_report = read(reviewed, (changed, len(changed), c.byref(verified), 1, c.byref(limit),
                                        changed_pin.encode("ascii"), 64))
        script_report = preflight_edition_ostfp(changed, script_limits, external_assets={"required-preset": preset},
                                                include_score_overview=True, expected_archive_sha256=changed_pin)
        field = fields[0]
        pointer = "/score/sha256" if kind == "score" else f"/{kind}/0/{field}"
        cause = "Member byte length mismatch." if field == "sizeBytes" else "Member SHA-256 mismatch."
        expected_finding = {"code": "SDK.INVALID_MANIFEST", "cause": cause,
                            "memberPath": descriptor["path"], "manifestPointer": pointer}
        if kind != "score":
            expected_finding["targetId"] = descriptor["id"]
        for report in (native_report, script_report):
            assert report["findings"] == [expected_finding], (kind, report["findings"])
            assert report["originalIdentity"] == {"sha256": changed_pin, "byteLength": len(changed)}
            assert report["operations"]["preserve"]["status"] == "ready"
            assert report["operations"]["read"]["status"] == "blocked"
            assert (report["operations"]["readScore"]["status"] == "ready") == (kind != "score")
        embedded[name] = (changed, changed_pin, native_report, script_report)

    opaque = {}
    for role in ("supplement", "metadata"):
        for required in (False, True):
            case = f"{role}-{'required' if required else 'optional'}"
            changed, finding = with_opaque_companion(archive, role, required)
            changed_pin = sha256(changed).hexdigest()
            native_report = read(reviewed, (changed, len(changed), c.byref(verified), 1, c.byref(limit),
                                            changed_pin.encode("ascii"), 64))
            script_report = preflight_edition_ostfp(changed, script_limits, external_assets={"required-preset": preset},
                                                    include_score_overview=True, expected_archive_sha256=changed_pin)
            for report in (native_report, script_report):
                assert report["findings"] == ([finding] if required else []), (case, report["findings"])
                assert report["scoreOverview"] == matched["scoreOverview"]
                assert report["originalIdentity"] == {"sha256": changed_pin, "byteLength": len(changed)}
                assert report["operations"]["preserve"] == matched["operations"]["preserve"]
                for operation in ("edit", "preview", "offlineRender", "realTime"):
                    reason = "required-companion-semantics-required" if required else matched["operations"][operation]["reason"]
                    assert report["operations"][operation] == {"status": "requires-check", "reason": reason}
            assert native_report["operations"]["read"] == matched["operations"]["read"]
            assert script_report["operations"]["read"] == python["recovered"]["operations"]["read"]
            opaque[case] = (changed, changed_pin, native_report, script_report)

    multi = {}
    extra_inputs = []
    if args.required_assets_project is not None:
        multi_archive = args.required_assets_project.read_bytes()
        audio = args.required_audio.read_bytes()
        multi_pin = sha256(multi_archive).hexdigest()
        extra_inputs = [str(args.required_assets_project.resolve()), str(args.required_audio.resolve()), multi_pin]
        for name, supplied in (
            ("missingBoth", {}),
            ("presetOnly", {"required-preset": preset}),
            ("audioOnly", {"required-audio": audio}),
            ("wrongAudio", {"required-preset": preset, "required-audio": preset}),
            ("recovered", {"required-audio": audio, "required-preset": preset}),
        ):
            # Keep the asset buffers alive until both ABI calls have returned.
            snapshots = [(key.encode("ascii"), c.create_string_buffer(blob), len(blob))
                         for key, blob in supplied.items()]
            rows = (Asset * len(snapshots))(*(
                Asset(key, len(key), c.addressof(buffer), count) for key, buffer, count in snapshots
            ))
            native_report = read(reviewed, (multi_archive, len(multi_archive), rows, len(rows), c.byref(limit),
                                            multi_pin.encode("ascii"), 64))
            script_report = preflight_edition_ostfp(
                multi_archive, script_limits, external_assets=supplied,
                include_score_overview=True, expected_archive_sha256=multi_pin,
            )
            multi[name] = (native_report, script_report)

    shared_ids = {}
    for bind_dsp in (False, True):
        case = "dsp-bound" if bind_dsp else "all-unbound"
        changed = with_shared_resource_id(archive, bind_dsp=bind_dsp)
        changed_pin = sha256(changed).hexdigest()
        native_report = read(reviewed, (changed, len(changed), c.byref(verified), 1, c.byref(limit),
                                        changed_pin.encode("ascii"), 64))
        script_report = preflight_edition_ostfp(changed, script_limits, external_assets={"required-preset": preset},
                                                include_score_overview=True, expected_archive_sha256=changed_pin)
        paths = ["score.ostf", "expression.json"] if bind_dsp else ["score.ostf", "dsp.json", "expression.json"]
        expected_findings = [{"code": "unbound-resource", "cause": "The document resource has no local package binding.",
                              "memberPath": path, "targetId": "shared-state"} for path in paths]
        for report in (native_report, script_report):
            assert report["findings"] == expected_findings, (case, report)
            assert report["verifiedExternalAssets"] == verified_recovery
            assert report["operations"]["preserve"]["status"] == "ready"
        shared_ids[case] = (changed, changed_pin, native_report, script_report)

    mismatched_bindings = {}
    with ZipFile(BytesIO(archive)) as packaged:
        binding_index = len(json.loads(packaged.read("manifest.json"))["bindings"])
    expected_binding_finding = {
        "code": "SDK.INVALID_MANIFEST", "cause": "Binding resource disagrees with the packaged asset.",
        "memberPath": "manifest.json", "pointer": f"/bindings/{binding_index}", "targetId": "shared-state",
    }
    invalid_bindings = {
        f"binding-{field}": (with_shared_resource_id(archive, bind_dsp=True, dsp_metadata={field: bad_value}),
                            expected_binding_finding)
        for field, bad_value in (("sha256", "0" * 64), ("mediaType", "application/json"), ("byteLength", 13))
    }
    invalid_bindings["binding-resource-kind"] = (
        with_shared_resource_id(archive, bind_dsp=True, binding_override={"resourceKind": "expressionResource"}),
        {**expected_binding_finding, "cause": "Binding resource kind disagrees with the document registry."},
    )
    for case, override, cause in (
        ("binding-asset-missing", {"assetId": "missing-asset"}, "Binding asset ID is not declared."),
        ("binding-document-missing", {"documentPath": "absent.json"}, "Binding document has no declared resource registry."),
    ):
        invalid_bindings[case] = (
            with_shared_resource_id(archive, bind_dsp=True, binding_override=override),
            {**expected_binding_finding, "cause": cause},
        )
    invalid_bindings["binding-duplicate"] = (
        with_shared_resource_id(archive, bind_dsp=True, duplicate_binding=True),
        {**expected_binding_finding, "pointer": f"/bindings/{binding_index + 1}",
         "cause": "Binding resource is declared more than once for this document and kind."},
    )
    opaque_binding = {"resourceKind": "coreResource", "resourceId": "test-layout-media",
                      "assetId": "packaged-native-state"}
    opaque_registry_like_data = b'{"resources":[{"id":"test-layout-media","kind":"other","uri":"state/shared.bin"}]}'
    for role in ("supplement", "metadata"):
        for required in (False, True):
            case = f"binding-{role}-{'required' if required else 'optional'}"
            changed, _ = with_opaque_companion(archive, role, required, binding=opaque_binding,
                                               data=opaque_registry_like_data)
            invalid_bindings[case] = (
                changed,
                {**expected_binding_finding, "targetId": "test-layout-media",
                 "cause": "Binding document has no declared resource registry."},
            )
    for case, (changed, expected_finding) in invalid_bindings.items():
        changed_pin = sha256(changed).hexdigest()
        native_report = read(reviewed, (changed, len(changed), c.byref(verified), 1, c.byref(limit),
                                        changed_pin.encode("ascii"), 64))
        script_report = preflight_edition_ostfp(changed, script_limits, external_assets={"required-preset": preset},
                                                include_score_overview=True, expected_archive_sha256=changed_pin)
        for report in (native_report, script_report):
            assert report["findings"] == [expected_finding], (case, report["findings"])
            assert report["originalIdentity"] == {"sha256": changed_pin, "byteLength": len(changed)}
            assert report["operations"]["preserve"]["status"] == "ready"
            assert report["operations"]["readScore"]["status"] == "ready"
            assert all(report["operations"][op]["status"] == "blocked"
                       for op in ("read", "edit", "preview", "offlineRender", "realTime"))
        if case in ("binding-asset-missing", "binding-document-missing", "binding-duplicate"):
            guard = c.create_string_buffer(b"guard")
            initial = guard.raw
            size = c.c_uint64()
            code = strict_assets(changed, len(changed), c.byref(verified), 1, c.byref(limit),
                                 guard, len(guard), c.byref(size))
            assert code == 6 and guard.raw == initial, (case, code)
        mismatched_bindings[case] = (changed, changed_pin, native_report, script_report)

    encoded_archives = {kind: [b64encode(blob).decode("ascii"), pin]
                        for kind, (blob, pin, _, _) in (embedded | opaque | shared_ids | mismatched_bindings).items()}
    javascript = json.loads(subprocess.check_output([
        "node", str(Path(__file__).with_name("reviewed-opening-js.mjs")), str(args.javascript_sdk.resolve()),
        str(args.archive.resolve()), str(args.preset.resolve()), pin.decode("ascii"), replacement.hex(), *extra_inputs,
    ], input=json.dumps(encoded_archives).encode("utf-8")))

    def shared(report):
        return {
            "originalIdentity": report["originalIdentity"],
            "declaredVersions": report["declaredVersions"],
            "scoreOverview": report.get("scoreOverview"),
            "operations": report["operations"],
            "verifiedExternalAssets": report.get("verifiedExternalAssets", []),
            "findings": [{key: row[key] for key in ("code", "targetId", "memberPath", "pointer", "manifestPointer") if key in row}
                         for row in report["findings"]],
        }

    for case, report in native.items():
        expected = shared(report)
        first, second = shared(python[case]), shared(javascript[case])
        assert first == second, (case, "script reports diverged", first, second)
        if case == "recovered":
            # C reads the verified Score and requires a separate companion validation pass.
            assert expected["operations"]["read"] == {
                "status": "requires-check", "reason": "edition-companion-validation-required",
            }
            assert first["operations"]["read"] == {"status": "ready", "reason": "bounded-edition-read"}
            expected["operations"] = {**expected["operations"], "read": first["operations"]["read"]}
        assert expected == first, (case, "C and script reports diverged", expected, first)
    assert stale["findings"] == python["stale"]["findings"] == javascript["stale"]["findings"]
    for kind, (_, _, native_report, script_report) in (embedded | mismatched_bindings).items():
        javascript_report = javascript["embedded"][kind]
        assert javascript_report["findings"] == script_report["findings"]
        assert shared(native_report) == shared(script_report) == shared(javascript_report), kind

    for case, (_, _, native_report, script_report) in (opaque | shared_ids).items():
        javascript_report = javascript["embedded"][case]
        assert javascript_report["findings"] == script_report["findings"]
        projected = shared(native_report)
        projected["operations"] = {**projected["operations"], "read": script_report["operations"]["read"]}
        assert projected == shared(script_report) == shared(javascript_report), case

    multi_evidence = {}
    for name, (native_report, script_report) in multi.items():
        js_report = javascript["multipleAssets"][name]
        assert shared(script_report) == shared(js_report), (name, script_report, js_report)
        native_result = shared(native_report)
        script_result = shared(script_report)
        if name == "recovered":
            assert native_result["operations"]["read"] == {
                "status": "requires-check", "reason": "edition-companion-validation-required",
            }
            assert script_result["operations"]["read"] == {"status": "ready", "reason": "bounded-edition-read"}
            native_result["operations"] = {**native_result["operations"], "read": script_result["operations"]["read"]}
            # The external authorization settles byte identity independently of local binding.
            assert native_report["findings"] == script_report["findings"] == js_report["findings"] == [{
                "code": "unbound-resource", "cause": "The document resource has no local package binding.",
                "memberPath": "production.json", "targetId": "external-wave",
            }]
        else:
            expected_findings = {
                "missingBoth": [
                    ("SDK.UNRESOLVED_RESOURCE", "required-preset", "/externalAssets/0"),
                    ("SDK.UNRESOLVED_RESOURCE", "required-audio", "/externalAssets/1"),
                ],
                "presetOnly": [("SDK.UNRESOLVED_RESOURCE", "required-audio", "/externalAssets/1")],
                "audioOnly": [("SDK.UNRESOLVED_RESOURCE", "required-preset", "/externalAssets/0")],
                "wrongAudio": [("SDK.STALE_ARTIFACT", "required-audio", "/externalAssets/1/sha256")],
            }
            for report in (native_report, script_report, js_report):
                assert all(row["memberPath"] == "manifest.json" for row in report["findings"])
                assert [(row["code"], row["targetId"], row["pointer"]) for row in report["findings"]] == (
                    expected_findings[name]
                ), report
        assert native_result == script_result, (name, native_result, script_result)
        assert script_result["operations"]["preserve"]["status"] == "ready"
        assert script_result["operations"]["preview"]["status"] == (
            "requires-check" if name == "recovered" else "blocked"
        )
        assert script_result["operations"]["offlineRender"]["status"] == (
            "requires-check" if name == "recovered" else "blocked"
        )
        if name == "recovered":
            assert {row["id"]: row["identity"]["sha256"] for row in script_result["verifiedExternalAssets"]} == {
                "required-audio": sha256(audio).hexdigest(), "required-preset": sha256(preset).hexdigest(),
            }
        else:
            assert not script_result["verifiedExternalAssets"]
        multi_evidence[name] = {
            **script_result,
            "nativeRead": native_report["operations"]["read"],
            "nativeFindings": native_report["findings"],
        }

    playback_evidence = {}
    if args.playback_receipt is not None:
        playback_evidence["checkpointRecovery"] = check_playback_recovery(
            archive, args.playback_receipt.read_bytes(), preset, wrong_preset, native,
        )

    size = c.c_uint64(777)
    out = c.create_string_buffer(b"sentinel")
    assert reviewed(*original, b"G" * 64, 64, out, 8, c.byref(size)) == 2
    assert (out.value, size.value) == (b"sentinel", 777)
    pin_buffer = c.create_string_buffer(pin)
    assert reviewed(*original, pin_buffer, 64, pin_buffer, 8, c.byref(size)) == 2
    assert pin_buffer.value == pin and size.value == 777
    assert source.raw[:-1] == archive and preset_buffer.raw[:-1] == preset
    print(json.dumps({
        "status": "matched",
        "abiVersion": matched["packageAbiVersion"],
        "matchedArchive": matched["originalIdentity"],
        "staleArchive": stale["originalIdentity"],
        "staleFinding": stale["findings"][0],
        "staleOperations": stale["operations"],
        "crossLanguage": {"runtimes": ["C", "Python", "JavaScript"],
                          "cases": {case: shared(report) for case, report in native.items()},
                          "recoveredScriptRead": python["recovered"]["operations"]["read"]},
        "embeddedDigestFailures": {kind: shared(embedded[kind][2]) for kind in ("score", "documents", "assets")},
        "opaqueCompanions": {case: shared(report) for case, (_, _, report, _) in opaque.items()},
        "sharedResourceIds": {case: shared(report) for case, (_, _, report, _) in shared_ids.items()},
        "mismatchedBindings": {case: shared(report) for case, (_, _, report, _) in mismatched_bindings.items()},
        "embeddedSizeFailures": {case: shared(embedded[case][2]) for case in ("asset-size", "asset-size-and-digest")},
        **playback_evidence,
        **({"multipleAssets": multi_evidence} if multi_evidence else {}),
        "noWriteControls": ["invalid-pin", "pin-overlap"],
    }))


if __name__ == "__main__":
    main()
