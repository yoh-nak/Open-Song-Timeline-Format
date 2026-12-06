"""Keep the growing development log readable on GitHub in every language."""

import re
from functools import lru_cache

from reader_locales import HISTORY, ROOT, edition

LABELS = {
    "en": (
        "All entries",
        "Entries (oldest = 1)",
        "Dates",
        "First heading on this page",
    ),
    "ja": ("記録一覧", "記録番号（最古が1）", "記録日", "このページの最初の見出し"),
    "es": (
        "Todos los registros",
        "Registros (1 = más antiguo)",
        "Fechas",
        "Primer título de la página",
    ),
    "zh": ("全部记录", "记录编号（最早为 1）", "日期", "本页首个标题"),
}


@lru_cache(None)
def history_sections():
    """Keep fenced examples intact if a future log entry contains Markdown code."""
    header, entries = [], []
    section = header
    fence = ""
    for line in (ROOT / HISTORY).read_text("utf8").splitlines(keepends=True):
        marker = re.match(r"^\s*(`{3,}|~{3,})", line)
        if marker:
            if not fence:
                fence = marker[1]
            elif marker[1][0] == fence[0] and len(marker[1]) >= len(fence):
                fence = ""
        if not fence and line.startswith("## "):
            section = []
            entries.append(section)
        section.append(line)
    return "".join(header), ["".join(lines) for lines in entries]


def history_parts(language):
    _, entries = history_sections()
    directory = edition(HISTORY, language).parent
    # Number from the oldest end so prepending progress never moves old links.
    for first in reversed(range(0, len(entries), 100)):
        last = min(first + 100, len(entries))
        batch = entries[len(entries) - last : len(entries) - first]
        path = directory / f"PROGRESS-{first // 100 + 1:03d}.md"
        yield first + 1, last, path, "".join(batch)


def render_history(reader, language, *, archive_numbers=None):
    index = edition(HISTORY, language)
    header, _ = history_sections()
    directory, numbers, dates, heading = LABELS[language]
    rows = {}
    if archive_numbers is not None and (ROOT / index).is_file():
        # Keep published ranges for archives this run does not regenerate.
        for line in (ROOT / index).read_text("utf8").splitlines():
            match = re.match(r"^\| \[\d+–\d+\]\(PROGRESS-(\d+)\.md\) \|", line)
            if match:
                rows[int(match[1])] = line
    pages = {}
    for first, last, path, content in history_parts(language):
        number = (first - 1) // 100 + 1
        if archive_numbers is not None and number not in archive_numbers:
            continue
        intro = reader.render(HISTORY, language, page=path, data=header)
        body = reader.render(HISTORY, language, page=path, data=content)
        label = f"{first}–{last}"
        pages[path] = f"{intro}\n[{directory}]({index.name}) · {label}\n\n{body}"
        item = next(line[3:] for line in body.splitlines() if line.startswith("## "))
        observed = re.findall(r"^## (\d{4}-\d\d-\d\d)", content, re.MULTILINE)
        period = (
            " – ".join(dict.fromkeys([min(observed), max(observed)]))
            if observed
            else "—"
        )
        item = item.replace("|", "\\|")
        rows[number] = f"| [{label}]({path.name}) | {period} | {item} |"
    table = [f"| {numbers} | {dates} | {heading} |", "|---|---|---|"]
    table.extend(rows[number] for number in sorted(rows, reverse=True))
    pages[index] = (
        reader.render(HISTORY, language, data=header) + "\n" + "\n".join(table) + "\n"
    )
    return pages
