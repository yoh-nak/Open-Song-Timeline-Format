"""Index the SDK-owned surface of the header-only declarations and Rust crate root."""
import re


def comment(lines, i):
    parts = []
    for line in reversed(lines[:i]):
        line = line.strip()
        if line.startswith("#["):
            continue
        if line.startswith("/**") and line.endswith("*/"):
            parts.append(line[3:-2].strip())
            continue
        if not line.startswith("//"):
            break
        parts.append(line.lstrip("/ "))
    return " ".join(reversed(parts))


def signature(lines, i, delimiters):
    result = lines[i].strip()
    while not any(d in result for d in delimiters):
        i += 1
        result += " " + lines[i].strip()
    return result


def row(root, path, line, name, kind, sig, doc, args=(), output=""):
    return dict(name=name, path=path.relative_to(root).as_posix(), line=line + 1,
                kind=kind, signature=sig, doc=doc, args=list(args), output=output, members=[])


def rust(root):
    src = root / "sdk/rust/src"
    library = (src / "lib.rs").read_text("utf8")
    exports = set()
    for match in re.finditer(r"pub use \w+::(\{[^}]+\}|\w+);", library):
        exports.update(n.strip() for n in match[1].strip("{}").split(",") if n.strip())
    rows = {}
    for path in sorted(src.glob("*.rs")):
        lines = path.read_text("utf8").splitlines()
        owner = None
        for i, line in enumerate(lines):
            if line.startswith("}"):
                owner = None
            impl = re.match(r"impl(?:<[^>]+>)? (\w+)(?:<[^>]+>)? \{", line)
            if impl:
                owner = rows.get(impl[1])
            decl = re.match(r"pub (fn|struct|enum) (\w+)", line)
            method = owner and re.match(r"    pub fn (\w+)", line)
            if method or decl:
                kind, name = ("fn", method[1]) if method else decl.groups()
                if not method and path.stem != "lib" and name not in exports:
                    continue
                sig = signature(lines, i, ("{", ";") if kind != "fn" else ("{",)).split("{")[0].rstrip("; ")
                args, result = [], ""
                if kind == "fn":
                    args = re.findall(r"(?:[(,]\s*)(\w+)\s*:(?!:)", sig)
                    result = sig.partition(" -> ")[2] or "()"
                entry = row(root, path, i, name, "function" if kind == "fn" else kind,
                            sig, comment(lines, i), args, result)
                if method:
                    owner["members"].append(entry)
                else:
                    rows[name] = entry
                    owner = entry if kind != "fn" and "{" in line else None
            elif owner and (line.startswith("    pub ") or
                            owner["kind"] == "enum" and re.match(r"    [A-Z]", line)):
                sig = line.strip().removeprefix("pub ").rstrip(",")
                owner["members"].append(dict(name=re.match(r"\w+", sig)[0], signature=sig))
    assert exports <= rows.keys(), exports - rows.keys()
    return list(rows.values())


def cpp(root):
    rows = []
    for path in sorted((root / "sdk/cpp/include/ostf").glob("*.hpp")):
        lines = path.read_text("utf8").splitlines()
        owner, public, detail = None, False, False
        for i, line in enumerate(lines):
            if line.startswith("namespace detail"):
                detail = True
            if line.startswith("} // namespace detail"):
                detail = False
            if line.startswith("};"):
                owner = None
            if line in ("public:", "private:", "protected:"):
                public = line == "public:"
                continue
            if detail or not line.strip() or line.lstrip().startswith(("//", "/*", "#", "}", "namespace ")):
                continue
            member = owner is not None and public and re.match(r"^    \S", line)
            if owner is not None and not member or not member and line.startswith(" "):
                continue
            record = re.match(r"(struct|class|enum class) (\w+)", line)
            if record:
                kind, name = record.groups()
                entry = row(root, path, i, name, kind, line.partition("{")[0].strip(), comment(lines, i))
                rows.append(entry)
                if kind == "enum class":
                    entry["members"] = [dict(name=v.strip(), signature=v.strip())
                                        for v in line.partition("{")[2].partition("}")[0].split(",")]
                else:
                    owner, public = entry, kind == "struct"
                continue
            if member and line.startswith(("    return ", "    :", "    INLINE_UID", "    }")):
                continue
            sig = signature(lines, i, (";", "{")).strip().rstrip(";")
            if "(" in sig and ")" not in sig and "using " not in sig:
                sig = signature(lines, i, (")",)).strip().rstrip(";")
            args, result = [], ""
            alias = re.match(r"using (\w+)", sig)
            constant = re.match(r"inline constexpr .*? (\w+) =", sig)
            operation = re.match(r"(.*?)\b(\w+)\((.*?)\)(?:\s|;|$)", sig)
            if alias:
                name, kind = alias[1], "type"
            elif constant:
                name, kind = constant[1], "value"
            elif operation:
                prefix, name, params = operation.groups()
                kind = "function"
                args = [re.search(r"(\w+)$", p.strip().split(" = ")[0])[1] for p in params.split(",") if p.strip()]
                result = re.sub(r"\b(inline|static|virtual|PLUGIN_API|explicit)\b", "", prefix).strip() or name
                sig = re.split(r"\s+\{(?!\})", sig, maxsplit=1)[0].partition(" : ")[0]
            elif member:
                sig = sig.partition("{")[0].strip()
                name, kind = sig.partition("=")[0].strip().split()[-1], "field"
            else:
                raise ValueError(f"Unrecognized public declaration {path.name}:{i+1}: {line}")
            entry = row(root, path, i, name, kind, sig, comment(lines, i), args, result)
            if member:
                owner["members"].append(entry)
            else:
                rows.append(entry)
    return rows
