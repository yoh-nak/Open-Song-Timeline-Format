from pathlib import Path
import struct

from ostf_sdk import OstfpLimits, inspect_ostfp, render_portable_dsp_serial

project = inspect_ostfp(Path(__file__).with_name("serial-biquad.ostfp").read_bytes(),
                        OstfpLimits(max_archive_bytes=65536, max_expanded_bytes=65536, max_members=8))
result = render_portable_dsp_serial(project, "filter", struct.pack("<2d", 1, 0), dict(
    channels=1, sampleRateHz=48000, includeTail=True, maxFrames=6, maxNodeSamples=6, maxDelaySamples=0,
))
if result["status"] != "complete":
    raise ValueError(result["failure"])
print(list(struct.unpack(f"<{result['completedFrames']}d", result["output"].copy_bytes())))
