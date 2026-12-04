from pathlib import Path
import struct
import sys

from ostf_sdk import OstfpLimits, inspect_ostfp, render_portable_dsp_serial

path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("serial-wav-fir.ostfp")
project = inspect_ostfp(path.read_bytes(),
                        OstfpLimits(max_archive_bytes=65536, max_expanded_bytes=65536, max_members=24))
for graph in sys.argv[2:] or ("mono-shared", "parallel"):
    result = render_portable_dsp_serial(project, graph, struct.pack("<2d", 1, -1), dict(
        channels=2, sampleRateHz=48000, includeTail=True, maxFrames=3, maxNodeSamples=18, maxDelaySamples=6,
    ))
    if result["status"] != "complete":
        raise ValueError(result["failure"])
    output = result["output"].copy_bytes()
    print(graph, [value for value, in struct.iter_unpack("<d", output)])
