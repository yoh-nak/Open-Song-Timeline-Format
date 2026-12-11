import assert from "node:assert/strict";
import { execFileSync } from "node:child_process";
import { access, readFile, writeFile } from "node:fs/promises";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";

const [compilerArgument, pythonArgument, npmTargetArgument, pythonTargetArgument, extra] = process.argv.slice(2);
if (!compilerArgument || !pythonArgument || !npmTargetArgument || !pythonTargetArgument || extra !== undefined) {
  console.error("Usage: node tools/check_installed_sdk_api_groups.mjs TSC PYTHON NPM_CONSUMER PYTHON_SITE");
  process.exit(2);
}

const root = fileURLToPath(new URL("../", import.meta.url));
const compiler = resolve(compilerArgument);
const python = resolve(pythonArgument);
const npmTarget = resolve(npmTargetArgument);
const pythonTarget = resolve(pythonTargetArgument);
const metadata = JSON.parse(await readFile(join(root, "sdk", "typescript", "package.json"), "utf8"));
await access(join(npmTarget, "node_modules", metadata.name, "package.json"));
const timeout = Number(process.env.OSTF_DISTRIBUTION_TIMEOUT_MS ?? 180000);
await access(compiler);
const ts = (await import(pathToFileURL(resolve(dirname(compiler), "../lib/typescript.js")))).default;
assert.equal(ts.version, metadata.devDependencies.typescript,
  "Expected the pinned TypeScript CLI entry (typescript/bin/tsc)");

const { musicXmlConversion, coreToLiteConversionResult, ostfpToLiteConversionResult, sdkOneStabilityProposal } =
  JSON.parse(await readFile(join(root, "sdk", "SCOPE.json"), "utf8"));
const musicXmlOperations = Object.values(musicXmlConversion.operations);
const apiGroups = [
  ["core", "openProject", "open_project"],
  [musicXmlConversion.group,
    [coreToLiteConversionResult.typescript, ostfpToLiteConversionResult.typescript, "projectOstfpToScore",
      ...musicXmlOperations.flatMap(operation => operation.typescript)],
    [coreToLiteConversionResult.python, ostfpToLiteConversionResult.python, "project_ostfp_to_score",
      ...musicXmlOperations.flatMap(operation => operation.python)]],
  ["rendering", "renderPortableDspSerial", "render_portable_dsp_serial"],
  ["audio-analysis", "recomputeImplementationObservationPcm", "recompute_implementation_observation_pcm"],
  ["plugin", "parseDraftToolParameterCatalog", "parse_draft_tool_parameter_catalog"],
  ["tools", "ProjectSyncClient", "ProjectSyncClient"],
  ["validation", "validateOstfp", "validate_ostfp"],
  ["generation", "generateHarmony", "generate_harmony"],
];
const requiredGroups = new Map(apiGroups.map(([name, typescript, python]) => [name,
  { typescript: new Set([typescript].flat()), python: new Set([python].flat()) },
]));
for (const operation of sdkOneStabilityProposal.operations) {
  const group = requiredGroups.get(operation.group);
  assert.ok(group, `Unknown group for SDK 1.0 candidate operation ${operation.id}`);
  for (const language of ["typescript", "python"]) {
    for (const name of operation[language]) group[language].add(name);
  }
}
const groupProbe = join(npmTarget, "check-api-groups.mjs");
await writeFile(groupProbe, `
import assert from "node:assert/strict";
const [packageName, name, ...required] = process.argv.slice(2);
const group = await import(\`\${packageName}/\${name}\`);
const root = await import(packageName);
const names = Object.keys(group);
for (const key of required) {
  assert.ok(Object.hasOwn(group, key), name + "." + key + " is missing from the group");
}
for (const key of names) {
  assert.ok(Object.hasOwn(root, key), name + "." + key + " is missing from the root");
  assert.strictEqual(group[key], root[key], name + "." + key + " differs from the root");
}
console.log(JSON.stringify(names));
`);
const pythonGroupProbe = [
  "import importlib, json, sys",
  "from pathlib import Path",
  "site = Path(sys.argv[1]).resolve()",
  "sys.path.insert(0, str(site))",
  "import ostf_sdk",
  "assert Path(ostf_sdk.__file__).resolve().is_relative_to(site), 'Expected the SDK at the supplied path'",
  "exports = {}",
  "for name in sys.argv[2:]:",
  "    group = importlib.import_module('ostf_sdk.' + name.replace('-', '_'))",
  "    assert Path(group.__file__).resolve().is_relative_to(site), f'Unexpected location for {name}'",
  "    assert len(group.__all__) == len(set(group.__all__)), f'Duplicate public names in {name}'",
  "    for key in group.__all__:",
  "        assert key in ostf_sdk.__all__, f'{name}.{key} is missing from the root'",
  "        assert getattr(group, key) is getattr(ostf_sdk, key), f'{name}.{key} differs from the root'",
  "    exports[name] = sorted(group.__all__)",
  "print(json.dumps(exports))",
].join("\n");
const readPythonGroups = location => JSON.parse(execFileSync(python, [
  "-I", "-S", "-B", "-c", pythonGroupProbe, location, ...apiGroups.map(([name]) => name),
], { cwd: root, timeout, encoding: "utf8" }));
const sourcePythonGroups = readPythonGroups(join(root, "sdk", "python", "src"));
const installedPythonGroups = readPythonGroups(pythonTarget);
function comparePublicNames(label, sourceNames, installedNames) {
  const missing = sourceNames.filter(entry => !installedNames.includes(entry));
  const unexpected = installedNames.filter(entry => !sourceNames.includes(entry));
  assert.ok(missing.length === 0 && unexpected.length === 0,
    `${label} (missing: ${missing.join(", ") || "none"}; unexpected: ${unexpected.join(", ") || "none"})`);
}

let pythonNamesChecked = 0;
for (const [name, required] of requiredGroups) {
  const installedNames = installedPythonGroups[name];
  comparePublicNames(`Python ${name} exports differ between source and wheel`, sourcePythonGroups[name], installedNames);
  for (const entry of required.python) {
    assert.ok(installedNames.includes(entry), `${name}.${entry} is missing from the Python group`);
  }
  pythonNamesChecked += installedNames.length;
}
const groupTypesProbe = join(npmTarget, "check-api-group-types.mts");
const moduleNames = [metadata.name, ...apiGroups.map(([name]) => `${metadata.name}/${name}`)];
await writeFile(groupTypesProbe, [
  ...moduleNames.map((name, index) => `import type * as Api${index} from ${JSON.stringify(name)};`),
].join("\n"));
const typeOptions = {
  strict: true,
  noEmit: true,
  module: ts.ModuleKind.NodeNext,
  target: ts.ScriptTarget.ES2022,
};
const program = ts.createProgram([groupTypesProbe], typeOptions);
const diagnostics = ts.getPreEmitDiagnostics(program);
assert.equal(diagnostics.length, 0, ts.formatDiagnostics(diagnostics, {
  getCanonicalFileName: name => name,
  getCurrentDirectory: () => npmTarget,
  getNewLine: () => "\n",
}));

const checker = program.getTypeChecker();
const exportsByModule = new Map(program.getSourceFile(groupTypesProbe).statements.map(statement => {
  const module = checker.getSymbolAtLocation(statement.moduleSpecifier);
  const names = checker.getExportsOfModule(module).map(symbol => [
    symbol.name, symbol.flags & ts.SymbolFlags.Alias ? checker.getAliasedSymbol(symbol) : symbol,
  ]);
  return [statement.moduleSpecifier.text, new Map(names)];
}));
const rootSymbols = exportsByModule.get(metadata.name);
const groupSources = new Map(apiGroups.map(([name]) => [name,
  join(root, "sdk", "typescript", "src", `${name}-entry.ts`),
]));
const sourceProgram = ts.createProgram([...groupSources.values()], typeOptions);
const sourceChecker = sourceProgram.getTypeChecker();
let declarationsChecked = 0;
let runtimeNamesChecked = 0;
for (const [name, required] of requiredGroups) {
  const groupSymbols = exportsByModule.get(`${metadata.name}/${name}`);
  const sourceFile = sourceProgram.getSourceFile(groupSources.get(name));
  assert.ok(sourceFile, `Missing TypeScript group source: ${name}`);
  const sourceModule = sourceChecker.getSymbolAtLocation(sourceFile);
  assert.ok(sourceModule, `Expected a TypeScript module for ${name}`);
  const sourceNames = sourceChecker.getExportsOfModule(sourceModule).map(symbol => symbol.name);
  comparePublicNames(`TypeScript ${name} exports differ between source and npm`, sourceNames, [...groupSymbols.keys()]);
  // The module namespace type exposes runtime properties and omits type-only exports.
  const sourceRuntimeNames = sourceChecker.getTypeOfSymbolAtLocation(sourceModule, sourceFile)
    .getProperties().map(symbol => symbol.name);
  const installedRuntimeNames = JSON.parse(execFileSync(process.execPath,
    [groupProbe, metadata.name, name, ...required.typescript], { cwd: root, timeout, encoding: "utf8" }));
  comparePublicNames(`JavaScript ${name} exports differ between source and npm`, sourceRuntimeNames, installedRuntimeNames);
  runtimeNamesChecked += installedRuntimeNames.length;
  for (const entry of required.typescript) {
    assert.ok(groupSymbols.has(entry), `${name}.${entry} is missing from the installed TypeScript declarations`);
  }
  for (const [entry, symbol] of groupSymbols) {
    assert.ok(rootSymbols.has(entry), `${name}.${entry} is missing from the root TypeScript declarations`);
    assert.ok(symbol === rootSymbols.get(entry), `${name}.${entry} does not share its root TypeScript declaration`);
    declarationsChecked++;
  }
}
console.log(`PASS all eight installed functional API groups preserve their required entries, root bindings and ${declarationsChecked} TypeScript declarations`);
console.log(`PASS ${runtimeNamesChecked} installed JavaScript group exports match the source groups`);
console.log(`PASS ${pythonNamesChecked} installed Python group exports match the source groups`);
