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
from render_reader_editions import HANDWRITTEN, sources, slug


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


def main():
    failures = []
    # These literals identify published artifacts and versions in prose outside code fences.
    identifiers = re.compile(
        r"(?<![a-fA-F0-9])(?:[a-fA-F0-9]{64}|[a-fA-F0-9]{40})(?![a-fA-F0-9])|[0-9]+\.[0-9]+\.[0-9]+(?:-draft\.[0-9]+)?"
    )
    for language in LANGUAGES:
        segments = json.loads(
            (ROOT / "tools/reader_catalog" / f"{language}.json").read_text("utf8")
        )
        for source, translated in segments.items():
            lost = set(identifiers.findall(source)) - set(
                identifiers.findall(translated)
            )
            if lost:
                failures.append(
                    f"{language} translation changed a source identifier: {sorted(lost)} in {source[:70]}"
                )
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
                if blocks != inspect(source)[1]:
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
