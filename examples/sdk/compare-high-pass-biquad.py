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
import wave
from zipfile import ZipFile, ZipInfo

from ostf_sdk import (OstfpLimits, inspect_native_ostfp_candidate, migrate_draft_ostfp_to_candidate,
                      migrate_ostfp_to_native_draft, render_portable_dsp_serial)


STANDALONE = Path(__file__).resolve().parents[2] / "sdk/portable-dsp/examples/c-api"
sys.path.insert(0, str(STANDALONE))
from pcm16_wav import write_pcm24_samples
from portable_dsp_biquad import (
    Biquad, design_band_pass, design_first_order_high_pass, design_high_shelf, design_low_shelf, design_notch,
    design_peaking_eq,
)


SAMPLE_RATE = 48000
CHANNELS = 2
FRAMES = 4800
COEFFICIENT_NAMES = ("b0", "b1", "b2", "a1", "a2")
LIMITS = OstfpLimits(max_archive_bytes=65536, max_expanded_bytes=65536, max_members=12)
AUDITION_LIMITS = OstfpLimits(max_archive_bytes=1048576, max_expanded_bytes=1048576, max_members=12)
AUDITION_FRAMES = 67584
AUDITION_ASSET = "assets/audition.wav"
AUDITION_RESOURCE = "audition-source"
PCM24_SCALE = 1 << 23


def replace_project_members(template, changes):
    package = BytesIO()
    with ZipFile(package, "w") as result:
        for member in template.infolist():
            name = member.filename
            result.writestr(member, changes[name] if name in changes else template.read(member))
        existing = set(template.namelist())
        for name, data in changes.items():
            if name not in existing:
                result.writestr(ZipInfo(name), data)
    return package.getvalue()


def bind_biquad(coefficients, name, *, gain=None):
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
        if gain is not None:
            graph["nodes"].append({"id": "level", "kind": "gain", "channels": CHANNELS, "gain": gain})
            output = next(edge for edge in graph["connections"] if edge["to"]["kind"] == "output")
            output["to"] = {"kind": "node", "id": "level", "port": "in"}
            graph["connections"].append({"from": {"kind": "node", "id": "level"}, "to": {"kind": "output"}})
        data = json.dumps(document, separators=(",", ":")).encode()
        descriptor["sha256"] = hashlib.sha256(data).hexdigest()
        changes = {path: data, "manifest.json": json.dumps(manifest, separators=(",", ":")).encode()}
        package = replace_project_members(template, changes)
    draft = migrate_ostfp_to_native_draft(package, LIMITS)
    return migrate_draft_ostfp_to_candidate(draft.output.copy_bytes(), LIMITS).output.copy_bytes()


def attach_audition_source(project, audio):
    def encode(value):
        return json.dumps(value, separators=(",", ":")).encode()

    digest = hashlib.sha256(audio).hexdigest()
    with ZipFile(BytesIO(project)) as template:
        manifest = json.loads(template.read("manifest.json"))
        score_path = manifest["score"]["path"]
        score = json.loads(template.read(score_path))
        score["resources"].append({"id": AUDITION_RESOURCE, "kind": "audio", "uri": AUDITION_ASSET, "sha256": digest})
        score_bytes = encode(score)
        score_digest = hashlib.sha256(score_bytes).hexdigest()
        manifest["score"]["sha256"] = score_digest

        descriptor = next(doc for doc in manifest["documents"] if doc["role"] == "dsp")
        dsp_path = descriptor["path"]
        dsp = json.loads(template.read(dsp_path))
        dsp["score"]["sha256"] = score_digest
        dsp_bytes = encode(dsp)
        descriptor["sha256"] = hashlib.sha256(dsp_bytes).hexdigest()
        manifest["assets"].append({"id": "audition", "path": AUDITION_ASSET, "purpose": "audioSource",
                                   "sha256": digest, "sizeBytes": len(audio), "mediaType": "audio/wav"})
        manifest["bindings"].append({"assetId": "audition", "documentPath": score_path,
                                     "resourceKind": "coreResource", "resourceId": AUDITION_RESOURCE})
        return replace_project_members(template, {"manifest.json": encode(manifest), score_path: score_bytes,
                                                   dsp_path: dsp_bytes, AUDITION_ASSET: audio})


def audition_pcm24(data):
    with wave.open(BytesIO(data), "rb") as source:
        if source.getparams()[:4] != (CHANNELS, 3, SAMPLE_RATE, AUDITION_FRAMES):
            raise ValueError("Expected the 67584-frame stereo PCM24 audition at 48 kHz.")
        pcm = source.readframes(AUDITION_FRAMES)
    if len(pcm) != AUDITION_FRAMES * CHANNELS * 3:
        raise ValueError("The audition PCM is truncated.")
    return [int.from_bytes(pcm[i:i + 3], "little", signed=True) for i in range(0, len(pcm), 3)]


def compare_audition(library, source_wave, reference_wave):
    coefficients = design_first_order_high_pass(library, sample_rate_hz=SAMPLE_RATE, cutoff_hz=880)
    project = attach_audition_source(bind_biquad(coefficients, "Audition high-pass and gain", gain=0.5), source_wave)
    inspection = inspect_native_ostfp_candidate(project, AUDITION_LIMITS)
    source = inspection.resolve_resource(inspection.score_path, "coreResource", AUDITION_RESOURCE).copy_bytes()
    if source != source_wave:
        raise RuntimeError("The saved audition WAV differs from the source.")
    samples = audition_pcm24(source)
    input_f64 = struct.pack(f"<{len(samples)}d", *(sample / PCM24_SCALE for sample in samples))
    result = render_portable_dsp_serial(inspection, "filter", input_f64, {
        "channels": CHANNELS, "sampleRateHz": SAMPLE_RATE, "includeTail": False,
        "maxFrames": AUDITION_FRAMES, "maxNodeSamples": AUDITION_FRAMES * CHANNELS * 2, "maxDelaySamples": 0,
    })
    if result["status"] != "complete" or result["completedFrames"] != AUDITION_FRAMES:
        raise RuntimeError(f"The OSTF serial renderer did not finish the audition: {result.get('failure')}")
    output_f64 = result["output"].copy_bytes()
    output_buffer = BytesIO()
    with wave.open(output_buffer, "wb") as output:
        output.setparams((CHANNELS, 3, SAMPLE_RATE, AUDITION_FRAMES, "NONE", "not compressed"))
        write_pcm24_samples(output, struct.unpack(f"<{len(samples)}d", output_f64))
    output_wav = output_buffer.getvalue()
    reference = audition_pcm24(reference_wave)
    differences = [abs(actual - expected) for actual, expected in zip(audition_pcm24(output_wav), reference, strict=True)]
    maximum = max(differences)
    if maximum > 1:
        raise RuntimeError(f"Saved graph and standalone WAV differ by {maximum} PCM24 codes.")
    return {
        "sampleRateHz": SAMPLE_RATE, "frames": AUDITION_FRAMES, "channels": CHANNELS, "cutoffHz": 880, "linearGain": 0.5,
        "sourcePath": AUDITION_ASSET, "sourceResourceId": AUDITION_RESOURCE,
        "sourceWavSha256": hashlib.sha256(source).hexdigest(),
        "referenceWavSha256": hashlib.sha256(reference_wave).hexdigest(),
        "inputFloat64Sha256": hashlib.sha256(input_f64).hexdigest(),
        "float64Sha256": hashlib.sha256(output_f64).hexdigest(), "outputWavSha256": hashlib.sha256(output_wav).hexdigest(),
        "maxPcm24Difference": maximum,
        "pcm24SamplesDifferent": sum(delta != 0 for delta in differences),
    }, project, input_f64, output_f64, output_wav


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
    elif filter_kind in ("low-shelf", "high-shelf"):
        center, reference, gain = 1200, 6000, 6
        design = design_low_shelf if filter_kind == "low-shelf" else design_high_shelf
        coefficients = design(library, sample_rate_hz=SAMPLE_RATE, center_hz=center, gain_db=gain)
        name = "Stereo " + filter_kind.replace("-", " ")
        settings = {"centerHz": center, "referenceHz": reference, "gainDb": gain}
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
        if filter_kind in ("low-shelf", "high-shelf"):
            expected_reference = 0 if filter_kind == "low-shelf" else gain
            if abs(measured[0] - gain / 2) > .001 or abs(measured[1] - expected_reference) > .02:
                raise RuntimeError(f"Unexpected {filter_kind} response {measured} dB.")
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
    filters.add_argument("--low-shelf", dest="filter_kind", action="store_const", const="low-shelf",
                         help="Use the two-tone 1200 Hz, +6 dB low-shelf example.")
    filters.add_argument("--high-shelf", dest="filter_kind", action="store_const", const="high-shelf",
                         help="Use the two-tone 1200 Hz, +6 dB high-shelf example.")
    filters.add_argument("--audition", type=Path, nargs=2, metavar=("SOURCE_WAV", "REFERENCE_WAV"),
                         help="Replay the audition and compare with the standalone high-pass and half-gain WAV.")
    parser.set_defaults(filter_kind="high-pass")
    parser.add_argument("--output-directory", type=Path, help="Unused directory for the comparison artifacts")
    options = parser.parse_args()
    if options.audition:
        report, project, input_f64, output_f64, output_wav = compare_audition(
            options.library, *(path.read_bytes() for path in options.audition),
        )
    else:
        report, project, input_f64, output_f64 = compare(options.library, filter_kind=options.filter_kind)
    if options.output_directory is not None:
        options.output_directory.mkdir()
        for file, data in (("filter.ostfp", project), ("source.f64le", input_f64), ("output.f64le", output_f64)):
            (options.output_directory / file).write_bytes(data)
        if options.audition:
            (options.output_directory / "output.wav").write_bytes(output_wav)
            (options.output_directory / "receipt.json").write_text(json.dumps(report, indent=2) + "\n",
                                                                   encoding="utf-8")
    print(json.dumps(report))


if __name__ == "__main__":
    main()
