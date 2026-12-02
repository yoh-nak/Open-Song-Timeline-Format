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

export function schemaRows(root) {
  const rows = new Map();
  function visit(schema, pointer, label, required = false) {
    const rules = Object.create(null);
    const children = [];
    rows.set(pointer, { schema, rules, children, label, required });
    if (typeof schema === "boolean") return;
    for (const [key, value] of Object.entries(schema)) {
      const path = pointer + "/" + token(key);
      if (maps.has(key) || arrays.has(key)) {
        if (!Object.keys(value).length) rules[key] = value;
        for (const [name, child] of Object.entries(value)) {
          children.push(path + "/" + token(name));
          visit(child, path + "/" + token(name), key === "properties" ? name : `${key} · ${name}`,
            key === "properties" && Array.isArray(schema.required) && schema.required.includes(name));
        }
      } else if (singles.has(key)) {
        children.push(path);
        visit(value, path, key === "items" ? "items []" : key);
      } else if (key !== "$ref") {
        rules[key] = value;
      }
    }
  }
  visit(root, "", "(root)");
  return rows;
}

function page(title, body) {
  return Buffer.from(`<!doctype html>
<html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width">
<title>${escape(title)}</title><style>
html{color-scheme:light dark}
body{font:1rem/1.5 system-ui,sans-serif;max-width:78rem;margin:auto;padding:clamp(.6rem,2vw,1.5rem)}
code,pre{overflow-wrap:anywhere;white-space:pre-wrap}
.tree{list-style:none;margin:0;padding-inline-start:.9rem}
details>ul.tree{border-inline-start:1px solid #8887;margin-inline-start:.35rem}
.tree li{position:relative;margin:.2rem 0}
details>ul.tree>li::before{content:"";position:absolute;inset-inline-start:-.9rem;top:.75rem;width:.65rem;border-top:1px solid #8887}
summary{cursor:pointer;padding:.16rem .35rem}
.tree details:target>summary{outline:2px solid currentColor;border-radius:.3rem}
.kind,.required{font-size:.82rem;margin-inline-start:.5rem;border:1px solid #8889;border-radius:.3rem;padding:.05rem .3rem}
.rules{margin:.25rem .4rem .35rem}
pre{background:#8881;padding:.6rem;border-radius:.3rem;margin:.25rem 0}
button{font:inherit;margin-inline-end:.4rem}
.refs{margin-block:.25rem .6rem}
</style><main><h1>${escape(title)}</h1>${body}</main></html>\n`);
}

const treeControls = `<p><button type="button" id="expand" hidden>Explore all / 全部開く</button>
<button type="button" id="collapse" hidden>Close branches / 折りたたむ</button></p>`;

const treeScript = `<script>
(() => {
  const tree = document.getElementById("parameter-tree");
  const expand = document.getElementById("expand");
  const collapse = document.getElementById("collapse");
  for (const button of [expand, collapse]) {
    button.hidden = false;
    button.addEventListener("click", () => {
      for (const branch of tree.querySelectorAll("details[id]")) branch.open = branch.id === "schema" || button === expand;
    });
  }
  function revealTarget() {
    let id;
    try { id = decodeURIComponent(location.hash.slice(1)); } catch { return; }
    const target = document.getElementById(id);
    if (!target || !tree.contains(target)) return;
    for (let node = target; node && node !== tree; node = node.parentElement) {
      if (node.tagName === "DETAILS") node.open = true;
    }
    target.scrollIntoView({ block: "nearest" });
  }
  window.addEventListener("hashchange", revealTarget);
  revealTarget();
})();
</script>`;

function targetForReference(documents, id, reference) {
  const target = new URL(reference, id);
  const fragment = decodeURIComponent(target.hash.slice(1));
  target.hash = "";
  const document = documents.get(target.href);
  if (!document?.rows.has(fragment)) throw new Error(`Missing reference page target: ${id} ${reference}`);
  return { document, fragment };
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
    const destinations = new Map();
    function renderNode(pointer) {
      const { schema, rules, children, label, required } = rows.get(pointer);
      const own = anchor(pointer);
      const type = Array.isArray(schema.type) ? schema.type.join(" | ") : schema.type;
      const kind = type ?? (typeof schema === "boolean" ? String(schema) : "");
      let body = "";
      if (typeof schema.$ref === "string") {
        const { document: other, fragment } = targetForReference(documents, id, schema.$ref);
        const href = other.name + "#" + encodeURIComponent(anchor(fragment));
        body += '<p class="refs"><code>$ref</code> → <a href="' + escape(href) + '"><code>' +
          escape(posix.basename(other.path) + (fragment ? " #" + fragment : "")) + "</code></a></p>";
        if (other !== document) destinations.set(other.path, other);
      }
      body += '<details class="rules"><summary>Keywords / 制約・説明</summary><p><code>' + escape(pointer || "(root)") +
        '</code></p><pre>' + escape(JSON.stringify(typeof schema === "boolean" ? schema : rules, null, 2)) + "</pre></details>";
      if (children.length) {
        body += '<ul class="tree">' + children.map(renderNode).join("\n") + "</ul>";
      }
      return '<li><details id="' + escape(own) + '"' + (pointer === "" ? " open" : "") +
        '><summary><code>' + escape(label) + '</code>' +
        (kind ? '<span class="kind">' + escape(kind) + '</span>' : '') +
        (required ? '<span class="required">required / 必須</span>' : '') +
        '</summary>' + body + '</details></li>';
    }
    const intro = '<p><a href="index.html">All schemas</a> · <a href="../' + escape(path) +
      '">Schema JSON</a></p><p><code>' + escape(id) + "</code></p><p>SHA-256 <code>" + escape(sha256) + "</code></p>";
    const tree = '<ul id="parameter-tree" class="tree">' + renderNode("") + "</ul>";
    pages.set("reference/" + name, page(posix.basename(path), intro + treeControls + tree + treeScript));
    const crossLinks = [...destinations.values()].map(other =>
      '<a href="' + escape(other.name) + '">' + escape(posix.basename(other.path)) + "</a>");
    index.push('<li><a href="' + escape(name) + '">' + escape(posix.basename(path)) + "</a> (" + rows.size + ")" +
      (crossLinks.length ? '<div class="refs"><code>$ref</code> → ' + crossLinks.join(" · ") + "</div>" : "") + "</li>");
  }
  if (pages.size !== documents.size) throw new Error("Colliding schema reference filenames");
  pages.set(referenceEntryPoint, page("OSTF 6.0 JSON trees", "<p>Open a schema to expand its fields, array items, conditions and definitions. " +
    "Links marked <code>$ref</code> connect the trees, even across files. " +
    "Read each branch in the context of its conditions and references.</p>" +
    '<p lang="ja">形式ごとの全項目をツリーで確認できます。配列要素や条件分岐も展開し、' +
    '<code>$ref</code> を開くと別ファイルの該当項目へ移動します。</p><p><a href="../normative/spec/6.0/SPECIFICATION.md">' +
    "Specification / 規格本文</a></p><ul>" + index.join("\n") + "</ul>"));
  return pages;
}
