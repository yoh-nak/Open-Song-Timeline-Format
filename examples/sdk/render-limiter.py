from pathlib import Path
import struct
import sys

from ostf_sdk import OstfpLimits, inspect_ostfp, render_portable_dsp_serial

project = inspect_ostfp(Path(__file__).with_name("serial-limiter.ostfp").read_bytes(),
                        OstfpLimits(max_archive_bytes=65536, max_expanded_bytes=65536, max_members=8))
lookahead = sys.argv[1:] == ["--lookahead"]
samples = (0.5, 0.25, 0, -4, 2, 0.5, 0, 0.25) if lookahead else (2, 0.5, 0.5, -0.25, 0.25, -4)
input_pcm = struct.pack(f"<{len(samples)}d", *samples)
result = render_portable_dsp_serial(project, "lookahead" if lookahead else "linked", input_pcm, dict(
    channels=2, sampleRateHz=48000, includeTail=lookahead, maxFrames=6 if lookahead else 3,
    maxNodeSamples=12 if lookahead else 6, maxDelaySamples=10 if lookahead else 0,
))
if result["status"] != "complete":
    raise ValueError(result["failure"])
print("compensationFrames", result["compensationFrames"])
for left, right in struct.iter_unpack("<2d", result["output"].copy_bytes()):
    print(left, right)
