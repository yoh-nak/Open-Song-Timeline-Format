"""Generate GitHub-readable API guides and local figures for the supported bindings."""
import ast
from collections import defaultdict
from functools import lru_cache
from html import escape
import json
from pathlib import Path
import re
import sys
from textwrap import wrap

sys.path.insert(0, str(Path(__file__).resolve().parent))
from api_reference_native import cpp, rust
from api_reference_examples import INTRO

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "sdk/reference"
LANG = {"typescript": "TypeScript", "javascript": "JavaScript", "python": "Python",
        "cpp": "C++ · preview", "rust": "Rust · preview"}
TOPICS = [
    ("tools", r"tool[-_]|tools_vst", "ツールを発見し、編集を提案する", "Discover tools and propose edits"),
    ("exchange", r"efficient|checkpoint|sqlite", "差分を交換してトランザクションを保存する", "Exchange changes and persist transactions"),
    ("sessions", r"session", "セッションの参加・同期・再開を扱う", "Inspect and resume sessions"),
    ("generation", r"generation|adoption|musical.snapshot", "生成の入力・候補・採用を追う", "Track generation inputs, candidates and adoption"),
    ("audio", r"dsp|expression", "演奏表現と信号処理を扱う", "Interpret expression and process audio"),
    ("evidence", r"profile|evidence", "対応能力・根拠・再現性を確かめる", "Check capabilities and reproducibility"),
    ("migrate", r"conversion|lite", "Liteの譜面を読み、版や形式を変換する", "Read Lite and convert formats"),
    ("archive", r"ostfp|zip|package|manifest|unicode", "プロジェクトを開き、宣言・素材・参照をたどる", "Open packages and resolve resources"),
    ("score", r"score|core|validat|time.map|history", "譜面・ノート・時間軸・編集履歴を調べる", "Read scores, notes, timing and history"),
    ("bytes", r".", "原本のバイト・版・診断を扱う", "Retain bytes and inspect diagnostics"),
]
NARRATIVE = (ROOT / "sdk/API_REFERENCE.md").read_text("utf8")
SECTIONS = re.split(r"(?m)(?=^#{2,3} )", NARRATIVE)
BACK = "../../.."
written = set()


def emit(path, body):
    path = OUT / path
    written.add(path)
    if path.exists() and path.read_text("utf8") == body:
        return
    if "--write" not in sys.argv:
        raise ValueError(f"API reference is stale: {path.relative_to(ROOT)}")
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
    for base in [ROOT / "examples/sdk", ROOT / f"sdk/{tests}/tests"]:
        for ext in extensions:
            for path in sorted(base.rglob("*." + ext), key=lambda p: p.as_posix()):
                for i, line in enumerate(path.read_text("utf8").splitlines(), 1):
                    for name in re.findall(r"\b(\w+)\s*\(", line):
                        found.setdefault(name, f"{BACK}/{path.relative_to(ROOT).as_posix()}#L{i}")
    return found


def blocks(value, width):
    # Split long identifiers without relying on browser-specific text clipping.
    return wrap(value, width, break_on_hyphens=False) or ["—"]


def diagram(record):
    name, args, out = record["name"], record["args"], record["output"]
    if record["kind"] == "function":
        labels = ["Inputs", "Call", "Result"]
        cells = [", ".join(args) or "()", name, out or "See declaration"]
    else:
        labels = ["Use in", record["kind"].title(), "Members / shape"]
        fields = [m["name"] for m in record["members"]]
        shape = ", ".join(fields[:4]) + (" …" if len(fields) > 4 else "")
        cells = [Path(record["path"]).name, name, shape or record["signature"].partition("=")[2].strip() or record["kind"]]
    # A long union or a record literal is expanded in full in the text directly below the diagram.
    wrapped = [blocks(s, width) for s, width in zip(cells, [34, 37, 36])]
    for lines in wrapped:
        if len(lines) > 5:
            lines[4:] = [lines[4].rstrip() + " …"]
    height = 53 + 17 * max(map(len, wrapped))
    nodes = []
    for i, (lines, label, bg) in enumerate(zip(wrapped, labels, ["#18384c", "#17483e", "#333656"])):
        x = 2 + 258 * i
        nodes.append(f'<rect x="{x}" y="2" width="239" height="{height-4}" rx="9" fill="{bg}"/><text x="{x+11}" y="22" fill="#bde5dc" font-size="12">{label}</text>')
        for j, line in enumerate(lines):
            nodes.append(f'<text x="{x+11}" y="{44+j*17}" fill="white" font-family="monospace" font-size="10">{escape(line)}</text>')
        if i < 2:
            nodes.append(f'<path d="M{x+241} {height//2}h12m-4 -4 4 4-4 4" fill="none" stroke="#688594" stroke-width="2"/>')
    title = escape(" → ".join(cells))
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 758 {height}" role="img" aria-label="{title}" font-family="sans-serif"><title>{title}</title>' + "".join(nodes) + '</svg>\n'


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
    header += INTRO[language].strip().splitlines() + ["", "## 目的から探す / By task", ""]
    alphabetical = []
    anchors = {}
    for key, entries in grouped.items():
        seen = defaultdict(int)
        for row in entries:
            base = slug(row["name"])
            index = seen[base]
            anchors[id(row)] = base + (f"-{index}" if index else "")
            seen[base] += 1
    for key, _, ja, en in TOPICS:
        if key not in grouped:
            continue
        header.append(f"- [{ja} / {en}]({key}.md) ({len(grouped[key])})")
        lines = [f"# {title} · {en}", "", ja + "。", "", "[言語別索引 / Index](README.md)", ""]
        for row in grouped[key]:
            name = row["name"]
            anchor = anchors[id(row)]
            suffix = anchor[len(slug(name)):]
            alphabetical.append((name, f"[{name}]({key}.md#{anchor})"))
            image_lang = "typescript" if language == "javascript" else language
            img = f"figures/{image_lang}/api-{name}{suffix}.svg"
            emit(img, diagram(row))
            lines += [f"## {name}", "", f"![{name} · {row['kind']}](../{img})", ""]
            if row["doc"]:
                lines += [row["doc"].strip(), ""]
            is_fn = row["kind"] == "function"
            signature = row["signature"]
            if is_fn:
                words = re.sub(r"([a-z0-9])([A-Z])", r"\1 \2", name).replace("_", " ").split()
                if words and words[0].lower() in ACTIONS:
                    subject = " ".join(words[1:])
                    lines += [f"**用途**　{subject} — {ACTIONS[words[0].lower()]}。", ""]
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
                method_figures = []
                for m in row["members"]:
                    sig = m["signature"]
                    if language == "javascript":
                        owner = name if m.get("static") else "instance"
                        if m["name"] == "constructor":
                            sig = "new " + name + "(" + ", ".join(m.get("args", [])) + ")"
                        else:
                            sig = owner + "." + m["name"] + ("(" + ", ".join(m["args"]) + ")" if "args" in m else "")
                    if (m.get("kind") == "function" or "args" in m and "kind" not in m) and m["name"] != "__init__":
                        ident = name + "." + m["name"]
                        member_path = f"figures/{image_lang}/api-{ident}.svg"
                        emit(member_path, diagram(dict(row, kind="function", name=ident, args=m.get("args", []),
                                                       output=m.get("output") or m["signature"].partition("): ")[2] or (name if m["name"] == "constructor" else "See declaration"))))
                        method_figures.append(f"![{ident}](../{member_path})")
                    lines += ["- " + inline(sig) + (" — " + " ".join(m["doc"].split()) if m.get("doc") else "")]
                if method_figures:
                    lines += ["", "<details><summary>メソッドの入出力を見る / Method diagrams</summary>", "", *method_figures, "", "</details>"]
                lines += [""]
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
    header += ["", "## 公開名一覧 / A–Z", ""]
    header.extend("- " + entry for _, entry in sorted(alphabetical, key=lambda pair: pair[0].lower()))
    emit(f"{language}/README.md", "\n".join(header) + "\n")


ACTIONS = {
    "read": "指定した入力から保存済みの情報を読み取る", "inspect": "保存状態を調べ、対象の情報を取り出す",
    "verify": "参照・識別情報・条件の一致を確認する", "validate": "対象範囲を検査し、診断を得る",
    "render": "指定した入力と処理条件から出力を計算する", "write": "指定範囲の編集結果を書き出す",
    "migrate": "対応する版へデータを移行する", "resolve": "参照先を特定する",
    "make": "指定した要素から交換用の値を組み立てる", "stage": "編集候補を準備する",
    "adopt": "検査した候補を採用する", "describe": "呼び出し側が使える能力を調べる",
    "select": "条件に合う候補を選ぶ", "open": "入力を開いて読み取り用の結果を得る",
    "expand": "簡略表現を展開する", "collapse": "対応範囲を確認して簡略表現にまとめる",
    "apply": "指定された変更を適用する", "collect": "対象の項目を集める",
    "sample": "指定した位置で値を求める", "project": "目的に必要なデータを取り出す",
    "record": "観測した結果を記録する", "compare": "入力間の対応や差を調べる",
}


def inline(value):
    fence = "\x60\x60" if "\x60" in value else "\x60"
    return fence + value + fence


def main():
    sections = json.load(sys.stdin)
    ts = [dict(record, name=name, path="sdk/" + path, line=line)
          for _, rows in sections[:2] for name, path, line, record in rows]
    py = python(sections[2][1])
    # Equivalent bindings frequently document an operation in just one language.
    canonical = lambda name: name.replace("_", "").lower()
    doc_by_name = {canonical(r["name"]): r["doc"] for r in ts + py if r["doc"]}
    for r in ts + py:
        if not r["doc"]:
            r["doc"] = doc_by_name.get(canonical(r["name"]), "")
    groups = dict(typescript=ts, javascript=[r for r in ts if r["runtime"]], python=py,
                  cpp=cpp(ROOT), rust=rust(ROOT))
    for language, rows in groups.items():
        language_reference(language, rows)
    counts = ", ".join(f"{LANG[k]} {len(v)}" for k, v in groups.items())
    for folder in [*LANG, "figures"]:
        for path in (OUT / folder).rglob("*"):
            if path.is_file() and path not in written:
                if "--write" in sys.argv and path.suffix == ".svg" and path.name.startswith("api-") and path.parent.parent == OUT / "figures":
                    path.unlink()
                else:
                    raise ValueError(f"Obsolete generated API file: {path.relative_to(ROOT)}")
    print(counts.replace(" · preview", " preview"))


if __name__ == "__main__":
    main()
