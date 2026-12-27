"""Generate GitHub-readable API guides and local figures for the supported bindings."""
import ast
from collections import defaultdict
from functools import lru_cache
import json
from pathlib import Path
import re
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from reader_locales import switcher
from api_reference_native import cpp, rust
from api_reference_examples import INTRO
from api_reference_editorial import API_AREAS, AREAS, IMAGES, METHODS, PURPOSES, TASKS, canonical
from api_reference_music import figures

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "sdk/reference"
LANG = {"typescript": "TypeScript", "javascript": "JavaScript", "python": "Python",
        "cpp": "C++ · preview", "rust": "Rust · preview"}
TOPICS = [
    ("tools", r"tool[-_]|tools_vst", "ツールを発見し、編集を提案する", "Discover tools and propose edits"),
    ("exchange", r"efficient|checkpoint|sqlite", "差分を交換してトランザクションを保存する", "Exchange changes and persist transactions"),
    ("sessions", r"session", "セッションの参加・同期・再開を扱う", "Inspect and resume sessions"),
    ("generation", r"generation|adoption|musical.snapshot|ai[-_]connection|generate_?harmony|materialize_?harmony|harmony(candidate|provider|generatedchord|coreoutput)", "生成の入力・候補・採用を追う", "Track generation inputs, candidates and adoption"),
    ("audio", r"dsp|expression", "演奏表現と信号処理を扱う", "Interpret expression and process audio"),
    ("evidence", r"profile|evidence", "対応能力・根拠・再現性を確かめる", "Check capabilities and reproducibility"),
    ("migrate", r"conversion|lite|musicxml", "Liteファイルを読み、版や形式を変換する", "Read Lite and convert formats"),
    ("archive", r"ostfp|zip|package|manifest|unicode|track[-_]freeze|production[-_]audio", "プロジェクトを開き、宣言・素材・参照をたどる", "Open packages and resolve resources"),
    ("score", r"score|core|note[-_]staging|notation[-_]melody|validat|time.map|history", "譜面・ノート・時間軸・編集履歴を調べる", "Read scores, notes, timing and history"),
    ("bytes", r".", "原本のバイト・版・診断を扱う", "Retain bytes and inspect diagnostics"),
]
NARRATIVE = (ROOT / "sdk/API_REFERENCE.md").read_text("utf8")
SECTIONS = re.split(r"(?m)(?=^#{2,3} )", NARRATIVE)
BACK = "../../.."
written = set()
stale = set()


def emit(path, body):
    path = OUT / path
    written.add(path)
    if path.suffix == ".md":
        title, content = body.split("\n\n", 1)
        source = path.relative_to(ROOT)
        body = title + "\n\n" + switcher(source, source) + "\n\n" + content
    emit_text(path, body)


def emit_text(path, body):
    body = body.replace("\r\n", "\n")
    if path.exists() and path.read_text("utf8") == body:
        return
    if "--write" not in sys.argv:
        stale.add(path.relative_to(ROOT).as_posix())
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(body.encode("utf8"))


def slug(title):
    return re.sub(r"[^\w -]", "", title.lower()).replace(" ", "-")


@lru_cache(None)
def declarations(path):
    return {n.lineno: n for n in ast.parse((ROOT / path).read_bytes()).body if hasattr(n, "lineno")}


def python(rows):
    records = []
    for name, path, line in rows:
        path = "sdk/" + path
        n = declarations(path)[line]
        def describe(node, label):
            record = dict(name=label, signature=label, args=[], output="", doc="", members=[])
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                record.update(kind="function", args=[a.arg for a in [*node.args.posonlyargs, *node.args.args, *node.args.kwonlyargs]],
                              output=ast.unparse(node.returns) if node.returns else "", doc=ast.get_docstring(node) or "")
                record["call"] = [a.arg for a in [*node.args.posonlyargs, *node.args.args]]
                if node.args.vararg:
                    record["call"].append("*" + node.args.vararg.arg)
                record["call"].extend(a.arg + "=" + a.arg for a in node.args.kwonlyargs)
                if node.args.kwarg:
                    record["call"].append("**" + node.args.kwarg.arg)
                record["signature"] = f"{label}({ast.unparse(node.args)})" + (" -> " + record["output"] if record["output"] else "")
            elif isinstance(node, ast.ClassDef):
                record.update(kind="class", doc=ast.get_docstring(node) or "")
                for m in node.body:
                    if isinstance(m, (ast.FunctionDef, ast.AsyncFunctionDef)) and (m.name == "__init__" or not m.name.startswith("_")):
                        entry = describe(m, m.name)
                        decorators = [ast.unparse(d) for d in m.decorator_list]
                        if "property" in decorators:
                            entry["signature"] = f"{m.name}: {entry['output']} (property)"
                            entry["kind"] = "property"
                        elif decorators:
                            entry["signature"] = "@" + " @".join(decorators) + " " + entry["signature"]
                        record["members"].append(entry)
                    elif isinstance(m, ast.AnnAssign) and isinstance(m.target, ast.Name) and not m.target.id.startswith("_"):
                        record["members"].append(dict(name=m.target.id, signature=f"{m.target.id}: {ast.unparse(m.annotation)}"))
            else:
                record.update(kind="value", signature=ast.unparse(node))
            return record
        record = describe(n, name)
        records.append(dict(record, path=path, line=line))
    return records


def topic(row):
    module = Path(row["path"]).stem
    return next(key for key, pattern, _, _ in TOPICS if re.search(pattern, module))


@lru_cache(None)
def docs_for(name):
    pattern = re.compile(r"\b" + re.escape(name) + r"\b")
    for section in SECTIONS:
        if section.startswith("#") and pattern.search(section):
            title = section.splitlines()[0].lstrip("# ")
            return f"[操作の契約 / Guide]({BACK}/sdk/API_REFERENCE.md#{slug(title)})"
    return ""


def examples(language):
    extensions = {"cpp": ["cpp", "cc"], "rust": ["rs"], "python": ["py"]}.get(language, ["mjs", "ts"])
    found = {}
    tests = {"typescript": "typescript", "javascript": "typescript"}.get(language, language)
    for base in [ROOT / "examples/sdk", ROOT / f"sdk/{tests}/examples", ROOT / f"sdk/{tests}/tests"]:
        for ext in extensions:
            for path in sorted(base.rglob("*." + ext), key=lambda p: p.as_posix()):
                for i, line in enumerate(path.read_text("utf8").splitlines(), 1):
                    for name in re.findall(r"\b(\w+)\s*\(", line):
                        found.setdefault(name, f"{BACK}/{path.relative_to(ROOT).as_posix()}#L{i}")
    return found


API_COLUMNS = ("API", "使う場面 / When to use", "得られるもの / Outcome")


def table(columns, rows):
    def row(cells):
        return "| " + " | ".join(cell.replace("|", r"\|") for cell in cells) + " |"

    return [row(columns), "|" + "|".join("---" for _ in columns) + "|", *(row(cells) for cells in rows), ""]


def language_reference(language, rows):
    title = LANG[language]
    sorted_rows = sorted(rows, key=lambda r: (r["name"].lower(), r["line"]))
    grouped = defaultdict(list)
    for row in sorted_rows:
        grouped[topic(row)].append(row)
    samples = examples(language)
    header = [f"# {title} API", "", "[全言語 / All languages](../README.md)", ""]
    if language == "javascript":
        header += ["ES modules · Node.js 22+. この一覧は実行時にインポートできる名前を掲載します。型情報は対になるTypeScriptのページで確認できます。", ""]
    elif language in ("cpp", "rust"):
        header += ["プレビューで公開している宣言とメンバーを掲載します。各機能の対応範囲はネイティブSDKのマニュアルで確認できます。", "", f"[{title} manual](../../{language}/README.md)", ""]
    else:
        header += ["関数・型・定数から宣言と使用例に進めます。 / Select a public name to see its contract and usage.", ""]
    if language == "cpp":
        header += ["[Singing DSP / C++17](../../singing-dsp/README.md)", ""]
    header += ["[OSTFの全体図 / Ecosystem map](../../../docs/OVERVIEW.md) · "
               "[仕様分野から探す / By area](#by-area) · [A–Z](#公開名一覧--az)", ""]
    header += INTRO[language].strip().splitlines() + ["", "## 目的から探す / By task", ""]
    anchors = {}
    for key, entries in grouped.items():
        seen = defaultdict(int)
        for row in entries:
            base = slug(row["name"])
            index = seen[base]
            anchors[id(row)] = base + (f"-{index}" if index else "")
            seen[base] += 1
    callables = {canonical(row["name"]): row for row in sorted_rows if row["kind"] == "function"}
    def api_rows(entries, *, same_page=False):
        for row in entries:
            name = row["name"]
            path = "" if same_page else f"{topic(row)}.md"
            intent, outcome = PURPOSES[canonical(name)]
            # Editorial cross-references are relative to the API's detail page.
            outcome = outcome.replace("](#", f"]({path}#")
            yield (f"[{name}]({path}#{anchors[id(row)]})", intent, outcome)

    header += table(API_COLUMNS, api_rows(callables[key] for task in TASKS if (key := canonical(task)) in callables))
    header += ["### 分野別の全項目 / All entries by topic", ""]
    header += table(("分野 / Topic", "API"), (
        (f"[{ja} / {en}]({key}.md)", str(len(grouped[key])))
        for key, _, ja, en in TOPICS if key in grouped
    ))
    for key, _, ja, en in TOPICS:
        if key not in grouped:
            continue
        lines = [f"# {title} · {en}", "", ja + "。", "", "[言語別索引 / Index](README.md)", ""]
        lines += table(API_COLUMNS, api_rows(grouped[key], same_page=True))
        for row in grouped[key]:
            name = row["name"]
            anchor = anchors[id(row)]
            intent, outcome = PURPOSES[canonical(name)]
            lines += [f"## {name}", "", "**使う場面 / When to use**　" + intent + "。", "",
                      "**得られるもの / Outcome**　" + outcome, ""]
            areas = API_AREAS[canonical(name)]
            lines += ["**仕様分野 / Area**　" + " · ".join(
                f"[{AREAS[a]}]({BACK}/docs/OVERVIEW.md#{a})" for a in areas), ""]
            plate = IMAGES.get(canonical(name))
            if plate:
                url, alt, caption = plate
                lines += [f"![{alt}]({url})", "", caption, ""]
            if row["doc"]:
                lines += [row["doc"].strip(), ""]
            is_fn = row["kind"] == "function"
            signature = row["signature"]
            if language == "javascript" and is_fn:
                call = name + "(" + ", ".join(row["args"]) + ")"
                signature = ("await " if row["output"].startswith("Promise<") else "") + call
            lines += ["~~~" + {"cpp": "cpp", "javascript": "js"}.get(language, language), signature, "~~~", ""]
            if is_fn and language in ("typescript", "python"):
                params = row.get("call", row["args"])
                call = name + "(" + ", ".join(params) + ")"
                if language == "typescript" and row["output"].startswith("Promise<"):
                    call = "await " + call
                lines += ["**呼び出し方 / Call** " + inline(call), ""]
            if is_fn and row["output"]:
                lines += ["**戻り値 / Returns** " + inline(row["output"]), ""]
            if row["members"]:
                lines += ["**公開メンバー / Members**", ""]
                members = []
                for m in row["members"]:
                    sig = m["signature"]
                    if language == "javascript":
                        owner = name if m.get("static") else "instance"
                        if m["name"] == "constructor":
                            sig = "new " + name + "(" + ", ".join(m.get("args", [])) + ")"
                        else:
                            sig = owner + "." + m["name"] + ("(" + ", ".join(m["args"]) + ")" if "args" in m else "")
                    descriptions = []
                    if m.get("kind") in ("function", "property") or "args" in m and "kind" not in m:
                        member = canonical(m["name"])
                        descriptions.extend(METHODS.get(canonical(name) + "." + member, METHODS.get(member, ())))
                    if m.get("doc"):
                        descriptions.append(" ".join(m["doc"].split()))
                    members.append((inline(sig), " ".join(descriptions) or "—"))
                lines += table(("宣言 / Declaration", "説明 / Description"), members)
            links = [f"[宣言 / Source]({BACK}/{row['path']}#L{row['line']})", docs_for(name)]
            if is_fn and name in samples:
                links.append(f"[実際の呼び出し / Example]({samples[name]})")
            if not is_fn:
                consumers = [r for r in sorted_rows if r["kind"] == "function" and
                             re.search(r"\b" + re.escape(name) + r"\b", r["signature"])]
                if consumers:
                    lines += ["**この型を使う操作 / Used by** " + " · ".join(
                        f"[{r['name']}]({topic(r)}.md#{anchors[id(r)]})" for r in consumers[:5]), ""]
            lines += [" · ".join(filter(None, links)), ""]
        emit(f"{language}/{key}.md", "\n".join(lines))
    header += ["", "## By area", "", "APIが扱う文書や相互運用契約で探せます。変換など複数の対象に関わる項目はそれぞれに掲載します。", ""]
    for area, label in AREAS.items():
        entries = [r for r in sorted_rows if area in API_AREAS[canonical(r["name"])]]
        if entries:
            header += [f"### {label}", "", f"[全体図での位置 / Role](../../../docs/OVERVIEW.md#{area})", ""]
            header += table(API_COLUMNS, api_rows(entries))
    header += ["## 公開名一覧 / A–Z", ""]
    header += table(API_COLUMNS, api_rows(sorted_rows))
    emit(f"{language}/README.md", "\n".join(header).rstrip() + "\n")


def inline(value):
    fence = "\x60\x60" if "\x60" in value else "\x60"
    return fence + value + fence


def public_api_index(sections):
    path = Path("sdk/PUBLIC_API_INDEX.md")
    lines = [
        "# OSTF SDK public API index", "", switcher(path, path), "",
        "[Illustrated reference by programming language](reference/README.md) · Start with a musical task or select a "
        "name to read when to use it, what it gives you, and its declaration. The TypeScript index includes type-only "
        "exports. The Python index covers the names in `ostf_sdk.__all__`. "
        "[Operation semantics, limitations and examples](API_REFERENCE.md)", "",
        "[Functional API groups and Conversion imports](API_ARCHITECTURE.ja.md#conversion-entry-points)", "",
        "[Core imports for projects and score ranges](API_ARCHITECTURE.ja.md#core-entry-points)", "",
        "[Tools and Plugin imports](API_ARCHITECTURE.ja.md#tools-plugin-entry-points)", "",
        "[Rendering imports and PCM example](API_ARCHITECTURE.ja.md#rendering-entry-points)", "",
        "[Generation imports and Phrase example](API_ARCHITECTURE.ja.md#generation-entry-points)", "",
        "[Audio Analysis imports and PCM comparison](API_ARCHITECTURE.ja.md#audio-analysis-entry-points)", "",
        "[Validation imports and supported editions](API_ARCHITECTURE.ja.md#validation-entry-points)", "",
    ]
    for title, rows in sections:
        lines += [f"## {title}", ""]
        lines += table((*API_COLUMNS, "宣言 / Declaration"), (
            (inline(name), *PURPOSES[canonical(name)], f"[{Path(source).name}]({source}#L{line})")
            for name, source, line, *_ in sorted(rows, key=lambda row: row[0])
        ))
    emit_text(ROOT / path, "\n".join(lines))


def main():
    sections = json.load(sys.stdin)
    ts = [dict(record, name=name, path="sdk/" + path, line=line)
          for _, rows in sections[:2] for name, path, line, record in rows]
    py = python(sections[2][1])
    # Equivalent bindings frequently document an operation in just one language.
    doc_by_name = {canonical(r["name"]): r["doc"] for r in ts + py if r["doc"]}
    for r in ts + py:
        if not r["doc"]:
            r["doc"] = doc_by_name.get(canonical(r["name"]), "")
    groups = dict(typescript=ts, javascript=[r for r in ts if r["runtime"]], python=py,
                  cpp=cpp(ROOT), rust=rust(ROOT))
    overview = (ROOT / "docs/OVERVIEW.md").read_text("utf8")
    area_targets = set(re.findall(r'<a id="([^"]+)"></a>', overview))
    area_targets.update(slug(h) for h in re.findall(r"(?m)^### (.+)$", overview))
    if missing_areas := AREAS.keys() - area_targets:
        raise ValueError(f"Missing ecosystem guide section for {sorted(missing_areas)}")
    exported = {canonical(row["name"]) for rows in groups.values() for row in rows}
    missing, obsolete = exported - PURPOSES.keys(), PURPOSES.keys() - exported
    if missing or obsolete:
        raise ValueError(f"Update tools/api_purposes: missing={sorted(missing)}, obsolete={sorted(obsolete)}")
    public_api_index(sections)
    for name, svg in figures().items():
        emit(f"music/{name}.svg", svg)
    for language, rows in groups.items():
        language_reference(language, rows)
    check_generated_files()
    counts = ", ".join(f"{LANG[k]} {len(v)}" for k, v in groups.items())
    print(counts.replace(" · preview", " preview"))


def check_generated_files():
    obsolete = sorted(
        path.relative_to(ROOT).as_posix()
        for folder in [*LANG, "music", "figures"]
        for path in (OUT / folder).rglob("*")
        if path.is_file() and path not in written
    )
    messages = []
    if stale:
        messages.append("Stale or missing API reference files:")
        messages.extend(f"  {path}" for path in sorted(stale))
        messages.append("Regenerate with node tools/check_public_api_index.mjs TYPESCRIPT_JS PYTHON --write.")
    if obsolete:
        messages.append("Obsolete generated API reference files:")
        messages.extend(f"  {path}" for path in obsolete)
    if messages:
        raise SystemExit("\n".join(messages))


if __name__ == "__main__":
    main()
