from pathlib import Path
import struct

from ostf_sdk import OstfpLimits, inspect_ostfp, render_portable_dsp_serial

project = inspect_ostfp(Path(__file__).with_name("serial-hard-clip.ostfp").read_bytes(),
                        OstfpLimits(max_archive_bytes=65536, max_expanded_bytes=65536, max_members=8))
frame = struct.pack("<2d", 0.75, -0.75)
result = render_portable_dsp_serial(project, "clip", frame, dict(
    channels=2, sampleRateHz=48000, includeTail=False, maxFrames=1, maxNodeSamples=2, maxDelaySamples=0,
))
if result["status"] != "complete":
    raise ValueError(result["failure"])
print(*struct.unpack("<2d", result["output"].copy_bytes()))  # 0.625 -0.625
