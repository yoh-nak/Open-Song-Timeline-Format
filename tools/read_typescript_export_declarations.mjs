import assert from "node:assert/strict";
import { createHash } from "node:crypto";
import { isAbsolute, relative, sep } from "node:path";

export function readTypeScriptExports(ts, file, packageDirectory) {
  const program = ts.createProgram([file], {
    allowJs: true, noEmit: true, module: ts.ModuleKind.NodeNext, target: ts.ScriptTarget.ES2022,
  });
  const source = program.getSourceFile(file);
  assert.ok(source, "Missing installed declaration: " + file);
  const checker = program.getTypeChecker();
  const symbol = checker.getSymbolAtLocation(source);
  assert.ok(symbol, "Expected a TypeScript module: " + file);
  const printer = ts.createPrinter({ removeComments: true, newLine: ts.NewLineKind.LineFeed });
  const resolveAlias = entry => entry.flags & ts.SymbolFlags.Alias ? checker.getAliasedSymbol(entry) : entry;
  const packagedDeclaration = declaration => {
    const declarationFile = declaration.getSourceFile();
    const path = relative(packageDirectory, declarationFile.fileName);
    const parts = path.split(sep);
    return declarationFile.isDeclarationFile && !isAbsolute(path) &&
      parts[0] !== ".." && !parts.includes("node_modules");
  };
  const declarationText = declaration => ({
    text: printer.printNode(ts.EmitHint.Unspecified, declaration, declaration.getSourceFile()).replaceAll("\r\n", "\n"),
    variableKind: ts.isVariableDeclaration(declaration) ? declaration.parent.flags & ts.NodeFlags.BlockScoped : null,
  });
  const dependencyCache = new Map();
  function declarationDependencies(declaration) {
    if (dependencyCache.has(declaration)) return dependencyCache.get(declaration);
    const dependencies = new Set();
    function visit(node) {
      let reference;
      if (ts.isTypeReferenceNode(node)) reference = node.typeName;
      if (ts.isExpressionWithTypeArguments(node)) reference = node.expression;
      if (ts.isTypeQueryNode(node)) reference = node.exprName;
      if (ts.isImportTypeNode(node)) reference = node.qualifier;
      if (reference) {
        const name = ts.isQualifiedName(reference) ? reference.right
          : ts.isPropertyAccessExpression(reference) ? reference.name : reference;
        const target = checker.getSymbolAtLocation(name);
        for (const dependency of (target && resolveAlias(target).declarations) ?? []) {
          if (!ts.isTypeParameterDeclaration(dependency) && packagedDeclaration(dependency)) dependencies.add(dependency);
        }
      }
      ts.forEachChild(node, visit);
    }
    visit(declaration);
    dependencyCache.set(declaration, dependencies);
    return dependencies;
  }
  const exports = new Map(checker.getExportsOfModule(symbol).map(entry => {
    const actual = resolveAlias(entry);
    assert.ok(actual.declarations?.length, "Unresolved installed declaration: " + file + " (" + entry.name + ")");
    const exported = new Set(actual.declarations);
    const reachable = new Set(exported);
    for (const declaration of reachable) {
      if (!packagedDeclaration(declaration)) continue;
      for (const dependency of declarationDependencies(declaration)) reachable.add(dependency);
    }
    const dependencies = [...reachable].filter(declaration => !exported.has(declaration))
      .map(declaration => JSON.stringify(declarationText(declaration))).sort();
    const declarations = actual.declarations.map(declarationText);
    const direct = createHash("sha256").update(JSON.stringify(declarations)).digest("hex");
    const digest = createHash("sha256").update(JSON.stringify({ declarations, dependencies })).digest("hex");
    return [entry.name, { direct, digest }];
  }));
  assert.ok(exports.size, "Expected TypeScript public names: " + file);
  return exports;
}
