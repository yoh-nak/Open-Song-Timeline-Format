# SPDX-License-Identifier: MIT
"""Replay a product-neutral capability check and two offline DSP reference graphs."""

from hashlib import sha256
import json
from pathlib import Path
import struct

from ostf_sdk import (SDK_VERSION, OstfpLimits, SdkError, check_implementation_offer, describe_capabilities,
                      inspect_ostfp, render_portable_dsp_serial, select_offer)


EXAMPLES = Path(__file__).resolve().parent
LIMITS = OstfpLimits(max_archive_bytes=1_000_000, max_expanded_bytes=1_000_000, max_members=25)


def check_offer_workflows(path):
    fixture = json.loads(path.read_bytes())
    source = json.dumps(fixture["profile"], separators=(",", ":"), ensure_ascii=False).encode("utf-8")
    results = []
    for case in fixture["cases"]:
        request = {"requirements": [fixture["requirements"][key] for key in case["require"]],
                   "limits": case.get("limits", {})}
        selection = select_offer(source, 1_000_000, request)
        assessment = check_implementation_offer(source, 1_000_000, case["inspect"], request)
        if (selection["selectedOfferId"] != case["selected"] or assessment["status"] != case["status"]
                or list(assessment["findings"]) != case["findings"]
                or any(result["original"].copy_bytes() != source for result in (selection, assessment))):
            raise AssertionError(case["id"])
        results.append({"id": case["id"], "selectedOfferId": selection["selectedOfferId"],
                        "assessedOfferId": assessment["offer"]["id"], "status": assessment["status"],
                        "findings": assessment["findings"]})
    return {"profileSha256": sha256(source).hexdigest(), "cases": results}


def run():
    fixture = json.loads((EXAMPLES / "adoption-vectors.json").read_bytes())
    requirement = dict(fixture["profile"])
    offer_id = requirement.pop("offerId")
    status = requirement.pop("expectedStatus")
    code = requirement.pop("expectedFinding")
    profile = describe_capabilities()
    outcome = select_offer(profile, 1_000_000, {"requirements": [requirement]})
    offer = next(row for row in outcome["assessments"] if row["offerId"] == offer_id)
    if offer["status"] != status or not any(item["code"] == code for item in offer["findings"]):
        raise AssertionError(offer)
    refusals = []
    for field, value, expected in (
        ("moduleVersion", "9.0.0", "module-version-not-in-offer"),
        ("version", "9.0.0", "claim-not-in-offer"),
        ("action", "edit", "claim-not-in-offer"),
    ):
        result = select_offer(profile, 1_000_000, {"requirements": [{**requirement, field: value}]})
        assessed = next(row for row in result["assessments"] if row["offerId"] == offer_id)
        if (result["selectedOfferId"] is not None or assessed["status"] != "unsupported"
                or not any(row["code"] == expected for row in assessed["findings"])):
            raise AssertionError(assessed)
        refusals.append({"requirementField": field, "value": value, "assessment": assessed})
    evidence = []
    dsp = fixture["offlineDsp"]
    for case in dsp["cases"]:
        project = inspect_ostfp((EXAMPLES / case["project"]).read_bytes(), LIMITS)
        channels = case["channels"]
        samples = dsp["input"] if channels == 2 else dsp["input"][::2]
        input_bytes = struct.pack(f"<{len(samples)}d", *samples)
        expected = struct.pack(f"<{len(case['output'])}d", *case["output"])
        options = {"channels": channels, "sampleRateHz": dsp["sampleRateHz"], "includeTail": case["includeTail"],
                   "maxFrames": len(expected) // (channels * 8), "maxNodeSamples": 64, "maxDelaySamples": 8}
        result = render_portable_dsp_serial(project, case["graphId"], input_bytes, options)
        output = result["output"].copy_bytes()
        if (result["status"] != "complete" or result["compensationFrames"] != case["compensationFrames"]
                or output != expected):
            raise AssertionError(case["graphId"])
        try:
            render_portable_dsp_serial(project, case["graphId"], input_bytes, {**options, "sampleRateHz": 44100})
        except SdkError as error:
            if error.diagnostic.code != "SDK.INVALID_ARGUMENT":
                raise
            refusal = {"code": error.diagnostic.code, "path": error.pointer, "cause": error.diagnostic.message}
        else:
            raise AssertionError("The graph accepted a mismatched sample rate.")
        evidence.append({"targetId": case["graphId"], "frames": len(output) // (channels * 8),
                         "outputSha256": sha256(output).hexdigest(),
                         "refusal": refusal})
    report = {"version": 1, "sdkVersion": SDK_VERSION, "offer": offer, "offerRefusals": refusals, "offlineDsp": evidence}
    if "offerWorkflows" in fixture:
        report["offerWorkflows"] = check_offer_workflows(EXAMPLES / fixture["offerWorkflows"])
    return report


if __name__ == "__main__":
    print(json.dumps(run(), ensure_ascii=False))
