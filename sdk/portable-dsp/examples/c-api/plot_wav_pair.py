# SPDX-License-Identifier: MIT
"""Compare two already aligned WAVs using the native inspector and SVG example."""

import json
from pathlib import Path
import subprocess
import sys


def plot_wav_pair(inspector, before, after, destination, workspace, *, window_frames, markers):
    preview = Path(__file__).resolve().parents[1] / "standalone" / "wav_preview.py"
    reports = [workspace / "before.json", workspace / "after.json"]
    for audio, report in zip((before, after), reports, strict=True):
        measured = subprocess.check_output(
            [inspector, "--json-errors", "--inspect", audio, "--frames-per-window", str(window_frames),
             "--include-window-rms"], timeout=30)
        report.write_bytes(measured)
    marker_file = workspace / "markers.json"
    marker_file.write_text(json.dumps(markers), encoding="utf-8")
    subprocess.run([sys.executable, "-B", preview, reports[0], destination, "--compare", reports[1],
                    "--plot-rms", "--compare-markers", marker_file], check=True, timeout=30)
