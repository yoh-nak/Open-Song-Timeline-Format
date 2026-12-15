"""Check the four GitHub reading paths, including translated API anchors and source examples."""

from collections import Counter
from functools import lru_cache
import json
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit
import xml.etree.ElementTree as ET

import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))

from reader_locales import (
    AUTHORED_MANUALS,
    HISTORY,
    ROOT,
    LANDINGS,
    LANGUAGES,
    READERS,
    GUIDES,
    edition,
    switcher,
)
from reader_history import history_parts
from reader_figures import localized_figures
from render_reader_editions import HANDWRITTEN, Reader, TOOLS_DISCOVERY_GUIDE, sources, slug


@lru_cache(None)
def inspect(page):
    body = (ROOT / page).read_text("utf8")
    anchors = set()
    headings = Counter()
    blocks, block, prose, names = [], [], [], []
    fence = ""
    for line in body.splitlines():
        opening = re.match(r"^\s*(\x60{3,}|~{3,})", line)
        if fence:
            block.append(line)
            if opening and opening[1][0] == fence[0] and len(opening[1]) >= len(fence):
                blocks.append(tuple(block))
                fence = ""
            continue
        if opening:
            fence = opening[1]
            block = [line]
            continue
        prose.append(line)
        anchors.update(re.findall(r'<a\s+(?:id|name)="([^"]+)"', line))
        h = re.match(r"^#{1,6} (.+)", line)
        if h:
            name = slug(h[1])
            count = headings[name]
            anchors.add(name + (f"-{count}" if count else ""))
            headings[name] += 1
            if line.startswith("## "):
                names.append(h[1])
    if fence:
        blocks.append(tuple(block))
    return anchors, blocks, names, "\n".join(prose)


@lru_cache(None)
def resolve(folder, name):
    return ((ROOT / folder / name).resolve()).relative_to(ROOT)


def comparable_manual_blocks(blocks):
    """Keep executable examples exact and compare Mermaid nodes without their localized labels."""
    return [
        tuple(re.sub(r'\["[^"]*"\]', '[""]', line) for line in block)
        if block[0].strip() == "\x60\x60\x60mermaid" else block
        for block in blocks
    ]


def check_stability_scope(failures):
    source = Path("docs/SDK_COVERAGE_PLAN.md")
    scope = json.loads((ROOT / "sdk/SCOPE.json").read_text("utf8"))["sdkOneStabilityProposal"]
    operations = scope["operations"]
    for language in (None, *LANGUAGES):
        page = edition(source, language) if language else source
        if not (ROOT / page).is_file():
            failures.append(f"Missing SDK stability scope: {page}")
            continue
        _, _, _, prose = inspect(page)
        section = prose.partition('<a id="sdk-1-0-stability-scope"></a>')[2]
        section = section.partition("\n## ")[2].partition("\n## ")[0]
        rows = re.findall(r"^\| `([a-z0-9-]+)` \| [^|]+ \| ([^|]+) \| ([^|]+) \|$", section, re.M)
        if [row[0] for row in rows] != [operation["id"] for operation in operations]:
            failures.append(f"SDK stability operation rows differ from SCOPE.json: {page}")
            continue
        for operation, (_, typescript, python) in zip(operations, rows):
            for binding, cell in (("typescript", typescript), ("python", python)):
                links = re.findall(r"\[([A-Za-z_][A-Za-z_0-9]*)\]\(([^()\s]+)\)", cell)
                if [name for name, _ in links] != operation[binding]:
                    failures.append(f"SDK stability API links differ: {page} {operation['id']} ({binding})")
                    continue
                directory = Path("sdk/reference") / binding
                if language:
                    directory = READERS / language / directory
                for name, url in links:
                    target = urlsplit(url)
                    dest = resolve(page.parent, unquote(target.path))
                    if (target.scheme or target.netloc or dest.parent != directory or not (ROOT / dest).is_file()
                            or unquote(target.fragment) != slug(name) or name not in inspect(dest)[2]):
                        failures.append(f"Incorrect SDK stability API reference on {page}: {name} → {url}")


def main():
    failures = []
    check_stability_scope(failures)
    # These literals identify published artifacts and versions in prose outside code fences.
    identifiers = re.compile(
        r"(?<![a-fA-F0-9])(?:[a-fA-F0-9]{64}|[a-fA-F0-9]{40})(?![a-fA-F0-9])|[0-9]+\.[0-9]+\.[0-9]+(?:-draft\.[0-9]+)?"
    )
    catalog = {}
    for language in LANGUAGES:
        segments = json.loads(
            (ROOT / "tools/reader_catalog" / f"{language}.json").read_text("utf8")
        )
        catalog[language] = segments
        for source, translated in segments.items():
            lost = set(identifiers.findall(source)) - set(
                identifiers.findall(translated)
            )
            if lost:
                failures.append(
                    f"{language} translation changed a source identifier: {sorted(lost)} in {source[:70]}"
                )
    diagram_reader = Reader((TOOLS_DISCOVERY_GUIDE,), catalog)
    local_links = 0
    symbols = 0
    plots = list(localized_figures())
    for path, expected in plots:
        if not (ROOT / path).exists() or (ROOT / path).read_bytes() != expected:
            failures.append(f"Stale localized plot: {path}")
    checked = set()
    for source in sources():
        for lang in LANGUAGES:
            page = edition(source, lang)
            if not (ROOT / page).is_file():
                failures.append(f"Missing page: {page}")
                continue
            checked.add(page)
            anchors, blocks, names, prose = inspect(page)
            if switcher(source, page) not in prose:
                failures.append(f"Missing language choices: {page}")
            if source == HISTORY:
                blocks = list(blocks)
                for first, last, archive, _ in history_parts(lang):
                    if not (ROOT / archive).is_file():
                        failures.append(f"Missing history page: {archive}")
                        continue
                    checked.add(archive)
                    _, part_blocks, part_names, part_prose = inspect(archive)
                    if switcher(source, archive) not in part_prose:
                        failures.append(f"Missing history language choices: {archive}")
                    blocks.extend(part_blocks)
                    expected = last - first + 1
                    if len(part_names) != expected:
                        failures.append(
                            f"History range {first}–{last} incomplete: {archive} "
                            f"has {len(part_names)} of {expected} entries"
                        )
                    index_link = f"[{first}–{last}]({archive.name})"
                    if not any(line.startswith(f"| {index_link} |") for line in prose.splitlines()):
                        failures.append(f"Missing history index range {index_link}: {page}")
            if source in AUTHORED_MANUALS:
                if comparable_manual_blocks(blocks) != comparable_manual_blocks(inspect(source)[1]):
                    failures.append(f"Code or Mermaid structure differs from source: {page}")
            elif source not in HANDWRITTEN:
                expected_blocks = inspect(source)[1]
                if source == TOOLS_DISCOVERY_GUIDE:
                    expected_blocks = [
                        (block[0], *(diagram_reader.diagram_labels(line, lang) for line in block[1:-1]), block[-1])
                        if block[0].strip() == "\x60\x60\x60mermaid" else block
                        for block in expected_blocks
                    ]
                if blocks != expected_blocks:
                    failures.append(f"Code differs from source: {page}")
            if source in AUTHORED_MANUALS:
                for anchor in sorted(inspect(source)[0] - anchors):
                    failures.append(f"Missing source anchor #{anchor}: {page}")
            if (
                source.parent.parent == Path("sdk/reference")
                and source.name != "README.md"
            ):
                if names != inspect(source)[2]:
                    failures.append(f"Public API headings differ: {page}")
                symbols += len(names)
    overview_source = Path("docs/OVERVIEW.md")
    outline = re.findall(
        r'<a id="([^"]+)"></a>', (ROOT / overview_source).read_text("utf8")
    )
    for lang in LANGUAGES:
        overview = (ROOT / edition(overview_source, lang)).read_text("utf8")
        if re.findall(r'<a id="([^"]+)"></a>', overview) != outline:
            failures.append(f"Overview area anchors differ: {lang}")
        checked.update(
            [
                LANDINGS[lang],
                READERS / lang / "README.md",
                *(p.relative_to(ROOT) for p in (ROOT / GUIDES / lang).glob("*.md")),
            ]
        )
        svg = ROOT / f"docs/images/ostf-overview-{lang}.svg"
        if (
            ET.parse(svg).getroot().get("{http://www.w3.org/XML/1998/namespace}lang")
            != lang
        ):
            failures.append(f"Incorrect overview image language: {svg.name}")
    for page in sorted(checked):
        if not (ROOT / page).is_file():
            failures.append(f"Missing catalog or guide: {page}")
            continue
        _, _, _, prose = inspect(page)
        for url in re.findall(
            r"\]\(([^()\s]+)\)", re.sub(r"\x60[^\x60\n]*\x60", "", prose)
        ):
            u = urlsplit(url)
            if u.scheme or u.netloc:
                continue
            dest = resolve(page.parent, unquote(u.path)) if u.path else page
            local_links += 1
            if not (ROOT / dest).exists():
                failures.append(f"{page.as_posix()}: missing {url}")
            elif u.fragment and dest.suffix == ".md":
                if unquote(u.fragment) not in inspect(dest)[0]:
                    failures.append(f"{page.as_posix()}: missing anchor {url}")
    print(
        f"{len(checked)} reader pages, {symbols} localized API entries, {local_links} local links, {len(plots)} translated API and guide illustrations."
    )
    if failures:
        for failure in sorted(set(failures))[:60]:
            print(failure)
        raise SystemExit(f"{len(failures)} reader checks failed.")


if __name__ == "__main__":
    main()
