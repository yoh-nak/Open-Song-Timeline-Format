"""Export the selected S/L/R HPSS mode as two pre-fader stereo float32 WAVs."""
# SPDX-License-Identifier: MIT
import argparse
from contextlib import ExitStack
import json
import os
from pathlib import Path
import struct
import tempfile

from hpss_modes import _check_source, _mode_clips, _mode_window
from remix import fits_riff, mix_header
from track_set import TrackSet, require
from wav_host import digest, uninterrupted


def _manifest(song, clips, mode):
    stereo = clips[0]
    fields = ("capability", "method", "method_version", "model", "model_version",
              "model_license", "code_license", "runtime", "frame_mapping")
    manifests = [json.loads(song._pairs[c.clip_id][1].snapshot.manifest) for c in clips]
    info = {k: manifests[0][k] for k in fields}
    require(all(all(m[k] == info[k] for k in fields) for m in manifests), "Mixed HPSS methods")
    # Decimal strings preserve the two 64-bit clocks in JSON number consumers.
    return dict(info, format="separation-host-stereo/1", mode=mode,
                input_sha256=manifests[0]["input_sha256"],
                input_start=str(stereo.source_origin), timeline_start=str(stereo.start),
                frames=stereo.frames, sample_rate_hz=song.rate, channels=["L", "R"],
                encoding="IEEE_FLOAT32_LE", pre_fader=True,
                result_sha256={c.clip_id: c.result_sha256 for c in clips}, outputs=[])


def export_hpss_mode(song, destination, mode, *, block=65536, progress=None,
                     checkpoint=uninterrupted):
    """Publish one complete pair from a prepared S/L/R set. Return the output directory."""
    require(mode in ("linked", "independent"), "Unknown HPSS mode")
    require(type(block) is int and 1 <= block <= 65536, "Invalid export block")
    destination = Path(destination)
    if os.path.lexists(destination):
        raise FileExistsError(destination)
    revision = song.revision
    clips = _mode_clips(song, "S", "L", "R")
    total = clips[0].frames
    require(fits_riff(song.rate, total), "RIFF size limit")
    header = mix_header(song.rate, total)
    manifest = _manifest(song, clips, mode)
    peaks = dict.fromkeys(clips[0].roles, 0.0)

    def check():
        checkpoint()
        require(song.revision == revision, "Edited during HPSS export")

    with tempfile.TemporaryDirectory(dir=destination.parent, prefix=".mode-") as tmp:
        stage = Path(tmp)/"pair"
        stage.mkdir()
        paths = {role: stage/(role+".wav") for role in peaks}
        with ExitStack() as stack:
            streams = {role: stack.enter_context(path.open("xb")) for role, path in paths.items()}
            for stream in streams.values():
                if stream.write(header) != len(header):
                    raise OSError("Incomplete WAV header")
            for pos in range(0, total, block):
                check()
                n = min(block, total-pos)
                _check_source(song, clips, pos, n)
                for role, stream in streams.items():
                    window = _mode_window(song, clips, mode, role, pos, n)
                    data = struct.pack(f"<{2*n}f", *window.pcm)
                    if stream.write(data) != len(data):
                        raise OSError("Incomplete HPSS window")
                    peaks[role] = max(peaks[role], window.peak)
                if progress and progress(pos+n, total):
                    raise InterruptedError("HPSS export cancelled")
        for role, path in paths.items():
            require(path.stat().st_size == len(header)+8*total, "Incomplete WAV")
            manifest["outputs"].append(dict(role=role, file=path.name, peak=peaks[role],
                                            sha256=digest(path, checkpoint=check)))
        (stage/"pair.json").write_text(json.dumps(manifest, indent=2, allow_nan=False)+"\n",
                                       encoding="utf8")
        check()
        if os.path.lexists(destination):
            raise FileExistsError(destination)
        stage.rename(destination)
    return destination


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("destination", type=Path)
    parser.add_argument("mode", choices=("linked", "independent"))
    parser.add_argument("--block", type=int, default=65536)
    parser.add_argument("--cancel-file", type=Path)
    args = parser.parse_args()

    def stop():
        if args.cancel_file is not None and args.cancel_file.exists():
            raise InterruptedError("HPSS export cancelled")

    timeline = TrackSet.open(args.folder, checkpoint=stop)
    try:
        print(export_hpss_mode(timeline, args.destination, args.mode,
                               block=args.block, checkpoint=stop))
    finally:
        timeline.close()
