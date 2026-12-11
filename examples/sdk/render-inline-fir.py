from pathlib import Path
import struct
import sys

from ostf_sdk import OstfpLimits, inspect_ostfp
from ostf_sdk.rendering import render_portable_dsp_serial

path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("serial-inline-fir.ostfp")
project = inspect_ostfp(path.read_bytes(),
                        OstfpLimits(max_archive_bytes=65536, max_expanded_bytes=65536, max_members=8))
result = render_portable_dsp_serial(project, "fir", struct.pack("<d", 1), dict(
    channels=1, sampleRateHz=48000, includeTail=True, maxFrames=3, maxNodeSamples=9, maxDelaySamples=3,
))
if result["status"] != "complete":
    raise ValueError(result["failure"])
print(list(struct.unpack(f"<{result['completedFrames']}d", result["output"].copy_bytes())))
