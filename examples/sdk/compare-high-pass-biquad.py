# SPDX-License-Identifier: MIT
"""Compare an installed Portable DSP high-pass with the existing OSTF Serial Biquad."""

from argparse import ArgumentParser
from array import array
import hashlib
from io import BytesIO
import json
from pathlib import Path
import struct
import sys
from zipfile import ZipFile

from ostf_sdk import (OstfpLimits, inspect_native_ostfp_candidate, migrate_draft_ostfp_to_candidate,
                      migrate_ostfp_to_native_draft, render_portable_dsp_serial)


STANDALONE = Path(__file__).resolve().parents[2] / "sdk/portable-dsp/examples/c-api"
sys.path.insert(0, str(STANDALONE))
from portable_dsp_biquad import Biquad, design_first_order_high_pass


SAMPLE_RATE = 48000
CHANNELS = 2
FRAMES = 4800
COEFFICIENT_NAMES = ("b0", "b1", "b2", "a1", "a2")
LIMITS = OstfpLimits(max_archive_bytes=65536, max_expanded_bytes=65536, max_members=12)


def bind_high_pass(coefficients):
    """Create a measured 6.0 project from the published Biquad example through SDK migration."""
    source = Path(__file__).with_name("serial-biquad.ostfp")
    with ZipFile(source) as template:
        manifest = json.loads(template.read("manifest.json"))
        descriptor = next(doc for doc in manifest["documents"] if doc["role"] == "dsp")
        path = descriptor["path"]
        document = json.loads(template.read(path))
        graph, = document["graphs"]
        graph["name"] = "Stereo first-order high-pass"
        graph["channels"] = graph["inputs"][0]["channels"] = graph["nodes"][0]["channels"] = CHANNELS
        graph["tailFrames"] = 0
        graph["nodes"][0].update(zip(COEFFICIENT_NAMES, coefficients, strict=True))
        data = json.dumps(document, separators=(",", ":")).encode()
        descriptor["sha256"] = hashlib.sha256(data).hexdigest()
        changes = {path: data, "manifest.json": json.dumps(manifest, separators=(",", ":")).encode()}
        package = BytesIO()
        with ZipFile(package, "w") as result:
            for member in template.infolist():
                result.writestr(member, changes[member.filename] if member.filename in changes else template.read(member))
    draft = migrate_ostfp_to_native_draft(package.getvalue(), LIMITS)
    return migrate_draft_ostfp_to_candidate(draft.output.copy_bytes(), LIMITS).output.copy_bytes()


def compare(library):
    coefficients = design_first_order_high_pass(library, sample_rate_hz=SAMPLE_RATE, cutoff_hz=20)
    project = bind_high_pass(coefficients)
    input_samples = array("f", [.25, -.125]) * FRAMES
    native_samples = input_samples[:]
    with Biquad(library, sample_rate_hz=SAMPLE_RATE, max_block_frames=257,
                channels=CHANNELS, coefficients=coefficients) as stream:
        for offset in range(0, len(native_samples), 257 * CHANNELS):
            stream.process(memoryview(native_samples)[offset:offset + 257 * CHANNELS])
    input_f64 = struct.pack(f"<{len(input_samples)}d", *input_samples)
    inspection = inspect_native_ostfp_candidate(project, LIMITS)
    result = render_portable_dsp_serial(inspection, "filter", input_f64, {
        "channels": CHANNELS, "sampleRateHz": SAMPLE_RATE, "includeTail": False,
        "maxFrames": FRAMES, "maxNodeSamples": FRAMES * CHANNELS, "maxDelaySamples": 0,
    })
    if result["status"] != "complete" or result["completedFrames"] != FRAMES:
        raise RuntimeError("The OSTF serial renderer did not finish the comparison.")
    output_f64 = result["output"].copy_bytes()
    native_f32 = struct.pack(f"<{len(native_samples)}f", *native_samples)
    if native_f32 != struct.pack(f"<{len(native_samples)}f", *struct.unpack(f"<{len(native_samples)}d", output_f64)):
        raise RuntimeError("Native and OSTF serial samples differ after rounding to Float32.")
    report = {
        "sampleRateHz": SAMPLE_RATE, "frames": FRAMES, "channels": CHANNELS, "cutoffHz": 20,
        "lastSamples": list(native_samples[-CHANNELS:]),
        "float32Sha256": hashlib.sha256(native_f32).hexdigest(),
    }
    return report, project, input_f64, output_f64


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("library", type=Path, help="Installed Portable DSP shared library")
    parser.add_argument("--output-directory", type=Path, help="Unused directory for the comparison artifacts")
    options = parser.parse_args()
    report, project, input_f64, output_f64 = compare(options.library)
    if options.output_directory is not None:
        options.output_directory.mkdir()
        for file, data in (("filter.ostfp", project), ("source.f64le", input_f64), ("output.f64le", output_f64)):
            (options.output_directory / file).write_bytes(data)
    print(json.dumps(report))


if __name__ == "__main__":
    main()
