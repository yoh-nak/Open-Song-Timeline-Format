"""Exercise stored and migrated hard-clip graphs against one selected Python SDK."""
import json
from pathlib import Path
import struct
import sys

sys.path.insert(0, str(Path(sys.argv[1]).resolve()))
import ostf_sdk as sdk

expectation = sys.argv[2] if len(sys.argv) > 2 else "render"
assert expectation in ("render", "unsupported")
root = Path(__file__).resolve().parents[1]
fixture = json.loads((root / "sdk/fixtures/serial-hard-clip.json").read_bytes())
source = (root / fixture["project"]).read_bytes()
limits = sdk.OstfpLimits(max_archive_bytes=65536, max_expanded_bytes=65536, max_members=8)
fixed = sdk.inspect_ostfp(source, limits)
assert fixed.read_member("dsp.json").copy_bytes() == (root / "examples/sdk/serial-hard-clip.dsp.json").read_bytes()
draft = sdk.migrate_ostfp_to_native_draft(source, limits)
candidate = sdk.migrate_draft_ostfp_to_candidate(draft.output.copy_bytes(), limits)
current = sdk.inspect_native_ostfp_candidate(candidate.output.copy_bytes(), limits)
constants = {"-0": -0.0, "min-normal": sys.float_info.min, "-min-normal": -sys.float_info.min,
             "max-finite": sys.float_info.max, "infinity": float("inf")}


def pack(values):
    return b"".join(struct.pack("<d", constants[v] if isinstance(v, str) else v) for v in values)


for project in (fixed, current):
    for case in fixture["cases"]:
        sample_count = len(case["input"])
        options = dict(sampleRateHz=fixture["rate"], channels=fixture["channels"], includeTail=False,
                       maxFrames=sample_count // fixture["channels"], maxNodeSamples=sample_count, maxDelaySamples=0)
        try:
            result = sdk.render_portable_dsp_serial(project, fixture["graph"], pack(case["input"]), options)
        except sdk.SdkError as exc:
            assert expectation == "unsupported" and exc.diagnostic.code == "SDK.UNSUPPORTED_FORMAT", (case["name"], exc)
            continue
        assert expectation == "render", case["name"]
        assert result["status"] == ("partial" if "failure" in case else "complete"), case["name"]
        assert result["failure"] == case.get("failure"), case["name"]
        assert result["completedFrames"] == len(case["output"]) // fixture["channels"], case["name"]
        assert result["output"].copy_bytes() == pack(case["output"]), case["name"]
print(f"Python: {len(fixture['cases'])} cases across 2 DSP editions ({expectation}).")
