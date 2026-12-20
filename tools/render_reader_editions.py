"""Build GitHub-readable translations using a local segment catalog; never translate code."""

import argparse
from collections import Counter
from functools import lru_cache
import json
import os
from pathlib import Path
import re
from tempfile import NamedTemporaryFile
from urllib.parse import quote, unquote, urlsplit

import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))

from reader_history import history_parts, render_history
from reader_figures import PLOT_SET, localized_figures, plot_path
from reader_locales import (
    AUTHORED_MANUALS,
    HISTORY,
    JAPANESE_DRAFTS,
    ROOT,
    READERS,
    GUIDES,
    LANDINGS,
    LANGUAGES,
    SIBLING_EDITIONS,
    edition,
    relative,
    switcher,
)

KANJI = re.compile(r"[\u3040-\u30ff\u3400-\u9fff]")
WORDS = re.compile(r"[a-zA-Z\u3040-\u30ff\u3400-\u9fff]")
TOKEN = re.compile(
    r"(\x60+[^\x60\n]+\x60+|\[!\[[^\]\n]*\]\([^()\s]+\)\]\([^()\s]+\)|!?\[[^\]\n]*\]\([^()\s]+\)|https?://[^\s)>]+|<[^>\n]+>|\*\*|(?<!\w)__(?!\w)|\\\||\|)"
)
API_NAME = re.compile(r"(?:[A-Za-z][A-Za-z0-9_]*(?:[.:][A-Za-z0-9_]+)*|C\+\+|A–Z)\Z")
BANNER = {
    "en": "Machine-assisted reader translation · consult the original for normative wording",
    "ja": "機械翻訳を含む閲覧用資料です。規範上の記述は原文を参照してください",
    "zh": "本阅读版含机器翻译，规范性措辞请以原文为准",
    "es": "Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original",
}
SOURCE = {"en": "Source", "ja": "原文", "es": "Original", "zh": "原文"}
FIXED = ROOT / "tools/reader_text.json"
TOOLS_DISCOVERY_GUIDE = Path("docs/OSTF_TOOLS_DISCOVERY_INSTALLATION_DRAFT.ja.md")
MERMAID_FLOW_LABEL = re.compile(r'\["([^"]+)"\]')
MERMAID_SEQUENCE_LABEL = re.compile(
    r"(\s*(?:(?:actor|participant) \w+ as |opt |(?:Note over [\w,]+|\w+[-<>]+\w+): ))(.*)"
)


def read(p):
    return p.read_text(encoding="utf8")


def put(p, data):
    if p.is_file() and p.read_bytes() == data:
        return
    p.parent.mkdir(parents=True, exist_ok=True)
    temporary = None
    try:
        with NamedTemporaryFile(dir=p.parent, prefix=f".{p.name}.", suffix=".tmp", delete=False) as stream:
            temporary = Path(stream.name)
            stream.write(data)
        temporary.replace(p)
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)


HANDWRITTEN = SIBLING_EDITIONS | JAPANESE_DRAFTS | AUTHORED_MANUALS
AUTHORED = {edition(src, lang) for src in HANDWRITTEN for lang in LANGUAGES}
# Keys ships its own linked language editions in the standalone archive.
SHARED_WALKTHROUGHS = {
    Path("examples/sdk/daw-extensions/README.md"),
    *(Path("sdk/instrument-dsp") / name for name in (
        "README.md", "BENCHMARK.ja.md", "MULTITIMBRAL_PLAN.ja.md",
        "START.en.md", "START.ja.md", "START.es.md", "START.zh.md",
    )),
}

CATALOG_TITLE = {
    "en": "Documentation directory",
    "ja": "資料一覧",
    "es": "Índice de documentación",
    "zh": "文档目录",
}
CATEGORY = {
    "start": ("Start here", "最初に読む", "Primeros pasos", "入门"),
    "guides": ("Illustrated guides", "図解マニュアル", "Guías ilustradas", "图解手册"),
    "spec": (
        "Specification and compatibility",
        "規格・互換性",
        "Especificación y compatibilidad",
        "规范与兼容性",
    ),
    "sdk": (
        "SDK manuals and API contracts",
        "SDKマニュアル・API契約",
        "Manuales y contratos del SDK",
        "SDK 手册与操作约定",
    ),
    "api": (
        "API reference by programming language",
        "プログラミング言語別API",
        "API por lenguaje de programación",
        "各编程语言的 API 参考",
    ),
    "examples": (
        "Songs and examples",
        "デモ曲・サンプル",
        "Canciones y ejemplos",
        "歌曲与示例",
    ),
    "history": (
        "Development and releases",
        "開発記録・リリース",
        "Desarrollo y versiones",
        "开发与发布",
    ),
}


def catalog_page(reader, language, pages):
    page = READERS / language / "README.md"
    choices = []
    for code, name in LANGUAGES.items():
        icon = relative(page, Path(f"docs/images/nav/lang-{code}.svg"))
        link = relative(page, READERS / code / "README.md")
        choices.append(f"[![{name}]({icon})]({link})")
    lines = ["# " + CATALOG_TITLE[language], "", " ".join(choices), ""]
    groups = {g: [] for g in CATEGORY}
    for source in sorted(reader.sources, key=lambda path: path.as_posix()):
        if source.parent.parent == Path("sdk/reference") and source.name != "README.md":
            continue
        path = edition(source, language)
        body = pages[path] if path in pages else read(ROOT / path)
        title = next(line[2:] for line in body.splitlines() if line.startswith("# "))
        name = source.as_posix()
        if source in SIBLING_EDITIONS | JAPANESE_DRAFTS or name in (
            "docs/SPECIFICATION.md",
            "START_HERE.ja.md",
        ):
            group = "start"
        elif name.startswith(("spec/", "baseline/")):
            group = "spec"
        elif name.startswith("sdk/reference/"):
            group = "api"
        elif name.startswith("sdk/") or "SDK_COVERAGE" in name:
            group = "sdk"
        elif name.startswith("examples/"):
            group = "examples"
        else:
            group = "history"
        groups[group].append(f"- [{title}]({relative(page, path)})")
    for guide in sorted((ROOT / GUIDES / language).glob("*.md")):
        title = next(
            line[2:] for line in read(guide).splitlines() if line.startswith("# ")
        )
        groups["guides"].append(
            f"- [{title}]({relative(page, guide.relative_to(ROOT))})"
        )
    index = list(LANGUAGES).index(language)
    for key, rows in groups.items():
        lines += ["## " + CATEGORY[key][index], "", *rows, ""]
    return "\n".join(lines)


def sources():
    """Enumerate project Markdown without reading installed dependencies or derived editions."""
    excluded_dirs = {
        "node_modules",
        "dist",
        "build",
        "target",
        "__pycache__",
        "venv",
        "coverage",
        "__pypackages__",
    }
    originals = set(ROOT.glob("*.md"))
    for folder in ("docs", "spec/6.0", "sdk", "examples", "baseline"):
        for parent, names, files in os.walk(ROOT / folder):
            base = Path(parent).relative_to(ROOT)
            names[:] = [
                name
                for name in names
                if not name.startswith(".")
                and name not in excluded_dirs
                and base / name not in {READERS, GUIDES, Path("docs/locales"), Path("docs/images/schema-diagrams")}
            ]
            originals.update(
                ROOT / base / name for name in files if name.endswith(".md")
            )
    excluded = set(LANDINGS.values()) | (AUTHORED - HANDWRITTEN) | SHARED_WALKTHROUGHS
    return sorted(
        path.relative_to(ROOT)
        for path in originals
        if path.relative_to(ROOT) not in excluded
    )


@lru_cache(None)
def resolve_target(parent, path):
    return (ROOT / parent / path).resolve()


def slug(s):
    return re.sub(r"[^\w -]", "", s.lower()).replace(" ", "-")


@lru_cache(None)
def measured_records(source):
    """Preserve the original observations, even when history pagination splits the log."""
    if source not in {HISTORY, Path("docs/SDK_COVERAGE_PLAN.md")}:
        return frozenset()
    data = read(ROOT / source)
    if "<!-- measured-log:begin -->" not in data:
        return frozenset()
    _, records = data.split("<!-- measured-log:begin -->", 1)
    records, _ = records.split("<!-- measured-log:end -->", 1)
    return frozenset(records.splitlines())


LOG_NOTE = {
    "ja": "開発時の計測記録は原文です。各項目のリンクから各言語の手順と測定条件を確認できます。",
    "en": "Measurements retain their original wording. Follow each entry’s link for the localized procedure and test conditions.",
    "es": "Se conserva el registro original de mediciones. Los enlaces llevan a los procedimientos y condiciones de prueba en cada idioma.",
    "zh": "测量记录保留原文。各条目链接提供相应语言的操作步骤与测试条件。",
}


class Reader:
    def __init__(self, sources, catalog):
        self.sources = set(sources)
        self.catalog = catalog
        self.reviewed = json.loads(read(FIXED)) if FIXED.is_file() else {}
        self.needed = set()

    def text(self, raw, lang):
        word = raw.strip()
        if not word or not WORDS.search(word):
            return raw
        if " — " in raw and word not in self.reviewed:
            return " — ".join(self.text(part, lang) for part in raw.split(" — "))
        # API comments sometimes join a Japanese usage note to a separate English
        # contract sentence. Preserve the information in both.
        parts = re.split(r"(?<=[。！？])(?=\s+[A-Z])", raw, maxsplit=1)
        if len(parts) == 2 and KANJI.search(parts[0]) and not KANJI.search(parts[1]):
            return self.text(parts[0], lang) + self.text(parts[1], lang)
        reviewed = self.reviewed.get(word) or self.reviewed.get(word + "。")
        if reviewed:
            value = reviewed[lang]
        else:
            dual = re.fullmatch(r"(.+?)\s+/\s+([^/\n]+)", word)
            if dual and KANJI.search(dual[1]) and not KANJI.search(dual[2]):
                return self.text(dual[1] if lang == "ja" else dual[2], lang)
            if API_NAME.fullmatch(word) and (not word.islower() or "_" in word):
                return raw
            value = word
            origin = "ja" if KANJI.search(word) else "en"
            if lang != origin and (KANJI.search(word) or re.search(r"[a-z]{2}", word)):
                translations = self.catalog.get(lang, {})
                key = (
                    word
                    if word in translations or word + "。" not in translations
                    else word + "。"
                )
                self.needed.add((origin, lang, key))
                value = translations.get(key, word)
        return raw[: len(raw) - len(raw.lstrip())] + value + raw[len(raw.rstrip()) :]

    @lru_cache(None)
    def destination(self, source, page, url, lang):
        u = urlsplit(url)
        if u.scheme or u.netloc or not u.path or u.path.startswith("/"):
            return url
        path = resolve_target(source.parent, unquote(u.path))
        if not path.is_relative_to(ROOT):
            return url
        path = path.relative_to(ROOT)
        baseline = Path("reference/ostf-5.4.0")
        if path.is_relative_to(baseline):
            member = path.relative_to(baseline).as_posix()
            if member in (".", "README.md"):
                return relative(page, edition(Path("baseline/README.md"), lang))
            # All archived members other than README matched the Git blobs at this revision.
            revision = "10cb3a405a2369315631d470aac0f1eafa3c50cb"
            kind = (
                "tree"
                if member in {"docs", "examples", "inherited", "schema", "tools"}
                else "blob"
            )
            return (
                f"https://github.com/yoh-nak/Open-Song-Timeline-Format-5.4/{kind}/{revision}/"
                + quote(member)
                + ("#" + u.fragment if u.fragment else "")
            )
        if (
            path.is_relative_to(READERS)
            and len(path.parts) > 3
            and path.parts[2] in LANGUAGES
        ):
            target = Path(*path.parts[3:])
            if target == Path("README.md") or (
                target.parent == HISTORY.parent
                and re.fullmatch(r"PROGRESS-\d{3}\.md", target.name)
            ):
                path = READERS / lang / target
            else:
                path = target
        if path in AUTHORED:
            path = next(
                src
                for src in HANDWRITTEN
                if any(edition(src, code) == path for code in LANGUAGES)
            )
        if path / "README.md" in self.sources:
            path = path / "README.md"
        if (
            path in self.sources
            or path in LANDINGS.values()
            or path.is_relative_to(GUIDES)
            and path.suffix == ".md"
        ):
            path = edition(path, lang)
        elif path in PLOT_SET:
            path = plot_path(path, lang)
        elif path.as_posix() == "docs/images/ostf-overview.svg":
            path = Path(f"docs/images/ostf-overview-{lang}.svg")
        return (
            relative(page, path)
            + ("?" + u.query if u.query else "")
            + ("#" + u.fragment if u.fragment else "")
        )

    def inline(self, line, source, page, lang):
        pair = re.fullmatch(r"\*\*(.*?)\*\*　(.+)", line)
        if pair and pair[1] in self.reviewed and pair[2] in self.reviewed:
            return (
                "**"
                + self.reviewed[pair[1]][lang]
                + "**　"
                + self.reviewed[pair[2]][lang]
            )
        if line in self.reviewed:
            line = self.reviewed[line][lang]
            return re.sub(
                r"\]\(([^()\s]+)\)",
                lambda m: "](" + self.destination(source, page, m[1], lang) + ")",
                line,
            )
        out = []
        for i, chunk in enumerate(TOKEN.split(line)):
            if i % 2 == 0:
                out.append(self.text(chunk, lang))
                continue
            badge = re.fullmatch(r"\[!\[([^\]]*)\]\(([^)]+)\)\]\(([^)]+)\)", chunk)
            if badge:
                alt = self.text(badge[1], lang)
                icon = self.destination(source, page, badge[2], lang)
                url = self.destination(source, page, badge[3], lang)
                out.append(f"[![{alt}]({icon})]({url})")
                continue
            link = re.fullmatch(r"(!?)\[([^\]]*)\]\(([^)]+)\)", chunk)
            if link:
                declaration_file = (
                    source == Path("sdk/PUBLIC_API_INDEX.md")
                    and link[2] == Path(urlsplit(link[3]).path).name
                )
                label = (
                    self.text(link[2], lang)
                    if not declaration_file and (link[2] in self.reviewed or not API_NAME.fullmatch(link[2]))
                    else link[2]
                )
                chunk = f"{link[1]}[{label}]({self.destination(source, page, link[3], lang)})"
            out.append(chunk)
        return "".join(out)

    def diagram_labels(self, line, language):
        flow = MERMAID_FLOW_LABEL.sub(
            lambda label: '["' + self.text(label[1], language).replace('"', "#quot;") + '"]', line,
        )
        sequence = MERMAID_SEQUENCE_LABEL.fullmatch(flow)
        if sequence:
            label = sequence[2]
            return sequence[1] + (self.text(label, language) if KANJI.search(label) else label)
        return flow

    def render(self, source, language, *, page=None, data=None):
        if page is None:
            page = edition(source, language)
        if data is None:
            data = read(ROOT / source)
        multilingual = (
            source.is_relative_to("examples/sdk/offline-singing")
            or source in {Path("examples/sdk/scoped-generation/README.md"),
                          Path("examples/sdk/score-recognition/README.md"),
                          Path("sdk/score-layout/README.md"), Path("sdk/grouped-meter/README.md")}
        ) and all(label in data for label in LANGUAGES.values())
        records = measured_records(source)
        introduced = False
        lines = []
        fence = None
        diagram = False
        seen = Counter()
        for line in data.splitlines():
            marker = re.match(r"^\s*(\x60{3,}|~{3,})", line)
            if marker and (
                not fence or marker[1][0] == fence[0] and len(marker[1]) >= len(fence)
            ):
                fence = None if fence else marker[1]
                diagram = bool(fence and line[marker.end():].strip() == "mermaid"
                               and source == TOOLS_DISCOVERY_GUIDE)
                lines.append(line)
                continue
            if fence or not line.strip() or "images/nav/lang-en.svg" in line:
                if fence or not line.strip():
                    if diagram:
                        line = self.diagram_labels(line, language)
                    lines.append(line)
                continue
            if line in {"<!-- measured-log:begin -->", "<!-- measured-log:end -->"}:
                continue
            if multilingual or line in records:
                # Authored editions share code, figures, tables and in-page language anchors.
                line = re.sub(r"\]\(([^()\s]+)\)",
                              lambda m: "](" + self.destination(source, page, m[1], language) + ")", line)
                if not multilingual and not introduced:
                    lines.extend(["> " + LOG_NOTE[language], ""])
                    introduced = True
                lines.append(line)
                if line.startswith("# ") and multilingual:
                    lines.extend(["", switcher(source, page), "",
                                  f"{BANNER[language]} · [{SOURCE[language]}]({relative(page, source)})", ""])
                    if f'id="{language}"' in data or f"## {language}\n" in data:
                        lines.extend([f"[{LANGUAGES[language]}](#{language})", ""])
                continue
            h = re.match(r"^(#{1,6} )(.+)", line)
            if h:
                title = h[2]
                translated = (
                    title
                    if source.is_relative_to("sdk/reference")
                    and API_NAME.fullmatch(title)
                    else self.inline(title, source, page, language)
                )
                anchor = slug(title)
                num = seen[anchor]
                seen[anchor] += 1
                if slug(translated) != anchor:
                    anchor_tag = f'<a id="{anchor + ("-" + str(num) if num else "")}"></a>'
                    if lines[-1:] != [anchor_tag]:
                        lines.append(anchor_tag)
                lines.append(h[1] + translated)
                if (
                    h[1] == "## "
                    and source.is_relative_to("sdk/reference")
                    and source.name != "README.md"
                ):
                    fragment = anchor + ("-" + str(num) if num else "")
                    choices = [
                        f"[{c.upper()}]({relative(page, edition(source, c))}#{fragment})"
                        for c in LANGUAGES
                        if c != language
                    ]
                    lines += ["", " · ".join(choices)]
                if h[1] == "# " and not any("images/nav/lang-" in s for s in lines):
                    lines += [
                        "",
                        switcher(source, page),
                        "",
                        f"{BANNER[language]} · [{SOURCE[language]}]({relative(page, source)})",
                        "",
                    ]
                continue
            prefix = re.match(r"^(\s*(?:(?:[-*+]|\d+\.) |>\s*)?)(.*)$", line)
            lines.append(prefix[1] + self.inline(prefix[2], source, page, language))
        return "\n".join(lines).rstrip() + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["collect", "write", "check"])
    parser.add_argument("catalog", type=Path)
    parser.add_argument("--only", nargs="+", help="Restrict source paths by prefix")
    parser.add_argument(
        "--history-pages", nargs="+", type=int,
        help="Refresh selected development history archive numbers and their index rows",
    )
    parser.add_argument(
        "--pending", type=Path, help="Save missing segments to this JSON file"
    )
    parser.add_argument(
        "--pending-by-source", type=Path, help="In collect mode, record missing segment counts by file and target language"
    )
    args = parser.parse_args()
    history_numbers = set(args.history_pages or ())
    if history_numbers:
        if args.only:
            parser.error("--history-pages cannot be combined with --only")
        available = {(first - 1) // 100 + 1 for first, _, _, _ in history_parts("ja")}
        if not history_numbers <= available:
            parser.error("--history-pages contains an unknown archive number")
    if args.pending_by_source and args.action != "collect":
        parser.error("--pending-by-source requires collect")
    catalog = {}
    for lang in LANGUAGES:
        path = args.catalog / f"{lang}.json"
        catalog[lang] = json.loads(read(path)) if path.exists() else {}
    reader = Reader(sources(), catalog)
    pages = {}
    all_needed = set()
    by_source = {}
    for source in sorted(reader.sources - HANDWRITTEN):
        if history_numbers and source != HISTORY:
            continue
        if args.only and not source.as_posix().startswith(tuple(args.only)):
            continue
        for lang in LANGUAGES:
            if source == HISTORY:
                pages.update(render_history(reader, lang, archive_numbers=history_numbers or None))
            else:
                pages[edition(source, lang)] = reader.render(source, lang)
        if args.pending_by_source:
            counts = Counter(lang for _, lang, key in reader.needed if key not in catalog[lang])
            if counts:
                by_source[source.as_posix()] = dict(sorted(counts.items()))
            all_needed.update(reader.needed)
            reader.needed.clear()
    if args.pending_by_source:
        reader.needed.update(all_needed)
        put(args.pending_by_source, (json.dumps(by_source, ensure_ascii=False, indent=2) + "\n").encode())
    pending = sorted(row for row in reader.needed if row[2] not in catalog[row[1]])
    print(f"{len(reader.needed)} translation segments; {len(pending)} missing.")
    if args.action == "collect":
        output = args.pending or ROOT / "artifacts/reader-pending.json"
        put(output, json.dumps(pending, ensure_ascii=False, indent=1).encode())
        return
    if pending:
        raise SystemExit(
            "Missing translations. Run collect to list them before updating the pages."
        )
    if not args.only and not history_numbers:
        for lang in LANGUAGES:
            pages[READERS / lang / "README.md"] = catalog_page(reader, lang, pages)
    files = {path: body.encode() for path, body in pages.items()}
    if not history_numbers:
        files.update(localized_figures())
    if args.action == "write":
        for path, content in files.items():
            put(ROOT / path, content)
    else:
        stale = [
            str(path)
            for path, data in files.items()
            if not (ROOT / path).is_file() or (ROOT / path).read_bytes() != data
        ]
        if stale:
            raise SystemExit(
                "Reading editions require regeneration: " + ", ".join(stale)
            )
    print(
        f"{len(pages)} documentation pages and {len(files) - len(pages)} translated figures."
    )


if __name__ == "__main__":
    main()
