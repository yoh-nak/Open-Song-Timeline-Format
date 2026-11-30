"""Measure two installed SDK renderers against the Portable DSP absolute error bound."""
import base64
from decimal import Decimal, localcontext
from hashlib import sha256
import json
import math
from pathlib import Path
import platform
import struct
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from check_tanh_reference import decimal_tanh


def measure(pcm, expected, tolerance):
    if len(pcm) != len(expected) * 8:
        raise ValueError("Output length differs from the complete stereo input")
    peak, worst = Decimal(0), 0
    with localcontext() as context:
        context.prec = 100
        for i, ((actual,), target) in enumerate(zip(struct.iter_unpack("<d", pcm), expected)):
            if not math.isfinite(actual):
                raise ValueError(f"Nonfinite output at sample {i}")
            error = abs(Decimal.from_float(actual) - target)
            if error > peak:
                peak, worst = error, i
    if peak > tolerance:
        raise ValueError(f"tanh error {peak} at sample {worst} exceeds {tolerance}")
    return {"maxAbsoluteError": format(peak, ".12E"), "frameAtMaximum": worst // 2,
            "channelAtMaximum": worst % 2, "pcmSha256": sha256(pcm).hexdigest()}


def main():
    node, entry, python_path = sys.argv[1:]
    sys.path.insert(0, str(Path(python_path).resolve()))
    import ostf_sdk as sdk
    if not sdk.__file__ or Path(sdk.__file__).resolve().parent != Path(python_path).resolve() / "ostf_sdk":
        raise RuntimeError("The selected Python SDK did not load")
    archive = ROOT / "examples/sdk/serial-tanh.ostfp"
    archive_bytes = archive.read_bytes()
    width, denominator = 1024, 128
    # Each frame supplies opposite signs to the two channels on the same sample clock.
    samples, expected = bytearray(), []
    for i in range(-width, width + 1):
        x = i / denominator
        samples.extend(struct.pack("<2d", x, -x))
        y = decimal_tanh(x)
        expected.extend((y, y.copy_negate()))
    frames = 2 * width + 1
    tolerance = Decimal.from_float(2.0**-48)
    js = json.loads(subprocess.run([node, ROOT / "tools/render_tanh_probe.mjs", entry, archive],
                                   input=samples, stdout=subprocess.PIPE, check=True).stdout)
    js_pcm = base64.b64decode(js.pop("pcm"), validate=True)
    project = sdk.inspect_ostfp(archive_bytes, sdk.OstfpLimits(max_archive_bytes=65536,
                                max_expanded_bytes=65536, max_members=8))
    options = dict(sampleRateHz=48000, channels=2, includeTail=False, maxFrames=frames,
                   maxNodeSamples=frames * 2, maxDelaySamples=0)
    output = sdk.render_portable_dsp_serial(project, "soft", samples, options)
    if output["status"] != "complete" or output["completedFrames"] != frames:
        raise ValueError(f"Incomplete Python output: {output['failure']}")
    py_pcm = output["output"].copy_bytes()
    report = {"graphId": "soft", "projectSha256": sha256(archive_bytes).hexdigest(),
              "inputSha256": sha256(samples).hexdigest(), "inputRange": [-8, 8], "step": "1/128",
              "frames": frames, "channels": 2, "sampleRateHz": 48000, "sampleFormat": "float64le",
              "reference": "100-digit decimal evaluation of (exp(2*abs(x))-1)/(exp(2*abs(x))+1) with restored sign",
              "absoluteTolerance": str(tolerance), "samePcmBytes": js_pcm == py_pcm,
              "javascript": {**js, **measure(js_pcm, expected, tolerance)},
              "python": {"sdkVersion": sdk.SDK_VERSION, "python": sys.version, "platform": platform.platform(),
                         **measure(py_pcm, expected, tolerance)}}
    print(json.dumps(report, ensure_ascii=True))


if __name__ == "__main__":
    main()
