# SPDX-License-Identifier: MIT
"""Compare a native Portable DSP filter design with a saved OSTF Serial Biquad."""

from argparse import ArgumentParser
from array import array
import hashlib
from io import BytesIO
import json
from math import log10, sin, tau
from pathlib import Path
import struct
import sys
from zipfile import ZipFile

from ostf_sdk import (OstfpLimits, inspect_native_ostfp_candidate, migrate_draft_ostfp_to_candidate,
                      migrate_ostfp_to_native_draft, render_portable_dsp_serial)


STANDALONE = Path(__file__).resolve().parents[2] / "sdk/portable-dsp/examples/c-api"
sys.path.insert(0, str(STANDALONE))
from portable_dsp_biquad import Biquad, design_band_pass, design_first_order_high_pass, design_notch, design_peaking_eq


SAMPLE_RATE = 48000
CHANNELS = 2
FRAMES = 4800
COEFFICIENT_NAMES = ("b0", "b1", "b2", "a1", "a2")
LIMITS = OstfpLimits(max_archive_bytes=65536, max_expanded_bytes=65536, max_members=12)


def bind_biquad(coefficients, name):
    """Create a measured 6.0 project from the published Biquad example through SDK migration."""
    source = Path(__file__).with_name("serial-biquad.ostfp")
    with ZipFile(source) as template:
        manifest = json.loads(template.read("manifest.json"))
        descriptor = next(doc for doc in manifest["documents"] if doc["role"] == "dsp")
        path = descriptor["path"]
        document = json.loads(template.read(path))
        graph, = document["graphs"]
        graph["name"] = name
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


def compare(library, *, filter_kind="high-pass"):
    if filter_kind == "notch":
        center, reference, quality = 60, 120, 1
        coefficients = design_notch(library, sample_rate_hz=SAMPLE_RATE, center_hz=center,
                                    quality_factor=quality)
        name = "Stereo notch"
        settings = {"centerHz": center, "referenceHz": reference, "qualityFactor": quality}
    elif filter_kind == "band-pass":
        center, reference, quality = 1200, 6000, 5
        coefficients = design_band_pass(library, sample_rate_hz=SAMPLE_RATE, center_hz=center,
                                        quality_factor=quality)
        name = "Stereo band-pass"
        settings = {"centerHz": center, "referenceHz": reference, "qualityFactor": quality}
    elif filter_kind == "peaking-eq":
        center, reference, quality, gain = 1200, 6000, 1, 6
        coefficients = design_peaking_eq(library, sample_rate_hz=SAMPLE_RATE, center_hz=center,
                                         quality_factor=quality, gain_db=gain)
        name = "Stereo peaking EQ"
        settings = {"centerHz": center, "referenceHz": reference, "qualityFactor": quality, "gainDb": gain}
    elif filter_kind == "high-pass":
        coefficients = design_first_order_high_pass(library, sample_rate_hz=SAMPLE_RATE, cutoff_hz=20)
        name = "Stereo first-order high-pass"
        input_samples = array("f", [.25, -.125]) * FRAMES
        settings = {"cutoffHz": 20}
    else:
        raise ValueError(f"Unknown filter: {filter_kind}")
    if filter_kind != "high-pass":
        input_samples = array("f", (.125 * sin(tau * frame * hz / SAMPLE_RATE)
                                    for frame in range(FRAMES) for hz in (center, reference)))
    project = bind_biquad(coefficients, name)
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
        "sampleRateHz": SAMPLE_RATE, "frames": FRAMES, "channels": CHANNELS, **settings,
        "lastSamples": list(native_samples[-CHANNELS:]),
        "float32Sha256": hashlib.sha256(native_f32).hexdigest(),
    }
    if filter_kind != "high-pass":
        # Each measurement window contains whole cycles of both test tones.
        window_frames = 2400 if filter_kind == "notch" else 480
        start = (FRAMES - window_frames) * CHANNELS
        measured = [10 * log10(sum(x * x for x in native_samples[start + channel::CHANNELS]) /
                               sum(x * x for x in input_samples[start + channel::CHANNELS]))
                    for channel in range(CHANNELS)]
        if filter_kind == "notch" and (measured[0] > -80 or abs(measured[1] + 1.597) > .01):
            raise RuntimeError(f"Unexpected notch response {measured} dB.")
        if filter_kind == "peaking-eq" and (abs(measured[0] - gain) > .001 or abs(measured[1]) > .5):
            raise RuntimeError(f"Unexpected peaking EQ response {measured} dB.")
        if filter_kind == "band-pass" and (abs(measured[0]) > .001 or abs(measured[1] + 28.1) > .1):
            raise RuntimeError(f"Unexpected band-pass response {measured} dB.")
        report["measuredGainDb"] = measured
    return report, project, input_f64, output_f64


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("library", type=Path, help="Installed Portable DSP shared library")
    filters = parser.add_mutually_exclusive_group()
    filters.add_argument("--peaking-eq", dest="filter_kind", action="store_const", const="peaking-eq",
                         help="Use the two-tone 1200 Hz, Q 1, +6 dB bell EQ example.")
    filters.add_argument("--notch", dest="filter_kind", action="store_const", const="notch",
                         help="Use the two-tone 60 Hz, Q 1 notch example.")
    filters.add_argument("--band-pass", dest="filter_kind", action="store_const", const="band-pass",
                         help="Use the two-tone 1200 Hz, Q 5 band-pass example.")
    parser.set_defaults(filter_kind="high-pass")
    parser.add_argument("--output-directory", type=Path, help="Unused directory for the comparison artifacts")
    options = parser.parse_args()
    report, project, input_f64, output_f64 = compare(options.library, filter_kind=options.filter_kind)
    if options.output_directory is not None:
        options.output_directory.mkdir()
        for file, data in (("filter.ostfp", project), ("source.f64le", input_f64), ("output.f64le", output_f64)):
            (options.output_directory / file).write_bytes(data)
    print(json.dumps(report))


if __name__ == "__main__":
    main()
