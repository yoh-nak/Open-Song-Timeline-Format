"""Verify downloaded C++ and Rust preview evidence from all three runners."""

import argparse
import json
from pathlib import Path
import re
import subprocess

from record_native_reader_evidence import bundled_paths, verify


ARTIFACT_PREFIX = "ostf-native-reader-evidence-"
RUNNERS = {"ubuntu-24.04": "Linux", "macos-15": "Darwin", "windows-2022": "Windows"}
COMPARABLE = ("sharedCasesPerReader", "rustUnitTests", "rustFixtureTests", "standaloneConsumers")


def verify_javascript_preview(recovery, runner):
    retained = recovery["cases"].get("retainedPreview") or {}
    exported = retained.get("cases", {}).get("verified", {}).get("preview", {})
    peer = retained.get("javascriptReopenedWave")
    if (not isinstance(peer, dict) or type(peer.get("byteLength")) is not int or peer["byteLength"] <= 0
            or not isinstance(peer.get("sha256"), str) or not re.fullmatch(r"[0-9a-f]{64}", peer["sha256"])
            or exported.get("status") != "retained-audio" or peer["sha256"] != exported.get("wavSha256")):
        raise ValueError(f"{runner}: expected a verified JavaScript reopen matching the Python preview WAV.")
    return peer


def verify_member_opening(recovery, runner):
    retained = recovery["cases"].get("retainedPreview") or {}
    cases = retained.get("staleMemberOpening") or {}
    expected = {
        "missingScore": ("/score/path", None, "score.ostf", "is absent from the ZIP.", False),
        "missingCompanion": ("/documents/0/path", "production", "production.json", "is absent from the ZIP.", True),
        "missingAsset": ("/assets/0/path", "package-source-audio", "assets/source.wav", "is absent from the ZIP.", True),
        "duplicateAssetDeclaration": (
            "/assets/0/path", "package-source-audio", "production.json", "is declared more than once.", True,
        ),
    }
    identities = set()
    for name, (pointer, target_id, member, reason, score_ready) in expected.items():
        case = cases.get(name) or {}
        finding = {
            "code": "SDK.INVALID_MANIFEST", "memberPath": "manifest.json", "pointer": pointer,
            "cause": f"Declared member {json.dumps(member)} {reason}",
        }
        if target_id is not None:
            finding["targetId"] = target_id
        if case.get("findings") != [finding]:
            raise ValueError(f"{runner}: invalid Manifest finding for {name}.")
        original = case.get("originalIdentity") or {}
        digest = original.get("sha256")
        if (type(original.get("byteLength")) is not int or original["byteLength"] <= 0
                or not isinstance(digest, str) or not re.fullmatch(r"[0-9a-f]{64}", digest)
                or digest in identities):
            raise ValueError(f"{runner}: invalid or repeated archive identity for {name}.")
        identities.add(digest)
        ops = case.get("operations") or {}
        score = ({"status": "ready", "reason": "bounded-score-overview"} if score_ready else
                 {"status": "blocked", "reason": "edition-unreadable"})
        if (ops.get("preserve") != {"status": "ready", "reason": "exact-original-bytes"}
                or ops.get("readScore") != score
                or any(ops.get(name, {}).get("status") != "blocked"
                       for name in ("read", "edit", "preview", "offlineRender", "realTime"))):
            raise ValueError(f"{runner}: invalid operation readiness for {name}.")


def verify_optional_preset_opening(retained, runner):
    cases = retained.get("optionalPresetOpening") or {}
    expectations = {
        "missing": ("unresolved-external-asset", "/externalAssets/0", "requires-check"),
        "mismatched": ("SDK.STALE_ARTIFACT", "/externalAssets/0/sha256", "blocked"),
        "verified": (None, None, "requires-check"),
        "withdrawn": ("unresolved-external-asset", "/externalAssets/0", "requires-check"),
    }
    if cases.keys() != expectations.keys() or cases["missing"] != cases["withdrawn"]:
        raise ValueError(f"{runner}: optional asset withdrawal did not restore the original assessment.")
    baseline = cases["missing"]
    for name, (code, pointer, read) in expectations.items():
        case = cases[name]
        findings = case["findings"]
        if (case.get("verifiedRuntimes") != ["C", "Python", "JavaScript"]
                or case["originalIdentity"] != baseline["originalIdentity"] or case["scoreOverview"] != baseline["scoreOverview"]
                or case["operations"]["read"]["status"] != read
                or case["operations"]["preserve"] != {"status": "ready", "reason": "exact-original-bytes"}
                or case["operations"]["readScore"] != {"status": "ready", "reason": "bounded-score-overview"}
                or [row.get("code") for row in findings] != ([code] if code else [])
                or (code and any(row.get("pointer") != pointer or row.get("targetId") != "optional-preset"
                                 or row.get("memberPath") != "manifest.json" for row in findings))):
            raise ValueError(f"{runner}: incorrect optional preset opening evidence for {name}.")


def verify_external_authorization(retained, runner):
    cases = retained.get("externalAuthorizationOpening") or {}
    finding = {"code": "SDK.INVALID_MANIFEST", "targetId": "optional-preset",
               "memberPath": "manifest.json", "pointer": "/externalAssets/0/authorizationRequired",
               "cause": "External asset must require explicit host authorization."}
    expected = dict.fromkeys(("falseFlag", "missingFlag", "numericFlag"), finding)
    expected["duplicateExternal"] = dict(finding, pointer="/externalAssets/1/id",
                                         cause="External asset ID is declared more than once.")
    expected["embeddedCollision"] = dict(finding, targetId="package-source-audio", pointer="/externalAssets/1/id",
                                          cause="External asset ID conflicts with an embedded asset ID.")
    digest_finding = dict(finding, pointer="/externalAssets/0/sha256",
                          cause="External asset SHA-256 must be 64 lowercase hexadecimal characters.")
    expected.update(dict.fromkeys(("shortDigest", "uppercaseDigest", "numericDigest"), digest_finding))
    if cases.keys() != expected.keys():
        raise ValueError(f"{runner}: missing external declaration witnesses.")
    score = retained["optionalPresetOpening"]["verified"]["scoreOverview"]
    blocked = {"status": "blocked", "reason": "edition-unreadable"}
    operations = dict.fromkeys(("read", "edit", "preview", "offlineRender", "realTime"), blocked)
    operations["readScore"] = {"status": "ready", "reason": "bounded-score-overview"}
    operations["preserve"] = {"status": "ready", "reason": "exact-original-bytes"}
    original = retained["optionalPresetOpening"]["verified"]["originalIdentity"]["sha256"]
    identities = {original}
    for name, case in cases.items():
        identity = case["originalIdentity"]
        if (case["findings"] != [expected[name]] or case["scoreOverview"] != score
                or case["operations"] != operations or "retainedAudioCandidates" in case
                or case["unresolvedOptionalAssetIds"] or case["verifiedRuntimes"] != ["C", "Python", "JavaScript"]
                or type(identity["byteLength"]) is not int or identity["byteLength"] <= 0
                or not re.fullmatch("[0-9a-f]{64}", identity["sha256"]) or identity["sha256"] in identities):
            raise ValueError(f"{runner}: invalid external declaration evidence for {name}.")
        identities.add(identity["sha256"])


def verify_mixed_external_recovery(retained, runner):
    cases = retained.get("mixedExternalRecovery") or {}
    if cases.keys() != {"blocked", "reopened", "stale"}:
        raise ValueError(f"{runner}: missing the mixed external asset recovery sequence.")
    blocked, reopened = cases["blocked"], cases["reopened"]
    expected = [
        ("SDK.UNRESOLVED_RESOURCE", "missing", "/externalAssets/0"),
        ("SDK.INVALID_MANIFEST", "bad-authorization", "/externalAssets/1/authorizationRequired"),
        ("SDK.STALE_ARTIFACT", "stale", "/externalAssets/2/sha256"),
        ("SDK.UNRESOLVED_RESOURCE", "unpinned", "/externalAssets/3/sha256"),
        ("SDK.UNRESOLVED_RESOURCE", "unknown", "/externalAssets"),
    ]
    operations = ("read", "edit", "preview", "offlineRender", "realTime")
    if ([(row["code"], row["targetId"], row["pointer"]) for row in blocked["findings"]] != expected
            or any(row.get("memberPath") != "manifest.json" for row in blocked["findings"])
            or any(blocked["operations"][name]["status"] != "blocked"
                   or reopened["operations"][name]["status"] != "requires-check" for name in operations)
            or blocked["unresolvedOptionalAssetIds"] != ["optional-preset"]
            or reopened["findings"] or reopened["unresolvedOptionalAssetIds"]
            or reopened["originalIdentity"]["sha256"] == blocked["originalIdentity"]["sha256"]
            or reopened["scoreOverview"] != blocked["scoreOverview"]
            or any(report["operations"]["preserve"] != {"status": "ready", "reason": "exact-original-bytes"}
                   or report["verifiedRuntimes"] != ["C", "Python", "JavaScript"] for report in (blocked, reopened))
            or cases["stale"] != {"code": "SDK.STALE_ARTIFACT", "targetId": "archive",
                                  "pointer": "/originalIdentity/sha256",
                                  "cause": "The archive changed since the previous assessment."}):
        raise ValueError(f"{runner}: mixed external asset recovery did not match the reviewed outcomes.")


def verify_opening_boundaries(recovery, runner, *, require_cross_language=False):
    cases = recovery["cases"]
    invalid = cases.get("invalidManifestDeclarations") or {}
    malformed = "SDK.INVALID_MANIFEST"
    unsupported = "SDK.UNSUPPORTED_FORMAT"
    controls = [
        ("damagedZipOpening", cases.get("damagedZipOpening"), "SDK.INVALID_PACKAGE_HEADER", None, None),
        ("malformedJson", invalid.get("malformedJson"), malformed, None, None),
        ("missingPackageVersion", invalid.get("missingPackageVersion"), malformed, "/packageVersion", None),
        ("missingScoreVersion", invalid.get("missingScoreVersion"), malformed, "/score/version", None),
        ("unsupportedOpening", cases.get("unsupportedOpening"), unsupported, "/packageVersion",
         {"package": "99.0.0", "score": "6.0.0"}),
        ("incompatibleScoreOpening", cases.get("incompatibleScoreOpening"), unsupported, "/score/version",
         {"package": "2.0.0", "score": "5.4.0"}),
    ]
    preserve = {"status": "ready", "reason": "exact-original-bytes"}
    blocked = {"status": "blocked", "reason": "edition-unreadable"}
    refused = dict.fromkeys(("read", "readScore", "edit", "preview", "offlineRender", "realTime"), blocked)
    refused["preserve"] = preserve
    seen = {recovery["originalIdentity"]["sha256"]}

    def check_identity(case, name):
        original = case.get("originalIdentity") or {}
        digest = original.get("sha256")
        if (type(original.get("byteLength")) is not int or original["byteLength"] <= 0
                or not isinstance(digest, str) or not re.fullmatch(r"[0-9a-f]{64}", digest)
                or digest in seen):
            raise ValueError(f"{runner}: invalid or repeated opening identity for {name}.")
        seen.add(digest)

    for name, case, code, pointer, versions in controls:
        if not isinstance(case, dict):
            raise ValueError(f"{runner}: missing opening report for {name}.")
        check_identity(case, name)
        findings = case.get("findings") or []
        member = None if name == "damagedZipOpening" else "manifest.json"
        if (len(findings) != 1 or findings[0].get("code") != code
                or findings[0].get("pointer") != pointer or findings[0].get("memberPath") != member
                or not findings[0].get("cause") or "declaredVersions" not in case
                or case["declaredVersions"] != versions or case.get("operations") != refused
                or "scoreOverview" in case):
            raise ValueError(f"{runner}: incorrect refusal for {name}.")

    embedded = cases.get("embeddedScoreHeaderOpening")
    if require_cross_language or embedded is not None:
        pointers = {"legacyVersion": "/version", "unknownVersion": "/version", "wrongFormat": "/format"}
        if not isinstance(embedded, dict) or embedded.keys() != pointers.keys():
            raise ValueError(f"{runner}: missing embedded Score header cases.")
        for name, pointer in pointers.items():
            case = embedded[name]
            check_identity(case, name)
            if (case.get("findings") != [{"code": unsupported, "memberPath": "scores/embedded-header.ostf",
                                         "pointer": pointer, "cause": "Expected OSTF Core 6.0.0."}]
                    or case.get("declaredVersions") != {"package": "2.0.0", "score": "6.0.0"}
                    or case.get("operations") != refused or "scoreOverview" in case
                    or case.get("verifiedRuntimes") != ["C", "Python", "JavaScript"]):
                raise ValueError(f"{runner}: incorrect embedded Score header evidence for {name}.")

    retained = cases.get("retainedPreview") or {}
    if require_cross_language:
        verify_optional_preset_opening(retained, runner)
        verify_external_authorization(retained, runner)
        verify_mixed_external_recovery(retained, runner)
    preview_cases = retained.get("cases") or {}
    overview = preview_cases.get("verified", {}).get("scoreOverview") or {}
    score_identity = overview.get("identity") or {}
    if (overview.get("version") != "6.0.0" or not overview.get("memberPath")
            or not isinstance(overview.get("title"), str) or type(overview.get("ppq")) is not int
            or not 1 <= overview["ppq"] <= 960000 or type(score_identity.get("byteLength")) is not int
            or score_identity["byteLength"] <= 0 or not re.fullmatch(r"[0-9a-f]{64}", score_identity.get("sha256", ""))):
        raise ValueError(f"{runner}: missing verified Score overview.")
    for label in ("missing", "mismatched", "verified"):
        preview_case = preview_cases.get(label) or {}
        operations = preview_case.get("operations") or {}
        native = preview_case.get("nativeOpening") or {}
        if (preview_case.get("scoreOverview") != overview
                or native.get("scoreOverview") != overview
                or preview_case.get("javascriptScoreOverview") != overview
                or operations.get("readScore") != {"status": "ready", "reason": "bounded-score-overview"}
                or operations["readScore"] != (native.get("operations") or {}).get("readScore")
                or operations.get("read", {}).get("status") != ("ready" if label == "verified" else "blocked")):
            raise ValueError(f"{runner}: Score overview or edition readiness differs for {label}.")
    invalid_score = cases.get("invalidScoreOpening") or {}
    if (invalid_score.get("operations") != refused or "scoreOverview" in invalid_score):
        raise ValueError(f"{runner}: invalid Score must be refused without an overview.")
    region_cases = retained.get("retainedRegionOpening") or {}
    no_preview_cases = (
        ("sourceAudioWithoutRetainedRender", retained.get("sourceAudioWithoutRetainedRender")),
        ("noSavedRegion", region_cases.get("noSavedRegion")),
    )
    no_preview_cases += tuple((name, region_cases[name]) for name in ("mutedSavedRegion", "inactiveCompRender")
                              if name in region_cases)
    for name, case in no_preview_cases:
        if not isinstance(case, dict):
            raise ValueError(f"{runner}: missing opening report for {name}.")
        check_identity(case, name)
        ops = case.get("operations") or {}
        if (case.get("declaredVersions") != {"package": "2.0.0", "score": "6.0.0"}
                or case.get("findings") != [] or ops.get("preserve") != preserve
                or ops.get("readScore") != {"status": "ready", "reason": "bounded-score-overview"}
                or ops.get("preview") != {"status": "blocked", "reason": "no-bound-retained-audio-candidate"}
                or any(ops.get(operation, {}).get("status") != "requires-check"
                       for operation in ("read", "edit", "offlineRender", "realTime"))):
            raise ValueError(f"{runner}: incorrect preview readiness for {name}.")
    if "activeCompRender" in region_cases:
        active = region_cases["activeCompRender"]
        check_identity(active, "activeCompRender")
        expected = {"status": "requires-check", "reason": "retained-audio-subjects-and-decoder-required"}
        if (active.get("findings") != [] or active.get("operations", {}).get("preserve") != preserve
                or active.get("operations", {}).get("preview") != expected):
            raise ValueError(f"{runner}: incorrect preview readiness for activeCompRender.")
    case = retained.get("unpinnedRetainedRender")
    if not isinstance(case, dict):
        raise ValueError(f"{runner}: missing the unpinned retained-render opening report.")
    check_identity(case, "unpinnedRetainedRender")
    findings = case.get("findings") or []
    expected_ops = refused | {"readScore": {"status": "ready", "reason": "bounded-score-overview"}}
    if (len(findings) != 1 or findings[0].get("code") != "SDK.UNRESOLVED_RESOURCE"
            or findings[0].get("pointer") != "/productionSha256"
            or not findings[0].get("memberPath") or not findings[0].get("targetId")
            or case.get("operations") != expected_ops):
        raise ValueError(f"{runner}: incorrect unpinned retained-render refusal.")
    association_findings = {
        "missingRegion": ("/regionIds/0", "Retained render references a missing Production audio Region."),
        "differentAudio": ("/regionIds/0", "Retained render Region refers to a different audio asset."),
        "missingAudioAsset": ("/audioAssetId", "Retained render audio asset is not declared in Production."),
        "unboundAudioAsset": ("/audioAssetId", "Retained render audio asset has no Manifest binding."),
        "wrongAudioKind": ("/audioAssetId", "Retained render asset is not declared as an audio source."),
        "missingDevice": ("/deviceId", "Retained render references a missing Production device."),
        "missingGraph": ("/graphId", "Retained render references a missing Portable DSP graph."),
        "missingSourceChannel": ("/coverage/sourceChannelId", "Retained render references a missing Production source channel."),
        "duplicateRegion": ("/regionIds/1", "Retained render lists the same Production audio Region more than once."),
        "coverageOverflow": ("/coverage", "Retained render coverage exceeds the supported Tick range."),
        "approximation": ("/relationship", "Retained render approximation requires separate review."),
        "authorDeclaration": ("/basis", "Retained render author declaration requires separate review."),
    }
    for name, (pointer_suffix, cause) in association_findings.items():
        case = region_cases.get(name)
        if not isinstance(case, dict):
            raise ValueError(f"{runner}: missing retained-region report for {name}.")
        check_identity(case, name)
        if case.get("operations") != expected_ops or case.get("findings") != [{
            "code": "SDK.UNRESOLVED_RESOURCE", "cause": cause,
            "memberPath": "dsp.json", "targetId": "retained-alternative",
            "pointer": "/renderAlternatives/0" + pointer_suffix,
        }]:
            raise ValueError(f"{runner}: incorrect retained-region refusal for {name}.")


def verify_saved_comp_opening(retained, runner):
    cases = retained.get("retainedRegionOpening") or {}
    needs_decoder = {"status": "requires-check", "reason": "retained-audio-subjects-and-decoder-required"}
    no_bound_audio = {"status": "blocked", "reason": "no-bound-retained-audio-candidate"}
    group = "/audioTakeGroups/0"
    output_region = group + "/comps/0/outputAudioRegionIds"
    expectations = {
        "activeCompRender": (["retained-region"], needs_decoder, None),
        "inactiveCompRender": ([], no_bound_audio, None),
        "conflictingCompMembership": (
            None, no_bound_audio, ("conflicting-region", output_region + "/0", "retained-region",
                                  "Production audio Region belongs to more than one saved Take or Comp entry."),
        ),
        "compRegionWrongChannel": (
            None, no_bound_audio, ("conflicting-region", output_region + "/0", "retained-region",
                                  "Saved Take or Comp Region belongs to a different channel."),
        ),
        "compRegionWrongMute": (
            None, needs_decoder, ("conflicting-region", "/audioRegions/1/mute", "retained-region",
                                  "Saved Region mute flag disagrees with Take or Comp selection."),
        ),
        "missingCompRegion": (
            None, no_bound_audio, ("missing-region", output_region + "/1", "missing-comp-region",
                                  "Saved Take or Comp refers to a missing Production audio Region."),
        ),
        "missingActiveComp": (
            None, no_bound_audio, ("missing-active-comp", group + "/activeCompId", "render-take-group",
                                  "Saved active Comp is missing from the audio Take Group."),
        ),
        "invalidTakeGroupChannel": (
            None, no_bound_audio, ("invalid-take-group-channel", group + "/channelId", "render-take-group",
                                  "Saved audio Take Group requires a Track or Audio Track channel."),
        ),
    }
    malformed_mute = (
        None, {"status": "blocked", "reason": "edition-unreadable"},
        ("SDK.INVALID_MANIFEST", "/audioRegions/1/mute", "retained-region",
         "Saved audio Region requires a boolean mute flag."),
    )
    expectations.update(invalidRetainedRegionMute=malformed_mute, missingRetainedRegionMute=malformed_mute)
    candidate = {
        "id": "retained-alternative",
        "deviceId": "fx",
        "graphId": "portable-alternative",
        "assetId": "retained-audio",
        "assetStatus": "bound",
        "relationship": "unassessed",
        "issues": [],
    }
    identities = set()
    for name, (saved_regions, preview, finding) in expectations.items():
        case = cases.get(name) or {}
        identity = case.get("originalIdentity") or {}
        digest = identity.get("sha256")
        operations = case.get("operations") or {}
        if (not isinstance(digest, str) or not re.fullmatch(r"[0-9a-f]{64}", digest) or digest in identities
                or type(identity.get("byteLength")) is not int or identity["byteLength"] <= 0
                or operations.get("preserve") != {"status": "ready", "reason": "exact-original-bytes"}
                or operations.get("preview") != preview):
            raise ValueError(f"{runner}: incorrect saved Comp opening for {name}.")
        expected_findings = []
        if finding is not None:
            code, pointer, target, cause = finding
            expected_findings.append({"memberPath": "production.json", "code": code, "pointer": pointer,
                                      "targetId": target, "cause": cause})
        if case.get("findings") != expected_findings:
            raise ValueError(f"{runner}: incorrect saved Comp diagnostic for {name}.")
        if (name in ("invalidRetainedRegionMute", "missingRetainedRegionMute")
                and case.get("verifiedRuntimes") != ["C", "Python", "JavaScript"]):
            raise ValueError(f"{runner}: missing cross-language Region mute diagnosis for {name}.")
        if saved_regions is None:
            if "retainedAudioCandidates" in case:
                raise ValueError(f"{runner}: conflicting Comp membership must omit the candidate list.")
        elif case.get("retainedAudioCandidates") != [{**candidate, "savedRegionIds": saved_regions}]:
            raise ValueError(f"{runner}: incorrect retained candidate identity for {name}.")
        identities.add(digest)


def verify_portable_preset_recovery(recovery, runner):
    cases = recovery["cases"].get("portablePresetRecovery") or {}
    if set(cases) != {"verified", "withdrawn", "restored"} or cases["verified"] != cases["restored"]:
        raise ValueError(f"{runner}: the recovered portable preview does not match after reopening.")
    verified = cases["verified"]
    refused = cases["withdrawn"]
    preview = verified["preview"]
    wave = verified["waveIdentity"]
    archive = preview["archiveIdentity"]
    plan = preview["portableRender"]["preflight"]
    if (preview["status"] != "retained-audio" or preview["frames"] != 30000
            or wave["byteLength"] != 60044 or wave["sha256"] != preview["wavSha256"]
            or not re.fullmatch(r"[0-9a-f]{64}", wave["sha256"])
            or plan["archiveIdentity"] != archive or plan["invocation"]["status"] != "ready"
            or plan["invocation"]["operation"] != "offline-render"):
        raise ValueError(f"{runner}: missing the verified 30,000-frame offline preview.")
    for case, expected in ((verified, "requires-check"), (refused, "blocked")):
        native = case["nativeOpening"]
        if (native["originalIdentity"] != archive or case["preview"]["archiveIdentity"] != archive
                or case["waveIdentity"] != wave):
            raise ValueError(f"{runner}: withdrawing the preset changed the archive or saved WAV identity.")
        script_read = "ready" if case is verified else "blocked"
        if (native["operations"]["read"]["status"] != expected
                or case["scriptOperations"]["read"]["status"] != script_read):
            raise ValueError(f"{runner}: the Package C or script read decision differs after preset assessment.")
        for operations in (native["operations"], case["scriptOperations"]):
            if (operations["preserve"]["status"] != "ready" or operations["readScore"]["status"] != "ready"
                    or any(operations[name]["status"] != expected
                           for name in ("edit", "preview", "offlineRender", "realTime"))):
                raise ValueError(f"{runner}: incorrect operation readiness after preset assessment.")
    refused_preview = refused["preview"]
    if (refused_preview["code"] != "HANDOFF_PREVIEW_BLOCKED" or "portableRender" in refused_preview
            or refused_preview["receiptSha256"] != preview["receiptSha256"]
            or refused["nativeOpening"]["findings"] != refused_preview["findings"]
            or not any(finding["code"] == "SDK.UNRESOLVED_RESOURCE" and finding["targetId"] == "required-preset"
                       and finding["pointer"] == "/externalAssets/0" for finding in refused_preview["findings"])):
        raise ValueError(f"{runner}: the withdrawn preset did not block the reviewed invocation.")


def verify_package_c_local_recovery(package_c, runner):
    recovery = package_c.get("localRecovery") or {}
    fixtures = package_c["fixtures"]
    expected_assets = [
        {"id": "required-preset", "identity": fixtures["external-preset.bin"], "pointer": "/externalAssets/0"},
        {"id": "required-audio", "identity": fixtures["external-audio.wav"], "pointer": "/externalAssets/1"},
    ]
    if (recovery.get("status") != "matched" or recovery.get("archiveIdentity") != fixtures["required-assets.ostfp"]
            or recovery.get("verifiedAssets") != expected_assets
            or recovery.get("staleArchiveRefusedBeforeAssetRead") is not True):
        raise ValueError(f"{runner}: missing or unbound Package C local asset recovery.")
    pending_reasons = {
        "read": "edition-companion-validation-required",
        "edit": "edit-scope-and-dependencies-required",
        "preview": "retained-audio-subjects-and-decoder-required",
        "offlineRender": "render-invocation-and-resources-required",
        "realTime": "runtime-abi-and-host-evidence-required",
    }
    ready = {
        "preserve": {"status": "ready", "reason": "exact-original-bytes"},
        "readScore": {"status": "ready", "reason": "bounded-score-overview"},
    }
    blocked = {"status": "blocked", "reason": "edition-unreadable"}
    if (recovery.get("operationsBefore") != ready | dict.fromkeys(pending_reasons, blocked)
            or recovery.get("operationsAfter") != ready | {
                operation: {"status": "requires-check", "reason": reason}
                for operation, reason in pending_reasons.items()
            }):
        raise ValueError(f"{runner}: Package C local recovery has inconsistent operation readiness.")
    return recovery


def verify_scoped_binding_findings(local_recovery, opening, runner):
    """Bind the retained local findings to the cross-language replay for the same archive."""
    production_finding = {
        "code": "unbound-resource", "memberPath": "production.json", "targetId": "external-wave",
    }
    expected_local = [{**production_finding, "cause": "The document resource has no local package binding."}]
    recovered = opening.get("multipleAssets", {}).get("recovered", {})
    if (local_recovery.get("remainingFindings") != expected_local
            or recovered.get("nativeFindings") != expected_local
            or recovered.get("findings") != [production_finding]
            or recovered.get("originalIdentity") != local_recovery.get("archiveIdentity")
            or recovered.get("verifiedExternalAssets") != local_recovery.get("verifiedAssets")):
        raise ValueError(f"{runner}: local recovery and reviewed opening disagree on the remaining resource binding.")

    parity = opening.get("crossLanguage", {})
    baseline = parity.get("cases", {}).get("recovered", {})
    cases = opening.get("sharedResourceIds", {})
    expected_paths = {
        "all-unbound": ["score.ostf", "dsp.json", "expression.json"],
        "dsp-bound": ["score.ostf", "expression.json"],
    }
    if parity.get("runtimes") != ["C", "Python", "JavaScript"] or set(cases) != set(expected_paths):
        raise ValueError(f"{runner}: missing cross-language document-scoped resource fixtures.")
    archives = {opening["matchedArchive"]["sha256"]}
    for name, paths in expected_paths.items():
        case = cases[name]
        identity = case.get("originalIdentity", {})
        digest = identity.get("sha256")
        expected = [{"code": "unbound-resource", "memberPath": path, "targetId": "shared-state"} for path in paths]
        if (not isinstance(digest, str) or not re.fullmatch(r"[0-9a-f]{64}", digest) or digest in archives
                or type(identity.get("byteLength")) is not int or identity["byteLength"] <= 0
                or case.get("findings") != expected
                or case.get("verifiedExternalAssets") != baseline.get("verifiedExternalAssets")
                or case.get("declaredVersions") != baseline.get("declaredVersions")
                or case.get("operations") != baseline.get("operations")):
            raise ValueError(f"{runner}: unexpected document-scoped resource findings or archive identity: {name}.")
        archives.add(digest)


def verify_matrix(directory, commit, *, require_package_c=False, require_package_c_overlap=False,
                  require_tools_recovery=False, require_retained_preview=False, require_javascript_preview=False,
                  require_member_opening=False, require_opening_boundaries=False, require_portable_recovery=False,
                  require_reviewed_opening=False, require_saved_comp_opening=False,
                  require_package_c_local_recovery=False, require_scoped_binding_findings=False):
    require_package_c_local_recovery |= require_scoped_binding_findings
    require_reviewed_opening |= require_scoped_binding_findings
    require_retained_preview = (
        require_retained_preview or require_javascript_preview or require_member_opening or require_opening_boundaries
        or require_saved_comp_opening
    )
    require_tools_recovery = require_tools_recovery or require_retained_preview or require_portable_recovery or require_reviewed_opening
    reviewed_opening = None
    local_recovery = None
    require_package_c = require_package_c or require_package_c_overlap or require_package_c_local_recovery
    expected = {ARTIFACT_PREFIX + runner for runner in RUNNERS}
    actual = {child.name for child in directory.iterdir() if child.is_dir()}
    if expected != actual:
        raise ValueError(
            f"Unexpected native reader matrix directories. "
            f"Missing {sorted(expected - actual)}. Extra {sorted(actual - expected)}."
        )

    platforms = {}
    common = None
    package_c_fixtures = None
    tools_recovery = None
    for runner, system in RUNNERS.items():
        bundle = directory / (ARTIFACT_PREFIX + runner)
        report, receipt = verify(bundle, bundled_paths(bundle), commit, require_installed_consumer=True,
                                 require_rust_crate=True, require_standalone_consumers=True,
                                 require_package_c=require_package_c)
        if report["platform"]["system"] != system:
            raise ValueError(f"{runner}: expected recorded platform {system}.")
        comparable = {field: report[field] for field in COMPARABLE}
        if common is None:
            common = comparable
        elif comparable != common:
            differences = [field for field in COMPARABLE if comparable[field] != common[field]]
            raise ValueError(f"{runner}: native reader results differ for {', '.join(differences)}.")
        platforms[runner] = {"platform": report["platform"], "nativeReaderEvidence": receipt}
        if require_package_c:
            package_c = report["packageC"]
            if require_package_c_overlap and package_c.get("overlapControls") != 2:
                raise ValueError(f"{runner}: Package C overlap controls were not verified.")
            if package_c_fixtures is None:
                package_c_fixtures = package_c["fixtures"]
            elif package_c["fixtures"] != package_c_fixtures:
                raise ValueError(f"{runner}: Package C fixtures differ from the other runners.")
            if require_package_c_local_recovery:
                verified_recovery = verify_package_c_local_recovery(package_c, runner)
                if local_recovery is None:
                    local_recovery = verified_recovery
                elif local_recovery != verified_recovery:
                    raise ValueError(f"{runner}: Package C local recovery differs from the other runners.")
            platforms[runner]["packageC"] = package_c

        if require_tools_recovery:
            recovery = report.get("packageCToolsRecovery")
            if recovery is None:
                raise ValueError(f"{runner}: missing the Package C and Tools recovery report.")
            if require_retained_preview and "retainedPreview" not in recovery["cases"]:
                raise ValueError(f"{runner}: missing the retained preview recovery cases.")
            if require_javascript_preview:
                platforms[runner]["javascriptReopenedWave"] = verify_javascript_preview(recovery, runner)
            if require_member_opening:
                verify_member_opening(recovery, runner)
            if require_opening_boundaries:
                verify_opening_boundaries(recovery, runner, require_cross_language=require_reviewed_opening)
                if require_reviewed_opening:
                    for name in ("unsupportedOpening", "incompatibleScoreOpening"):
                        if recovery["cases"][name].get("verifiedRuntimes") != ["C", "Python", "JavaScript"]:
                            raise ValueError(f"{runner}: missing cross-language evidence for {name}.")
            if require_portable_recovery:
                verify_portable_preset_recovery(recovery, runner)
            if require_saved_comp_opening:
                verify_saved_comp_opening(recovery["cases"]["retainedPreview"], runner)
            comparable = {name: recovery[name] for name in ("sdkVersion", "abiVersion", "originalIdentity", "cases")}
            if tools_recovery is None:
                tools_recovery = comparable
            elif tools_recovery != comparable:
                raise ValueError(f"{runner}: Package C and Tools recovery reports differ.")

        if require_reviewed_opening:
            opening = report.get("packageCReviewedOpening")
            if opening is None or "crossLanguage" not in opening:
                raise ValueError(f"{runner}: missing the cross-language Package C reviewed opening report.")
            if require_scoped_binding_findings:
                verify_scoped_binding_findings(verified_recovery, opening, runner)
            if reviewed_opening is None:
                reviewed_opening = opening
            elif opening != reviewed_opening:
                raise ValueError(f"{runner}: Package C reviewed opening differs from the other runners.")

    result = {"format": "OSTF-Native-Reader-Matrix-1", "sourceCommit": commit, **common, "platforms": platforms}
    if local_recovery is not None:
        result["packageCLocalRecovery"] = local_recovery
    if reviewed_opening is not None:
        result["packageCReviewedOpening"] = reviewed_opening
    if tools_recovery is not None:
        result["packageCToolsRecovery"] = tools_recovery
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument("commit")
    parser.add_argument("output", type=Path)
    parser.add_argument("--require-package-c", action="store_true", help="verify the Package C receipt from each runner")
    parser.add_argument("--require-package-c-overlap", action="store_true",
                        help="require both Package C output overlap controls on each runner")
    parser.add_argument("--require-package-c-local-recovery", action="store_true",
                        help="require identical guarded external asset recovery in every runner's Package C receipt")
    parser.add_argument("--require-scoped-binding-findings", action="store_true",
                        help="require document-scoped bindings and matching remaining recovery findings")
    parser.add_argument("--require-tools-recovery", action="store_true",
                        help="compare the Package C and Tools recovery results across runners")
    parser.add_argument("--require-retained-preview", action="store_true",
                        help="require the retained preview recovery cases from each runner")
    parser.add_argument("--require-javascript-preview", action="store_true",
                        help="require each JavaScript reopen WAV to match its verified Python preview")
    parser.add_argument("--require-member-opening", action="store_true",
                        help="verify Manifest locations and operation readiness for missing or duplicate ZIP members")
    parser.add_argument("--require-opening-boundaries", action="store_true",
                        help="verify archive, version and source audio opening controls for each runner")
    parser.add_argument("--require-portable-recovery", action="store_true",
                        help="require the shared offline preview and preset recovery cases on each runner")
    parser.add_argument("--require-reviewed-opening", action="store_true",
                        help="require matching reviewed Package C opening evidence on each runner")
    parser.add_argument("--require-saved-comp-opening", action="store_true",
                        help="verify saved Comp candidate identities, operation readiness and diagnostic locations")
    args = parser.parse_args()
    if not re.fullmatch(r"[0-9a-f]{40}|[0-9a-f]{64}", args.commit):
        parser.error("commit must be a full Git object ID")
    root = Path(__file__).resolve().parents[1]
    checkout = subprocess.check_output(["git", "rev-parse", "--verify", "HEAD"], cwd=root, text=True).strip()
    if checkout != args.commit:
        parser.error("verification checkout differs from the evidence commit")
    result = verify_matrix(args.directory, args.commit, require_package_c=args.require_package_c,
                           require_package_c_overlap=args.require_package_c_overlap,
                           require_tools_recovery=args.require_tools_recovery,
                           require_retained_preview=args.require_retained_preview,
                           require_javascript_preview=args.require_javascript_preview,
                           require_member_opening=args.require_member_opening,
                           require_opening_boundaries=args.require_opening_boundaries,
                           require_portable_recovery=args.require_portable_recovery,
                           require_reviewed_opening=args.require_reviewed_opening,
                           require_saved_comp_opening=args.require_saved_comp_opening,
                           require_package_c_local_recovery=args.require_package_c_local_recovery,
                           require_scoped_binding_findings=args.require_scoped_binding_findings)
    with args.output.open("x", encoding="utf-8", newline="\n") as output:
        json.dump(result, output, indent=2)
        output.write("\n")


if __name__ == "__main__":
    main()
