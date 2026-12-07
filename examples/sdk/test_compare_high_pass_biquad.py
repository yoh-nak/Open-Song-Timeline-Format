# SPDX-License-Identifier: MIT
"""Check that the JavaScript audition comparison requires the bound PCM24 input."""

from hashlib import sha256
from io import BytesIO
import json
from math import isclose, sqrt
from pathlib import Path
import runpy
import struct
import subprocess
import sys
from tempfile import TemporaryDirectory
import wave
from zipfile import ZipFile


def main(fixture, preview):
    here = Path(__file__).resolve().parent
    helpers = runpy.run_path(str(here / "compare-high-pass-biquad.py"))
    script = (here / "compare-high-pass-biquad.mjs").read_bytes()
    working_dir = here.parents[1] / "sdk/typescript"
    original = (fixture / "filter.ostfp").read_bytes()
    expected_input = (fixture / "source.f64le").read_bytes()
    receipt = json.loads((fixture / "receipt.json").read_bytes())
    output_path = fixture / "output.wav"
    output_wav = output_path.read_bytes()
    window_frames = 384
    report = json.loads((preview / "levels.json").read_bytes())
    source_wav = (preview / "source.wav").read_bytes()
    assert report["projectSha256"] == sha256(original).hexdigest()
    assert report["sourceWavSha256"] == receipt["sourceWavSha256"] == sha256(source_wav).hexdigest()
    assert report["outputWavSha256"] == receipt["outputWavSha256"] == sha256(output_wav).hexdigest()
    assert (report["sampleRateHz"], report["channels"], report["frames"], report["framesPerWindow"]) == (48000, 2, 67584, window_frames)
    assert (report["beforeSampleBits"], report["afterSampleBits"]) == (24, 24)
    windows = report["windows"]
    for prefix, wav_bytes in (("before", source_wav), ("after", output_wav)):
        codes = helpers["audition_pcm24"](wav_bytes)
        for start, row in zip(range(0, report["frames"], window_frames), windows, strict=True):
            stop = min(start + window_frames, report["frames"])
            assert (row["startFrame"], row["frames"]) == (start, stop - start)
            for channel in range(2):
                block = codes[start * 2 + channel:stop * 2:2]
                assert row[f"{prefix}PeakLinear"][channel] == max(map(abs, block)) / (1 << 23)
                rms = sqrt(sum(sample**2 for sample in block) / len(block)) / (1 << 23)
                assert isclose(row[f"{prefix}RmsLinear"][channel], rms, abs_tol=1e-15)

    with TemporaryDirectory() as directory:
        case = Path(directory)
        (case / "output.f64le").write_bytes((fixture / "output.f64le").read_bytes())
        (case / "output.wav").write_bytes(output_wav)

        def run(project, samples, fields, error):
            (case / "filter.ostfp").write_bytes(project)
            (case / "source.f64le").write_bytes(samples)
            (case / "receipt.json").write_text(json.dumps(fields), encoding="utf8")
            result = subprocess.run(
                ["node", "--input-type=module", "-", str(case), "--audition"], cwd=working_dir,
                input=script, capture_output=True, timeout=30,
            )
            if result.returncode == 0 or error not in result.stderr.decode(errors="replace") or result.stdout:
                raise AssertionError((error, result.returncode, result.stdout, result.stderr))

        changed = bytearray(expected_input)
        struct.pack_into("<d", changed, 0, 0.125)
        if changed == expected_input:
            raise AssertionError("The invalid input must change the specimen.")
        run(original, changed, {**receipt, "inputFloat64Sha256": sha256(changed).hexdigest()},
            "The decoded project WAV differs from the Python comparison input.")

        wav = BytesIO()
        with wave.open(wav, "wb") as stream:
            stream.setparams((2, 2, 48000, 0, "NONE", "not compressed"))
            stream.writeframes(bytes(67584 * 2 * 2))
        payload = wav.getvalue()
        template = helpers["bind_biquad"]((1, 0, 0, 0, 0), "PCM16 negative case", gain=0.5)
        unsupported = helpers["attach_audition_source"](template, payload)
        run(unsupported, expected_input, {**receipt, "sourceWavSha256": sha256(payload).hexdigest()},
            "Expected the 67584-frame stereo PCM24 audition at 48 kHz in the project.")

        with ZipFile(BytesIO(original)) as archive:
            manifest = json.loads(archive.read("manifest.json"))
            manifest["bindings"] = [row for row in manifest["bindings"]
                                    if row["resourceId"] != receipt["sourceResourceId"]]
            unbound = helpers["replace_project_members"](archive, {"manifest.json": json.dumps(manifest).encode()})
        run(unbound, expected_input, receipt, "SDK.UNRESOLVED_RESOURCE")

        changed_wav = bytearray(output_wav)
        changed_wav[-1] ^= 1
        (case / "output.wav").write_bytes(changed_wav)
        run(original, expected_input, {**receipt, "outputWavSha256": sha256(changed_wav).hexdigest()},
            "The audition WAV differs from the SDK render at sample 135167.")

    print(f"Source and output peaks and RMS agreed over {len(windows)} windows. Refused all four replay negative cases.")


if __name__ == "__main__":
    main(Path(sys.argv[1]), Path(sys.argv[2]))
