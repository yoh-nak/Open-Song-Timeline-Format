"""Localize API and guide illustrations while preserving their source geometry and data."""

import json
from pathlib import Path
import xml.etree.ElementTree as ET

from reader_locales import ROOT

PLOTS = sorted(
    p.relative_to(ROOT) for p in (ROOT / "sdk/reference/music").glob("*.svg")
)
PLOTS += [
    Path(f"docs/images/workshop/{name}-note-window.svg") for name in ("core", "lite")
]
API_PLOTS = set(PLOTS)
for folder in ("workflows", "workshop", "structure"):
    for path in sorted((ROOT / "docs/images" / folder).glob("*.svg")):
        source = path.relative_to(ROOT)
        if source not in API_PLOTS and not path.stem.startswith("band-"):
            PLOTS.append(source)
PLOT_SET = set(PLOTS)


def plot_path(source, language):
    if language == "en":
        return source
    folder = Path("docs/images/api") if source in API_PLOTS else source.parent
    return folder / language / source.name


def localized_figures():
    labels = json.loads((ROOT / "tools/reader_figure_labels.json").read_text("utf8"))
    ET.register_namespace("", "http://www.w3.org/2000/svg")
    for source in PLOTS:
        for lang in ("ja", "es", "zh"):
            svg = ET.parse(ROOT / source).getroot()
            svg.set("{http://www.w3.org/XML/1998/namespace}lang", lang)
            for node in svg.iter():
                if (
                    node.tag.rsplit("}", 1)[-1] in ("title", "desc", "text", "tspan")
                    and node.text in labels
                ):
                    node.text = labels[node.text][lang]
            yield plot_path(source, lang), ET.tostring(svg, encoding="utf-8") + b"\n"
