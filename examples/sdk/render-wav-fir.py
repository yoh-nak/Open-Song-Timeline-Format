from pathlib import Path
import struct

from ostf_sdk import OstfpLimits, inspect_ostfp, render_portable_dsp_serial

project = inspect_ostfp(Path(__file__).with_name("serial-wav-fir.ostfp").read_bytes(),
                        OstfpLimits(max_archive_bytes=65536, max_expanded_bytes=65536, max_members=10))
for graph in ("mono-shared", "parallel"):
    result = render_portable_dsp_serial(project, graph, struct.pack("<2d", 1, -1), dict(
        channels=2, sampleRateHz=48000, includeTail=True, maxFrames=2, maxNodeSamples=8, maxDelaySamples=4,
    ))
    if result["status"] != "complete":
        raise ValueError(result["failure"])
    output = result["output"].copy_bytes()
    print(graph, [value for value, in struct.iter_unpack("<d", output)])
