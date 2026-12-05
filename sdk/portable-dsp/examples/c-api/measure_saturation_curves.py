# SPDX-License-Identifier: MIT
"""Measure installed Float32 saturation and write a standalone SVG comparison."""

from argparse import ArgumentParser
from array import array
import json
import math
from pathlib import Path

from portable_dsp_hard_clip import HardClip
from portable_dsp_tanh_saturator import TanhSaturator


SETTINGS = {"drive": 2, "ceiling": .5, "mix": .5}
STEP_COUNT = 128
ERROR_LIMIT = 2 ** -24


def measure(library_path):
    source = array("f", (index / STEP_COUNT for index in range(-STEP_COUNT, STEP_COUNT + 1)))
    hard = array("f", source)
    smooth = array("f", source)
    HardClip(library_path).apply(hard, **SETTINGS)
    TanhSaturator(library_path).apply(smooth, **SETTINGS)

    max_error = 0
    for x, clipped, saturated in zip(source, hard, smooth, strict=True):
        expected_hard = .5 * x + .5 * max(-.5, min(.5, 2 * x))
        if clipped != expected_hard or not math.isfinite(saturated):
            raise ValueError("The installed hard clip or tanh returned an unexpected sample.")
        n = -math.expm1(-8 * abs(x))
        expected_smooth = .5 * x + .25 * math.copysign(n / (2 - n), x)
        max_error = max(max_error, abs(saturated - expected_smooth))
    if max_error > ERROR_LIMIT:
        raise ValueError(f"Installed tanh transfer differs from the reference by {max_error}.")
    return source, hard, smooth, max_error


def curve_svg(source, hard, smooth):
    def x_at(value):
        return 416 + value * 248

    def y_at(value):
        return 230 - value * 145

    def path(values, css_class):
        points = " ".join(f"{x_at(x):.1f},{y_at(y):.1f}" for x, y in zip(source, values, strict=True))
        return f'<polyline points="{points}" class="{css_class}"/>'

    svg = [
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 466" role="img" aria-labelledby="title desc">',
        '<title id="title">Portable DSP saturation transfer curves</title>',
        '<desc id="desc">Measured Float32 output versus input. Hard clip bends at input plus or minus 0.25, while tanh curves gradually. Both curves use drive 2, ceiling 0.5 and mix 0.5.</desc>',
        '<style>text{font:14px system-ui,sans-serif;fill:#183341}.title{font-size:23px;font-weight:650}'
        '.grid{stroke:#d4dce1}.axis{stroke:#778994;stroke-width:1.3}'
        'polyline,.series{fill:none;stroke-width:2.8;stroke-linejoin:round}'
        '.dry{stroke:#707d89;stroke-dasharray:6 5}.hard{stroke:#095b8c}.smooth{stroke:#ac401c}</style>',
        '<rect width="760" height="466" rx="14" fill="#f5f8fa"/>',
        '<text x="30" y="36" class="title">Portable DSP saturation curves</text>',
        '<text x="30" y="60">Measured Float32 · drive 2 · ceiling 0.5 · mix 0.5</text>',
    ]
    for mark in (-1, -.5, 0, .5, 1):
        x, y, css_class = x_at(mark), y_at(mark), "axis" if mark == 0 else "grid"
        svg.extend((
            f'<path d="M{x} 85 V375 M168 {y} H664" class="{css_class}"/>',
            f'<text x="{x}" y="399" text-anchor="middle">{mark:g}</text>',
            f'<text x="153" y="{y + 5}" text-anchor="end">{mark:g}</text>',
        ))
    svg.extend((
        '<text x="416" y="422" text-anchor="middle">Input sample</text>',
        '<text x="74" y="230" text-anchor="middle" transform="rotate(-90 74 230)">Output sample</text>',
        path(source, "dry"),
        path(hard, "hard"),
        path(smooth, "smooth"),
    ))
    for left, label, css_class in ((217, "Dry", "dry"), (324, "Hard clip", "hard"), (476, "tanh", "smooth")):
        svg.extend((
            f'<path d="M{left} 445 h28" class="series {css_class}"/>',
            f'<text x="{left + 37}" y="450">{label}</text>',
        ))
    return "\n".join((*svg, "</svg>", ""))


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("library", type=Path, help="Installed Portable DSP C library")
    parser.add_argument("figure", type=Path, help="Unused SVG destination")
    options = parser.parse_args()
    try:
        source, hard, smooth, max_error = measure(options.library)
        with options.figure.open("x", encoding="utf-8", newline="\n") as file:
            file.write(curve_svg(source, hard, smooth))
    except (OSError, ValueError, RuntimeError) as error:
        parser.exit(1, f"{error}\n")
    print(json.dumps({
        "points": len(source), "settings": SETTINGS, "maxTanhAbsoluteError": max_error,
        "atQuarterScale": {"hardClip": hard[STEP_COUNT + 32], "tanh": smooth[STEP_COUNT + 32]},
    }))


if __name__ == "__main__":
    main()
