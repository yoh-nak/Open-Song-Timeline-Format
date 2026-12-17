# SPDX-License-Identifier: MIT
"""Print a portable OSTFP opening assessment without applying project changes."""

import argparse
from hashlib import sha256
from importlib import import_module
import json
from pathlib import Path
import re
import sys

from ostf_sdk import SdkError
from ostf_sdk.validation import OstfpLimits, preflight_edition_ostfp

CLAP_CALLBACK_CASES = ("timeline", "seek", "loop", "bypass")


def refuse_input(code, target_id, pointer, cause, *, assessment_without_assets=None):
    result = {"status": "host-input-refused", "findings": [
        {"code": code, "targetId": target_id, "pointer": pointer, "cause": cause},
    ]}
    if assessment_without_assets is not None:
        result["assessmentWithoutSuppliedAssets"] = assessment_without_assets
    print(json.dumps(result))
    raise SystemExit(1)


def rate_preservation(endpoint, processor):
    conversion = endpoint.get("rateBinding", {}).get("sharedModeConversion")
    if conversion is False:
        return {"status": "observed-on-reference-endpoint"}
    if conversion is True:
        return {"status": "blocked", "finding": {"code": "endpoint-rate-conversion-observed",
                "targetId": processor, "pointer": "/referenceEndpoint/rateBinding/mixSampleRateHz",
                "cause": "The reference endpoint uses shared-mode conversion for the requested client rate."}}
    return {"status": "requires-check", "finding": {"code": "endpoint-rate-evidence-unavailable",
            "targetId": processor, "pointer": "/referenceEndpoint/rateBinding",
            "cause": "A verified observation must identify whether the reference endpoint converted the client rate."}}


def callback_requirement(endpoint, processor):
    """Assess only the callback windows covered by a verified reference receipt."""
    checks = (
        ("timing", "within-observed-block-durations", "block-duration-exceeded",
         "reference-block-duration-exceeded", "A reference processing window exceeded its block period."),
        ("heapActivity", "none-observed", "observed",
         "reference-heap-activity-observed", "The calibrated reference heap observer recorded an allocation or free."),
        ("ioActivity", "none-observed", "observed",
         "reference-io-activity-observed", "Process I/O counters increased during reference processing windows."),
    )
    findings = []
    blocked = False
    verified = endpoint.get("status") == "reference-observation"
    for field, passed, failed, code, cause in checks:
        observed = endpoint.get(field) if verified else None
        if observed == passed:
            continue
        if observed == failed:
            blocked = True
        else:
            code = {"timing": "reference-timing-evidence-unavailable",
                    "heapActivity": "reference-heap-evidence-unavailable",
                    "ioActivity": "reference-io-evidence-unavailable"}[field]
            cause = f"The verified reference observation must supply {field}."
        findings.append({"code": code, "targetId": processor,
                         "pointer": f"/referenceEndpoint/{field}", "cause": cause})
    if not verified and endpoint.get("finding"):
        findings.insert(0, endpoint["finding"])
    return {"status": "blocked" if blocked else "requires-check" if findings else "observed-on-reference-endpoint",
            "findings": findings}


def check_host_playback(binding, processor, rate, channels, report, executable, module):
    verifier = import_module("check-basic-graph-host-playback")
    if binding is None or binding["status"] != "matched-configuration":
        return {"status": "not-checked", "reason": "prepared-path-graph-unmatched"}
    try:
        if processor != verifier.PROCESSOR or channels != verifier.CHANNELS:
            raise ValueError("This capture verifier covers the fixed stereo gain, filter and delay graph.")
        witness = verifier.verify(report, executable, module, rate)
    except (OSError, ValueError) as error:
        return {"status": "refused", "findings": [{
            "code": "host-playback-evidence-mismatch", "targetId": binding["targetId"],
            "pointer": "/hostPlayback", "cause": str(error),
        }]}
    return {"status": "observed-on-independent-host", "sampleRateHz": rate, "channels": channels,
            "scope": witness["scope"], "graphDocumentSha256": binding["documentSha256"],
            "hostBuild": witness["hostBuild"], "hostExecutable": witness["hostExecutable"],
            "processorModule": witness["processorModule"], "reportIdentity": witness["reportIdentity"],
            "captureFrameRange": witness["captureFrameRange"], "checks": witness["checks"]}


def check_clap_callback_replay(binding, processor, rate, channels, case, directory):
    if binding is None or binding["status"] != "matched-configuration":
        return {"status": "not-checked", "reason": "prepared-path-graph-unmatched"}
    pointer = f"/clapCallbackReplay/{case}"
    try:
        if processor != "gain-filter-delay" or channels != 2:
            raise ValueError("The retained CLAP cases cover the fixed stereo gain, filter and delay graph.")
        verifier = import_module("replay-basic-graph-callback")
        replayed, _ = verifier.replay(case, directory)
        observation = replayed["observation"]
        if observation["sampleRateHz"] != rate:
            raise ValueError("The recorded sample rate differs from the requested rate.")
    except (KeyError, OSError, TypeError, ValueError) as error:
        return {"status": "refused", "findings": [{
            "code": "clap-callback-replay-mismatch", "targetId": binding["targetId"],
            "pointer": pointer, "cause": str(error),
        }]}
    return {
        "status": "replayed-retained-capture", "scope": observation["scope"],
        "graphBindingScope": "matched-reference-configuration",
        "selectedGraphDocumentSha256": binding["documentSha256"],
        "sampleRateHz": rate, "channels": channels, "sourceIdentities": replayed["sourceIdentities"],
        "identityScope": replayed["identityScope"], "captureIdentity": observation["trace"],
        "pcmComparison": observation["pcmComparison"], "callbackTiming": observation["callbackTiming"],
    }


def clap_callback_replay_requirement(cases, required, target):
    findings = []
    blocked = False
    for case in required:
        replay = cases.get(case)
        if replay is not None and replay["status"] == "replayed-retained-capture":
            continue
        if replay is not None and replay["status"] == "refused":
            blocked = True
            findings.extend(replay["findings"])
        else:
            findings.append({"code": "clap-callback-replay-unavailable", "targetId": target,
                             "pointer": f"/clapCallbackReplay/{case}",
                             "cause": "The requested retained capture needs a matching replay result."})
    return {"status": "blocked" if blocked else "requires-check" if findings else "replayed-retained-captures",
            "requiredCases": list(required), "findings": findings}


def check_sustained_sidechain(source, directory, native_report, *, prepared_path=None, saved_graph_id=None):
    target = saved_graph_id or "sidechain"
    try:
        verifier = import_module("replay-sidechain-daw-captures")
        evidence, files = verifier.replay(directory, native_report, sustained=True)
        runs = evidence["comparison"]["runs"]
        archive = {"sha256": sha256(source).hexdigest(), "byteLength": len(source)}
        if saved_graph_id is not None:
            saved_graph = verifier.compare_saved_graph(evidence, files, directory / "source", source, saved_graph_id)
        elif any(run["sourceArchive"] != archive for run in runs):
            raise ValueError("The capture source OSTFP differs from the project being opened.")
        rate = runs[0]["playback"]["sampleRateHz"]
        if prepared_path is not None and (
            prepared_path["id"] != (saved_graph_id or "mono-sidechain-compressor")
            or prepared_path["sampleRateHz"] != rate or prepared_path["channels"] != 2
        ):
            raise ValueError("The sustained evidence covers the stereo sidechain projection at its recorded rate.")
    except (AssertionError, KeyError, OSError, TypeError, ValueError, SdkError) as error:
        finding = {"code": "sustained-sidechain-evidence-mismatch", "targetId": target,
                   "pointer": "/sustainedSidechainReplay", "cause": str(error)}
        if isinstance(error, SdkError):
            finding.update(detailCode=error.diagnostic.code, detailPointer=error.pointer)
        return {"status": "refused", "findings": [finding]}
    return {"status": "replayed-retained-captures", "scope": evidence["scope"],
            "projectBindingScope": ("saved-graph-and-projected-inputs" if saved_graph_id is not None
                                    else "exact-source-archive-projection"),
            **({"savedGraph": saved_graph} if saved_graph_id is not None else {}),
            "hostIdentityScope": evidence["hostIdentityScope"], "sourceArchive": archive,
            "sampleRateHz": rate, "frames": runs[0]["playback"]["frames"],
            "fixtureRepeatCount": runs[0]["fixtureRepeatCount"],
            "strictCallbackActivity": evidence["strictCallbackActivity"],
            "hosts": {label: {"host": evidence["hosts"][label], "pcm": run["playback"],
                              "callbackTiming": run["callbackPeriodBudget"],
                              "callbackActivity": run["wholeCallbackActivity"]}
                      for label, run in zip(("primary", "peer"), runs, strict=True)}}


def with_sustained_sidechain(source, opening, evidence_paths, requirement, *, saved_graph_id=None):
    edition_blocked = opening["operations"]["read"]["status"] == "blocked"
    if not evidence_paths:
        replay = {"status": "not-supplied"}
    elif edition_blocked:
        replay = {"status": "not-checked", "reason": "edition-unreadable"}
    else:
        replay = check_sustained_sidechain(source, *evidence_paths, prepared_path=opening.get("preparedPath"),
                                           saved_graph_id=saved_graph_id)
    result = {**opening, "sustainedSidechainReplay": replay}
    if not requirement:
        return result

    findings = []
    status = replay["status"]
    if edition_blocked:
        status = "blocked"
        findings.append({"code": "edition-unreadable", "targetId": saved_graph_id or "sidechain",
                         "pointer": "/operations/read", "cause": "The receiving project cannot be read."})
    elif status == "refused":
        status = "blocked"
        findings = replay["findings"]
    elif status == "not-supplied":
        status = "requires-check"
        findings.append({"code": "sustained-sidechain-evidence-unavailable", "targetId": "sidechain",
                         "pointer": "/sustainedSidechainReplay", "cause": "Supply the retained pair and native report."})
    elif requirement == "zero-callback-activity" and replay["strictCallbackActivity"]["status"] == "refused":
        status = "blocked"
        for label, outcome in replay["strictCallbackActivity"]["hosts"].items():
            if outcome == "unmet":
                location = f"/sustainedSidechainReplay/hosts/{label}/callbackActivity"
                finding = {"code": "sustained-sidechain-callback-activity-observed", "targetId": "sidechain",
                           "pointer": location,
                           "cause": "The retained capture recorded resource activity during a callback window."}
                spans = replay["hosts"][label]["callbackActivity"].get("activeSpans", [])
                if spans:
                    finding.update(detailPointer=f"{location}/activeSpans/0", firstCallback=spans[0])
                findings.append(finding)

    operations = dict(opening["operations"])
    if status == "blocked" and operations.get("realTime", {}).get("status") != "blocked":
        operations["realTime"] = {"status": "blocked", "reason": findings[0]["code"]}
    elif operations.get("realTime", {}).get("status") not in ("blocked", "requires-check"):
        operations["realTime"] = {"status": "requires-check", "reason": (
            "sustained-sidechain-evidence-unavailable" if status == "requires-check"
            else "requested-host-callback-unverified"
        )}
    return {**result, "operations": operations,
            "sustainedSidechainRequirement": {"status": status, "policy": requirement, "findings": findings}}


def with_runtime(source, limits, opening, args, *, external_assets=None):
    # The standalone C ABI examples do not depend on ostf_sdk.
    sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "sdk/portable-dsp/examples/c-api"))
    from portable_dsp_runtime_inventory import check_endpoint, check_runtime

    edition_blocked = opening["operations"]["read"]["status"] == "blocked"
    binding = None
    if args.graph_id is not None and not edition_blocked:
        from native_dsp_preflight import check_graph
        binding = check_graph(source, limits, args.graph_id, args.processor, args.client_rate, args.channels,
                              external_assets=external_assets)
    graph_blocked = binding is not None and binding["status"] != "matched-configuration"
    if edition_blocked or graph_blocked:
        reason = "edition-unreadable" if edition_blocked else "prepared-path-graph-unmatched"
        runtime = {"status": "not-checked", "reason": reason}
        endpoint = {"status": "not-checked", "reason": reason}
    else:
        runtime = check_runtime(args.library, args.processor)
        endpoint = check_endpoint(args.library, runtime, args.processor, args.client_rate, args.channels,
                                  args.endpoint_probe, args.endpoint_report,
                                  clap_module=getattr(args, "endpoint_clap_module", None))
    rate_policy = rate_preservation(endpoint, args.processor) if args.require_rate_preserving_endpoint else None
    callback_policy = callback_requirement(endpoint, args.processor) if args.require_reference_callback else None
    playback = None
    if args.host_playback_report is not None:
        playback = check_host_playback(binding, args.processor, args.client_rate, args.channels,
                                       args.host_playback_report, args.host_executable, args.host_module)
    clap_replay = {
        case: check_clap_callback_replay(binding, args.processor, args.client_rate, args.channels, case, Path(path))
        for case, path in args.clap_callback_evidence
    }
    clap_policy = (clap_callback_replay_requirement(clap_replay, args.require_clap_callback_case, args.graph_id)
                   if args.require_clap_callback_case else None)
    if edition_blocked:
        real_time = {"status": "blocked", "reason": "edition-unreadable"}
    elif runtime["status"] == "blocked":
        real_time = {"status": "blocked", "reason": "prepared-native-path-unavailable"}
    elif graph_blocked:
        real_time = {"status": "blocked", "reason": "prepared-path-graph-unmatched"}
    elif callback_policy and callback_policy["status"] == "blocked":
        real_time = {"status": "blocked", "reason": "reference-callback-requirement-failed"}
    elif clap_policy and clap_policy["status"] == "blocked":
        real_time = {"status": "blocked", "reason": "clap-callback-replay-requirement-failed"}
    elif rate_policy and rate_policy["status"] != "observed-on-reference-endpoint":
        real_time = {"status": rate_policy["status"], "reason": rate_policy["finding"]["code"]}
    elif callback_policy and callback_policy["status"] == "requires-check":
        real_time = {"status": "requires-check", "reason": "reference-callback-evidence-unavailable"}
    elif clap_policy and clap_policy["status"] == "requires-check":
        real_time = {"status": "requires-check", "reason": "clap-callback-replay-evidence-unavailable"}
    else:
        real_time = {"status": "requires-check", "reason": "requested-host-callback-unverified"}
    return {
        **opening, "operations": {**opening["operations"], "realTime": real_time},
        "preparedPath": {"id": args.processor, "sampleRateHz": args.client_rate, "channels": args.channels,
                         "scope": "selected-project-graph" if binding is not None
                         else "runtime-probe-without-project-graph-binding"},
        "nativeRuntime": runtime, "referenceEndpoint": endpoint,
        **({"graphBinding": binding} if binding is not None else {}),
        **({"endpointRateRequirement": rate_policy} if rate_policy is not None else {}),
        **({"referenceCallbackRequirement": callback_policy} if callback_policy is not None else {}),
        **({"hostPlayback": playback} if playback is not None else {}),
        **({"clapCallbackReplay": clap_replay} if clap_replay else {}),
        **({"clapCallbackReplayRequirement": clap_policy} if clap_policy is not None else {}),
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", type=Path)
    parser.add_argument("--expected-archive-sha256", help="Archive SHA-256 from the earlier assessment")
    parser.add_argument("--score-overview", action="store_true", help="Include the separately verified Score overview")
    parser.add_argument("--asset", action="append", default=[], metavar="ID=FILE",
                        help="Caller-authorized local file for a Manifest external asset ID")
    parser.add_argument("--library", type=Path, help="Trusted local Portable DSP shared library")
    parser.add_argument("--processor", choices=("gain-filter-delay", "mono-sidechain-compressor"))
    parser.add_argument("--graph-id", help="Selected graph in the bound Portable DSP document")
    parser.add_argument("--client-rate", type=int, default=48000)
    parser.add_argument("--channels", type=int, default=2)
    parser.add_argument("--endpoint-probe", type=Path)
    parser.add_argument("--endpoint-report", type=Path)
    parser.add_argument("--endpoint-clap-module", type=Path,
                        help="Identify the CLAP module used by the endpoint report for the selected graph")
    parser.add_argument("--require-rate-preserving-endpoint", action="store_true",
                        help="Require a verified reference endpoint observation without shared-mode rate conversion")
    parser.add_argument("--require-reference-callback", action="store_true",
                        help="Require bounded reference timing and calibrated heap and process I/O observations")
    parser.add_argument("--host-playback-report", type=Path, help="Independent fixed graph output capture report")
    parser.add_argument("--host-executable", type=Path, help="Host executable identified in the playback report")
    parser.add_argument("--host-module", type=Path, help="DSP module identified in the playback report")
    parser.add_argument("--clap-callback-evidence", action="append", nargs=2, default=[], metavar=("CASE", "DIRECTORY"),
                        help="Recheck a recorded timeline, seek, loop or bypass capture")
    parser.add_argument("--require-clap-callback-case", action="append", choices=CLAP_CALLBACK_CASES, default=[],
                        help="Require the named retained capture to replay successfully")
    parser.add_argument("--sustained-sidechain-evidence", nargs=2, type=Path, metavar=("CAPTURE", "NATIVE_REPORT"),
                        help="Replay a sustained capture pair from this source OSTFP")
    parser.add_argument("--require-sustained-sidechain", choices=("replay", "zero-callback-activity"),
                        help="Require retained sustained PCM and timing, optionally with zero recorded activity")
    parser.add_argument("--sustained-sidechain-graph", metavar="GRAPH_ID",
                        help="Bind the sustained evidence to this graph in the OSTFP being opened.")
    args = parser.parse_args()
    asset_paths = {}
    for value in args.asset:
        asset_id, separator, file_path = value.partition("=")
        if not separator or not asset_id or not file_path or asset_id in asset_paths:
            parser.error("Pass one --asset ID=FILE per Manifest asset ID.")
        asset_paths[asset_id] = Path(file_path)
    if (args.expected_archive_sha256 is not None or asset_paths) and not re.fullmatch(
            r"[a-f0-9]{64}", args.expected_archive_sha256 or ""):
        parser.error("Supply --expected-archive-sha256 from the earlier assessment.")
    if args.sustained_sidechain_graph is not None and not args.sustained_sidechain_evidence:
        parser.error("--sustained-sidechain-graph requires the capture and native report.")
    if (args.library is None) != (args.processor is None):
        parser.error("--library and --processor must be supplied together.")
    if args.graph_id is not None and args.library is None:
        parser.error("--graph-id requires --library and --processor.")
    if args.require_rate_preserving_endpoint and args.library is None:
        parser.error("--require-rate-preserving-endpoint requires --library and --processor.")
    if args.require_reference_callback and args.graph_id is None:
        parser.error("--require-reference-callback requires a selected graph via --graph-id.")
    playback_paths = (args.host_playback_report, args.host_executable, args.host_module)
    if any(playback_paths) and (not all(playback_paths) or args.graph_id is None):
        parser.error("Host playback evidence requires its report, executable, module and a selected graph.")
    if (args.clap_callback_evidence or args.require_clap_callback_case) and args.graph_id is None:
        parser.error("CLAP callback replay requires a selected graph.")
    cases = [case for case, _ in args.clap_callback_evidence]
    if any(case not in CLAP_CALLBACK_CASES for case in cases) or len(set(cases)) != len(cases):
        parser.error("Supply at most one directory for each of timeline, seek, loop and bypass.")
    if len(set(args.require_clap_callback_case)) != len(args.require_clap_callback_case):
        parser.error("Each required CLAP callback case must appear once.")
    if (args.endpoint_probe is None) != (args.endpoint_report is None) or (
            args.endpoint_report is not None and args.library is None):
        parser.error("An endpoint report requires its probe and native library.")
    if args.endpoint_clap_module is not None and (args.endpoint_report is None or args.graph_id is None):
        parser.error("--endpoint-clap-module requires an endpoint report and a selected graph.")
    if not 1 <= args.client_rate <= 768000 or not 1 <= args.channels <= 32:
        parser.error("Invalid client sample rate or channel width.")
    limits = OstfpLimits(max_archive_bytes=2_000_000, max_expanded_bytes=2_000_000, max_members=32)
    with args.project.open("rb") as file:
        source = file.read(limits.max_archive_bytes + 1)
    assets = {}
    if len(source) <= limits.max_archive_bytes:
        if args.expected_archive_sha256 is not None and sha256(source).hexdigest() != args.expected_archive_sha256:
            refuse_input("SDK.STALE_ARTIFACT", "archive", "/originalIdentity/sha256",
                         "The archive changed since the previous assessment.")
        def refuse_asset(code, target_id, pointer, cause):
            assessment = preflight_edition_ostfp(source, limits, include_score_overview=args.score_overview)
            refuse_input(code, target_id, pointer, cause, assessment_without_assets=assessment)

        remaining = limits.max_expanded_bytes
        for asset_id, file_path in asset_paths.items():
            pointer = f"/suppliedAssets/{len(assets)}"
            if len(assets) == limits.max_members:
                refuse_asset("SDK.RESOURCE_LIMIT", asset_id, pointer,
                             "The host-supplied files exceed the assessment limits.")
            try:
                with file_path.open("rb") as file:
                    payload = file.read(remaining + 1)
            except OSError:
                refuse_asset("SDK.UNRESOLVED_RESOURCE", asset_id, pointer, "The host-supplied file could not be read.")
            if len(payload) > remaining:
                refuse_asset("SDK.RESOURCE_LIMIT", asset_id, pointer,
                             "The host-supplied files exceed the assessment limits.")
            remaining -= len(payload)
            assets[asset_id] = payload
    opening = preflight_edition_ostfp(source, limits, external_assets=assets,
                                     include_score_overview=args.score_overview)
    if args.library is not None:
        opening = with_runtime(source, limits, opening, args, external_assets=assets)
    if args.sustained_sidechain_evidence or args.require_sustained_sidechain:
        opening = with_sustained_sidechain(source, opening, args.sustained_sidechain_evidence,
                                         args.require_sustained_sidechain,
                                         saved_graph_id=args.sustained_sidechain_graph)
    print(json.dumps(opening, indent=2))
