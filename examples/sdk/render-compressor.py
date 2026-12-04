from pathlib import Path
import struct

from ostf_sdk import OstfpLimits, inspect_ostfp, render_portable_dsp_serial

project = inspect_ostfp(Path(__file__).with_name("serial-compressor.ostfp").read_bytes(),
                        OstfpLimits(max_archive_bytes=65536, max_expanded_bytes=65536, max_members=8))
samples = struct.pack("<8d", 0.25, 0.125, 4, -2, 0.5, -2, 0.25, -0.125)
result = render_portable_dsp_serial(project, "compress", samples, dict(
    channels=2, sampleRateHz=48000, includeTail=False, maxFrames=4, maxNodeSamples=8, maxDelaySamples=0,
))
if result["status"] != "complete":
    raise ValueError(result["failure"])
for left, right in struct.iter_unpack("<2d", result["output"].copy_bytes()):
    print(left, right)
