# SPDX-License-Identifier: MIT
"""Check the prerequisites of a named prepared C ABI processing path."""

import ctypes

from check_wasapi_observation import CLAP_FIXTURE, CLAP_SIDECHAIN_FIXTURE, FIXTURES, REPORT_LIMIT, identify, load_json, verify
from portable_dsp_native import ABI_VERSION


PROCESSOR_EXPORTS = {
    "gain-filter-delay": {
        "gain_smoother": ("create", "process", "destroy"),
        "biquad": ("create", "process", "destroy"),
        "delay": ("create", "process", "destroy"),
    },
    "mono-sidechain-compressor": {
        "compressor": ("create", "process_sidechain", "destroy"),
    },
}


def check_runtime(library_path, processor):
    findings = []
    result = {"status": "blocked", "abiVersion": None, "requiredAbiVersion": ABI_VERSION,
              "libraryIdentity": None, "capabilityIds": [], "findings": findings}
    step = "/nativeRuntime/libraryIdentity"
    try:
        library_path = library_path.resolve(strict=True)
        result["libraryIdentity"] = identify(library_path)
        library = ctypes.CDLL(str(library_path))
        step = "/nativeRuntime/abiVersion"
        version = library.portable_dsp_c_abi_version
        version.argtypes = []
        version.restype = ctypes.c_uint32
        result["abiVersion"] = version()
        if result["abiVersion"] != ABI_VERSION:
            findings.append({"code": "native-abi-version-mismatch", "targetId": processor,
                             "pointer": step, "cause": "The loaded library reports an incompatible C ABI version."})
            return result
        step = "/nativeRuntime/capabilityIds"
        capability = library.portable_dsp_c_capability_id
        capability.argtypes = [ctypes.c_size_t]
        capability.restype = ctypes.c_char_p
        for index in range(512):
            value = capability(index)
            if value is None:
                break
            identifier = value.decode("ascii")
            if not identifier or identifier in result["capabilityIds"]:
                raise ValueError("The capability list contains an empty or duplicated ID.")
            result["capabilityIds"].append(identifier)
        else:
            raise ValueError("The capability list did not terminate within 512 entries.")
        step = "/nativeRuntime/libraryIdentity"
        if identify(library_path) != result["libraryIdentity"]:
            raise ValueError("The library changed while its runtime data was read.")
    except (OSError, AttributeError, ValueError) as error:
        findings.append({"code": "native-runtime-inquiry-failed", "targetId": processor,
                         "pointer": step, "cause": str(error)})
        return result

    for identifier in FIXTURES[processor][2]:
        if identifier not in result["capabilityIds"]:
            findings.append({"code": "native-capability-missing", "targetId": identifier,
                             "pointer": "/nativeRuntime/capabilityIds", "cause": "The library did not advertise this capability."})
    for stage, suffixes in PROCESSOR_EXPORTS[processor].items():
        for suffix in suffixes:
            symbol = f"portable_dsp_c_{stage}_{suffix}"
            if not hasattr(library, symbol):
                findings.append({"code": "native-export-missing", "targetId": symbol,
                                 "pointer": "/nativeRuntime", "cause": "The required native entry point is absent."})
    if not findings:
        result["status"] = "available"
    return result


def check_endpoint(library_path, runtime, processor, rate, channels, probe, report_path, *, clap_module=None):
    if runtime["status"] != "available":
        return {"status": "not-checked", "reason": "native-runtime-blocked"}
    if report_path is None:
        return {"status": "not-supplied"}
    try:
        report = load_json(report_path, REPORT_LIMIT)
        if clap_module is None:
            verify(probe, library_path, report)
            identity = report["binaries"]["library"]
            expected_fixture = processor
            route = {}
        else:
            verify(probe, clap_module, report, reference_library=library_path)
            identity = report["binaries"]["referenceLibrary"]
            expected_fixture = {"gain-filter-delay": CLAP_FIXTURE,
                                "mono-sidechain-compressor": CLAP_SIDECHAIN_FIXTURE}[processor]
            route = {"format": "clap", "moduleIdentity": report["binaries"]["module"]}
        if identity != runtime["libraryIdentity"]:
            raise ValueError("The receipt and the runtime inquiry refer to different library bytes.")
        if report["fixture"] != expected_fixture:
            raise ValueError("The receipt covers a different processor path.")
        summary = report["assessment"]
        if summary["endpoint"] == "not-run":
            return {"status": "not-run", "reason": summary["reason"]}
        observed = report["observation"]
        if (observed["sampleRateHz"], observed["channels"]) != (rate, channels):
            raise ValueError("The receipt covers a different sample rate or channel width.")
        if "endpointMixRateHz" in observed:
            rate_binding = {"clientSampleRateHz": rate, "mixSampleRateHz": observed["endpointMixRateHz"],
                            "sharedModeConversion": observed["sharedModeRateConversion"],
                            "blockFramesRange": [observed["minBlockFrames"], observed["maxBlockFrames"]]}
        else:
            rate_binding = {"clientSampleRateHz": rate}
        return {"status": "reference-observation", **route, "hostIdentity": report["binaries"]["probe"],
                "environment": report["environment"], "renderBlocks": observed["renderBlocks"],
                "rateBinding": rate_binding,
                "timing": summary["timing"], "remainingChecks": summary["remainingChecks"],
                **{key: summary[key] for key in ("ioActivity", "heapActivity") if key in summary}}
    except (OSError, KeyError, TypeError, ValueError) as error:
        return {"status": "refused", "finding": {"code": "endpoint-evidence-mismatch", "targetId": processor,
                                               "pointer": "/referenceEndpoint", "cause": str(error)}}
