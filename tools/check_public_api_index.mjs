import { describeExport } from "./api_reference_ts.mjs";
import assert from "node:assert/strict";
import { spawnSync } from "node:child_process";
import { readFile, writeFile } from "node:fs/promises";
import { dirname, join, relative, resolve, sep } from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";

const [compilerPath, python, mode] = process.argv.slice(2);
if (!compilerPath || !python || (mode !== undefined && mode !== "--write") || process.argv.length > 5) {
  throw new Error("Usage: node tools/check_public_api_index.mjs TYPESCRIPT_JS PYTHON [--write]");
}
const root = fileURLToPath(new URL("../sdk/", import.meta.url));
const ts = (await import(pathToFileURL(resolve(compilerPath)))).default;
const configFile = join(root, "typescript", "tsconfig.json");
const config = ts.readConfigFile(configFile, ts.sys.readFile);
if (config.error) throw new Error(ts.flattenDiagnosticMessageText(config.error.messageText, "\n"));
const settings = ts.parseJsonConfigFileContent(config.config, ts.sys, dirname(configFile));
const sqlite = join(root, "typescript", "storage", "sqlite.mjs");
const program = ts.createProgram([...settings.fileNames, sqlite], { ...settings.options, allowJs: true, noEmit: true });
const checker = program.getTypeChecker();
function tsExports(path) {
  const module = checker.getSymbolAtLocation(program.getSourceFile(path));
  return checker.getExportsOfModule(module).map(symbol => {
    const actual = symbol.flags & ts.SymbolFlags.Alias ? checker.getAliasedSymbol(symbol) : symbol;
    const decl = actual.valueDeclaration ?? actual.declarations?.[0];
    assert.ok(decl, "Unresolved public declaration: " + symbol.name);
    const file = decl.getSourceFile();
    const location = relative(root, file.fileName).split(sep).join("/");
    assert.ok(location.startsWith("typescript/"), "Public declaration outside SDK: " + symbol.name);
    return [symbol.name, location, file.getLineAndCharacterOfPosition(decl.getStart()).line + 1, describeExport(ts, checker, actual, decl)];
  });
}

const query = `
import ast, inspect, json, sys
from pathlib import Path
root = Path(sys.argv[1]).resolve()
sys.path.insert(0, str(root / "python/src"))
import ostf_sdk
modules = {}
for module in list(sys.modules.values()):
    name = getattr(module, "__name__", "")
    if not (name == "ostf_sdk" or name.startswith("ostf_sdk.")):
        continue
    path = Path(module.__file__)
    declarations = {}
    for node in ast.parse(path.read_bytes()).body:
        if isinstance(node, (ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)):
            declarations[node.name] = node.lineno
        elif isinstance(node, (ast.Assign, ast.AnnAssign)):
            for key in (node.targets if isinstance(node, ast.Assign) else [node.target]):
                if isinstance(key, ast.Name):
                    declarations[key.id] = node.lineno
    modules[name] = (module, path.relative_to(root).as_posix(), declarations)
assert len(set(ostf_sdk.__all__)) == len(ostf_sdk.__all__)
rows = []
for name in ostf_sdk.__all__:
    obj = getattr(ostf_sdk, name)
    possible = [(module, path, lines) for module, path, lines in modules.values()
                if name in lines and getattr(module, name, None) is obj]
    assert possible, name
    module, path, lines = next((item for item in possible if item[0] == inspect.getmodule(obj)), possible[0])
    rows.append([name, path, lines[name]])
print(json.dumps(rows))
`;
const py = spawnSync(python, ["-I", "-c", query, root], { encoding: "utf8" });
assert.equal(py.status, 0, py.stderr || py.error?.message);
const sections = [
  ["TypeScript / JavaScript", tsExports(join(root, "typescript", "src", "index.ts"))],
  ["TypeScript / JavaScript · storage/sqlite", tsExports(sqlite)],
  ["Python · ostf_sdk", JSON.parse(py.stdout)],
];
const lines = ["# OSTF SDK public API index", "",
  "[![English](../docs/images/nav/lang-en.svg)](../docs/read/en/sdk/PUBLIC_API_INDEX.md) [![日本語](../docs/images/nav/lang-ja.svg)](../docs/read/ja/sdk/PUBLIC_API_INDEX.md) [![Español](../docs/images/nav/lang-es.svg)](../docs/read/es/sdk/PUBLIC_API_INDEX.md) [![简体中文](../docs/images/nav/lang-zh.svg)](../docs/read/zh/sdk/PUBLIC_API_INDEX.md)", "",
  "[Illustrated reference by programming language](reference/README.md) · Start with a musical task or select a name to read when to use it, what it gives you, and its declaration. The TypeScript index includes type-only exports. The Python index covers the names in `ostf_sdk.__all__`. [Operation semantics, limitations and examples](API_REFERENCE.md)", ""];
for (const [title, rows] of sections) {
  lines.push("## " + title, "", "| Public name | Declaration |", "|---|---|");
  for (const [name, path, line] of rows.sort(([a], [b]) => a < b ? -1 : a > b ? 1 : 0)) {
    lines.push("| `" + name + "` | [" + path.split("/").at(-1) + "](" + path + "#L" + line + ") |");
  }
  lines.push("");
}
const index = join(root, "PUBLIC_API_INDEX.md");
const output = lines.join("\n");
if (mode === "--write") await writeFile(index, output);
else assert.ok((await readFile(index, "utf8")).replaceAll("\r\n", "\n") === output, "Public API index differs from source declarations");
const guide = spawnSync(python, ["-I", "-X", "utf8", join(root, "../tools/build_api_reference.py"), ...(mode ? [mode] : [])], {
  input: JSON.stringify(sections), encoding: "utf8", maxBuffer: 8 * 1024 * 1024
});
assert.equal(guide.status, 0, guide.stderr || guide.error?.message);
console.log(guide.stdout.trim());
console.log(sections.map(([name, rows]) => name + " " + rows.length).join(", "));
