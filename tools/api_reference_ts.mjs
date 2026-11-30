// Read the declarations used by the package's existing public-index check.
export function describeExport(ts, checker, symbol, decl) {
  const compact = text => text.replace(/\s+/g, " ").trim();
  const doc = ts.displayPartsToString(symbol.getDocumentationComment(checker));
  function declaration(node) {
    if (ts.isTypeAliasDeclaration(node)) return "type " + node.name.text + " = " + node.type.getText();
    if (node.parameters) {
      const sig = checker.getSignatureFromDeclaration(node);
      const result = node.type?.getText() ?? (sig && !node.getSourceFile().fileName.endsWith(".mjs") ? checker.typeToString(sig.getReturnType(), node) : "");
      if (ts.isGetAccessorDeclaration(node)) return "get " + node.name.getText() + ": " + result;
      const name = node.name?.getText() ?? (ts.isConstructorDeclaration(node) ? "constructor" : "");
      const prefix = ts.getModifiers(node)?.some(m => m.kind === ts.SyntaxKind.StaticKeyword) ? "static " : "";
      return prefix + name + "(" + node.parameters.map(p => p.getText()).join(", ") + ")" + (result ? ": " + result : "");
    }
    if (node.type) return (node.name?.getText() ?? "") + (node.questionToken ? "?" : "") + ": " + node.type.getText();
    if (node.initializer && !ts.isClassDeclaration(node)) return node.name.getText() + ": " + checker.typeToString(checker.getTypeAtLocation(node.name), node);
    return node.name?.getText() ?? symbol.name;
  }
  const members = (decl.members ?? []).filter(m =>
    !(m.name && ts.isPrivateIdentifier(m.name)) && !ts.getModifiers(m)?.some(mod =>
      mod.kind === ts.SyntaxKind.PrivateKeyword || mod.kind === ts.SyntaxKind.ProtectedKeyword));
  const fn = ts.isFunctionDeclaration(decl);
  const kind = fn ? "function" : ts.isClassDeclaration(decl) ? "class" :
    ts.isInterfaceDeclaration(decl) ? "interface" : ts.isTypeAliasDeclaration(decl) ? "type" : "value";
  return {kind, runtime: Boolean(symbol.flags & ts.SymbolFlags.Value), doc,
    args: decl.parameters?.map(p => p.name.getText()) ?? [],
    output: fn ? compact(decl.type?.getText() ?? checker.typeToString(checker.getSignatureFromDeclaration(decl).getReturnType(), decl)) : "",
    signature: compact(declaration(decl)),
    members: members.map(m => ({name: m.name?.getText() ?? "constructor", signature: compact(declaration(m)),
      args: ts.isGetAccessorDeclaration(m) ? undefined : m.parameters?.map(p => p.name.getText()),
      output: m.type?.getText() ?? "", static: Boolean(ts.getModifiers(m)?.some(k => k.kind === ts.SyntaxKind.StaticKeyword)),
      doc: m.name ? ts.displayPartsToString(checker.getSymbolAtLocation(m.name)?.getDocumentationComment(checker) ?? []) : ""}))};
}
