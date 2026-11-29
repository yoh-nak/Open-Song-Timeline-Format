import { posix } from "node:path";

export const referenceEntryPoint = "reference/index.html";
export const referencePathForSchema = path => "reference/" + posix.basename(path, ".schema.json") + ".html";

const maps = new Set(["$defs", "properties", "patternProperties", "dependentSchemas"]);
const arrays = new Set(["allOf", "anyOf", "oneOf", "prefixItems"]);
const singles = new Set(["items", "contains", "additionalProperties", "propertyNames", "not",
  "if", "then", "else", "unevaluatedProperties", "unevaluatedItems", "contentSchema"]);

const escape = value => String(value).replaceAll("&", "&amp;").replaceAll("<", "&lt;")
  .replaceAll(">", "&gt;").replaceAll('"', "&quot;");
const token = value => value.replaceAll("~", "~0").replaceAll("/", "~1");
const anchor = pointer => "schema" + pointer;

function schemaRows(root) {
  const rows = new Map();
  function visit(schema, pointer) {
    const rules = Object.create(null);
    const children = [];
    rows.set(pointer, { schema, rules, children });
    if (typeof schema === "boolean") return;
    for (const [key, value] of Object.entries(schema)) {
      const path = pointer + "/" + token(key);
      if (maps.has(key) || arrays.has(key)) {
        if (!Object.keys(value).length) rules[key] = value;
        for (const [name, child] of Object.entries(value)) {
          children.push(path + "/" + token(name));
          visit(child, path + "/" + token(name));
        }
      } else if (singles.has(key)) {
        children.push(path);
        visit(value, path);
      } else if (key !== "$ref") {
        rules[key] = value;
      }
    }
  }
  visit(root, "");
  return rows;
}

function page(title, body) {
  return Buffer.from(`<!doctype html>
<html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width">
<title>${escape(title)}</title><style>
body{font:1rem/1.5 system-ui,sans-serif;max-width:78rem;margin:auto;padding:1.5rem}
code,pre{overflow-wrap:anywhere;white-space:pre-wrap}article{padding:1rem 0;border-top:1px solid #888}
article:target{border-inline-start:.3rem solid currentColor;padding-inline-start:.6rem}
</style><main><h1>${escape(title)}</h1>${body}</main></html>\n`);
}

/** Generate informative pages from the exact public-layout schemas; all navigation is offline. */
export function buildSchemaReference(files, schemaForId) {
  const documents = new Map();
  for (const { id, path, sha256 } of files) {
    if (!id) continue;
    const name = posix.basename(referencePathForSchema(path));
    documents.set(id, { name, path, sha256, rows: schemaRows(schemaForId(id)) });
  }
  const pages = new Map();
  const index = [];
  for (const [id, document] of documents) {
    const { name, path, sha256, rows } = document;
    const sections = [];
    for (const [pointer, { schema, rules, children }] of rows) {
      const own = anchor(pointer);
      let body = "<pre>" + escape(JSON.stringify(typeof schema === "boolean" ? schema : rules, null, 2)) + "</pre>";
      if (typeof schema.$ref === "string") {
        const target = new URL(schema.$ref, id);
        const fragment = decodeURIComponent(target.hash.slice(1));
        target.hash = "";
        const other = documents.get(target.href);
        if (!other?.rows.has(fragment)) throw new Error(`Missing reference page target: ${id} ${schema.$ref}`);
        const href = other.name + "#" + encodeURIComponent(anchor(fragment));
        body += '<p><code>$ref</code> <a href="' + escape(href) + '"><code>' + escape(schema.$ref) + "</code></a></p>";
      }
      if (children.length) {
        body += "<details><summary>Child schemas (" + children.length + ")</summary><ul>" + children.map(child =>
          '<li><a href="#' + escape(encodeURIComponent(anchor(child))) + '"><code>' + escape(child) + "</code></a></li>"
        ).join("") + "</ul></details>";
      }
      sections.push('<article id="' + escape(own) + '"><h2><code>' + escape(pointer || "(root)") + "</code></h2>" + body + "</article>");
    }
    const intro = '<p><a href="index.html">All schemas</a> · <a href="../' + escape(path) +
      '">Schema JSON</a></p><p><code>' + escape(id) + "</code></p><p>SHA-256 <code>" + escape(sha256) + "</code></p>";
    pages.set("reference/" + name, page(posix.basename(path), intro + sections.join("\n")));
    index.push('<li><a href="' + escape(name) + '">' + escape(posix.basename(path)) + "</a> (" + rows.size + ")</li>");
  }
  if (pages.size !== documents.size) throw new Error("Colliding schema reference filenames");
  pages.set(referenceEntryPoint, page("OSTF 6.0 schema reference", "<p>Look up a field by its JSON Pointer. " +
    "Each entry shows local keywords and links to its child schemas and references. " +
    "Apply the surrounding conditions and referenced schemas when interpreting a field.</p>" +
    '<p lang="ja">項目名やJSON Pointerでページ内を検索できます。必須項目は親の <code>required</code> にあります。' +
    '条件分岐と参照先も併せて読んでください。</p><p><a href="../normative/spec/6.0/SPECIFICATION.md">' +
    "Specification / 規格本文</a></p><ul>" + index.join("\n") + "</ul>"));
  return pages;
}
