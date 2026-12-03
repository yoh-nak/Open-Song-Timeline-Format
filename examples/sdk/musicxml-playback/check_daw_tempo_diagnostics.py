"""Export versioned synthetic cases for DAW capture diagnostic consumers."""

import argparse
import json
from pathlib import Path
from shutil import copyfile, copytree
from tempfile import TemporaryDirectory

from check_daw_tempo_capture import (
    ARCHIVES, CAPTURE_FRAMES, STEMS, pcm_wave, read_pcm, stage_reference_capture, write_reference_capture,
)


EXPECTATIONS = Path(__file__).with_name("daw-tempo-diagnostics-v1.json")


def omit_stem(folder):
    (folder / STEMS["redo"]["overdub"]).unlink()


def change_wav_rate(folder):
    path = folder / STEMS["seed"]["recording"]
    samples = read_pcm(path.read_bytes(), path.name, CAPTURE_FRAMES)
    path.write_bytes(pcm_wave(samples, rate=48000))


def swap_checkpoint(folder):
    copyfile(folder / ARCHIVES["peer"], folder / ARCHIVES["saved"])


def stale_undo(folder):
    path = folder / "save-trace.json"
    trace = json.loads(path.read_bytes())
    steps = {row["step"]: row for row in trace["steps"]}
    steps["undo"]["expectedStorageRevision"] = steps["peer"]["storageRevision"]
    path.write_text(json.dumps(trace, indent=2) + "\n", encoding="utf-8")


def reuse_acceptance(folder):
    path = folder / "review-proof.json"
    proof = json.loads(path.read_bytes())
    proof["afterConflict"] = proof["beforeConflict"]
    path.write_text(json.dumps(proof, indent=2) + "\n", encoding="utf-8")


def break_json(folder):
    (folder / "save-trace.json").write_bytes(b"{\n  ]}")


VARIANTS = {
    "missing-stem": omit_stem,
    "wrong-wav-rate": change_wav_rate,
    "wrong-checkpoint": swap_checkpoint,
    "stale-undo": stale_undo,
    "stale-acceptance": reuse_acceptance,
    "malformed-trace": break_json,
}


def export_fixture(output):
    expected = json.loads(EXPECTATIONS.read_bytes())
    if expected["cases"].keys() != VARIANTS.keys():
        raise ValueError("Fixture expectations and mutations list different cases.")
    with TemporaryDirectory(prefix="ostf-tempo-diagnostic-") as directory:
        reference = Path(directory)
        write_reference_capture(reference, expected["sampleRateHz"])
        stage_reference_capture(reference)
        output.mkdir()
        copyfile(EXPECTATIONS, output / "expectations.json")
        for case, mutate in VARIANTS.items():
            folder = output / case
            copytree(reference, folder)
            mutate(folder)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="New directory for the six diagnostic cases.")
    args = parser.parse_args()
    try:
        export_fixture(args.output)
    except (OSError, ValueError) as error:
        parser.exit(2, f"{error}\n")
    print(f"Exported {len(VARIANTS)} diagnostic cases to {args.output}")


if __name__ == "__main__":
    main()
