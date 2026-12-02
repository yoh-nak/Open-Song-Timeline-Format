import { mkdir, readFile, readdir, writeFile } from "node:fs/promises";
import { basename, join } from "node:path";
import { schemaRows } from "./edition_schema_reference.mjs";
import { coreNoteLabels, label, languageNames } from "./schema_diagram_labels.mjs";
import { toolsMessages } from "./schema_diagram_tools.mjs";

const [atlas, draft, destination, extra] = process.argv.slice(2);
if (!atlas || !draft || !destination || extra !== undefined) {
  throw new Error("Usage: node tools/build_schema_tree_images.mjs ATLAS_DIRECTORY DRAFT_DIRECTORY NEW_DIRECTORY");
}

const escape = value => String(value).replaceAll("&", "&amp;").replaceAll("<", "&lt;")
  .replaceAll(">", "&gt;").replaceAll('"', "&quot;");
const width = 1300;
const lineHeight = 19;
const diagramName = path => basename(path, ".schema.json");

// Full-width characters take roughly two columns. Break long IDs without truncation.
function wrap(input, limit) {
  const result = [];
  let line = "";
  let columns = 0;
  for (const character of String(input)) {
    const span = /[\u2e80-\uffff]/u.test(character) ? 2 : 1;
    if (character === "\n" || columns + span > limit) {
      result.push(line);
      line = "";
      columns = 0;
    }
    if (character === "\n") continue;
    line += character;
    columns += span;
  }
  if (line) result.push(line);
  return result;
}

function svg(title, caption, height, content, language) {
  return `<svg xmlns="http://www.w3.org/2000/svg" width="${width}" height="${height}" viewBox="0 0 ${width} ${height}" role="img" xml:lang="${language}" aria-labelledby="title desc">
<title id="title">${escape(title)}</title><desc id="desc">${escape(caption)}</desc>
<style>text{font:14px Consolas,"Yu Gothic","Microsoft YaHei","Noto Sans CJK SC",monospace;fill:#163843}.title{font:bold 26px Arial,"Yu Gothic",sans-serif}.head{font-weight:bold}.meta{fill:#345c68}.ref{fill:#124c99}.tree{stroke:#809b9f;stroke-width:1.2;fill:none}</style>
<rect width="${width}" height="${height}" fill="#f6faf9"/>
<rect x="10" y="10" width="1280" height="67" rx="10" fill="#d9ebe4"/>
<text x="27" y="39" class="title">${escape(title)}</text>
<text x="28" y="64" class="meta">${escape(caption)}</text>
${content}
</svg>\n`;
}

const text = (x, y, value, style = "") =>
  `<text x="${x}" y="${y}" xml:space="preserve"${style ? ` class="${style}"` : ""}>${escape(value)}</text>`;

const diagramPath = pointer => pointer || "(root)";
const numbered = (document, pointer) => document.numbers.get(pointer);

function targetOf(documents, source, reference) {
  const url = new URL(reference, source.id);
  const pointer = decodeURIComponent(url.hash.slice(1));
  url.hash = "";
  const target = documents.get(url.href);
  if (!target?.rows.has(pointer)) throw new Error(`Missing SVG reference target: ${source.id} ${reference}`);
  return { target, pointer };
}

const readJson = async path => JSON.parse(await readFile(path, "utf8"));
const root = new URL("../", import.meta.url);
const translations = await readJson(new URL("tools/schema_diagram_text.json", root));
const proseKeys = new Set(["description", "title", "$comment"]);

function schemaImage(document, documents, language) {
  const bands = [];
  const branches = [];
  const labels = [];
  const parents = new Map();
  let y = 106;
  for (const [pointer, row] of document.rows) {
    const { schema, rules } = row;
    const parent = parents.get(pointer);
    const depth = parent ? parent.depth + 1 : 0;
    const x = 44 + depth * 17;
    const number = numbered(document, pointer);
    const field = `[${number}] ${row.required ? "◆ " : ""}${row.label}`;
    const left = [
      ...wrap(field, Math.floor((597 - x) / 8)).map(line => [line, "head"]),
      ...wrap(diagramPath(pointer), Math.floor((597 - x) / 8)).map(line => [line, "meta"]),
    ];
    const right = [];
    if (typeof schema.$ref === "string") {
      const { target, pointer: to } = targetOf(documents, document, schema.$ref);
      right.push(...wrap(`→ ${target.name}.svg [${numbered(target, to)}] ${diagramPath(to)}`, 82)
        .map(line => [line, "ref"]));
      if (target !== document) document.links.add(target.name);
    }
    if (typeof schema === "boolean") {
      right.push([schema + " · " + label(schema ? "any" : "forbidden", language), "head"]);
    } else {
      for (const [key, value] of Object.entries(rules)) {
        let localized = value;
        if (language !== "en" && typeof value === "string" && value.trim() && proseKeys.has(key)) {
          localized = translations[value]?.[language];
          if (!localized) throw new Error("Missing " + language + " translation for " + JSON.stringify(value));
        }
        const rendered = key === "description" && typeof localized === "string" ?
          localized : key + ": " + JSON.stringify(localized);
        right.push(...wrap(rendered, 82).map(line => [line, key === "description" ? "" : "meta"]));
        if (localized !== value) {
          right.push(...wrap("[EN] " + value, 82).map(line => [line, "meta"]));
        }
      }
    }
    const height = Math.max(left.length, right.length) * lineHeight + 14;
    bands.push(`<rect x="15" y="${y}" width="1270" height="${height}" fill="${number % 2 ? "#ffffff" : "#edf4f2"}"/>`);
    if (parent) {
      branches.push(`<path class="tree" d="M${parent.x - 5} ${parent.y + 5} V${y + 20} H${x - 5}"/>`);
    }
    const lines = (values, leftEdge) => values.map(([line, style], i) => text(leftEdge, y + 20 + i * lineHeight, line, style)).join("");
    labels.push(`<g id="n${number}" data-pointer="${escape(pointer)}">${lines(left, x)}${lines(right, 612)}</g>`);
    for (const child of row.children) parents.set(child, { x, y: y + 20, depth });
    y += height;
  }
  const headings = text(28, 97, label("tree", language), "head") + text(612, 97, label("details", language), "head");
  return svg(document.name + ".schema.json", label("legend", language), y + 15, [headings, ...bands, ...branches, ...labels].join("\n"), language);
}

async function readDocuments() {
  const documents = new Map();
  const native = (await readdir(join(atlas, "schema"), { withFileTypes: true })).filter(entry => entry.isDirectory());
  const groups = [
    ["baseline", join(atlas, "baseline")],
    ...native.map(entry => [entry.name === "6.0.0" ? "current" : "baseline", join(atlas, "schema", entry.name)]),
    ["draft", draft],
  ];
  for (const [kind, group] of groups) {
    const names = (await readdir(group)).filter(name => name.endsWith(".schema.json")).sort();
    for (const filename of names) {
      const schema = await readJson(join(group, filename));
      const name = diagramName(filename);
      // A private base resolves relative URLs in draft files that have no public ID.
      const draftId = new URL(filename, "file:///ostf-development-draft/").href;
      const id = schema.$id ?? (kind === "draft" ? draftId : undefined);
      const previous = documents.get(id);
      if (kind === "draft" && previous && JSON.stringify(schema) === JSON.stringify(previous.schema)) {
        documents.set(draftId, previous);
        continue;
      }
      if (!id || previous || [...documents.values()].some(document => document.name === name)) {
        throw new Error("Duplicate diagram name or schema ID: " + filename);
      }
      const rows = schemaRows(schema);
      const numbers = new Map([...rows.keys()].map((pointer, index) => [pointer, index + 1]));
      documents.set(id, { id, name, kind, schema, rows, numbers, links: new Set() });
    }
  }
  return documents;
}

const documents = await readDocuments();
const ordered = [...new Set(documents.values())].sort((a, b) => a.name.localeCompare(b.name, "en"));
const plan = await readJson(new URL("registry/specification-plan.json", root));
const nativeBindings = {
  core: "core", production: "production", distributed: "distributed-session",
  manifest: "ostfp-manifest", "audio-model": "audio-model",
  "generative-music": "generative-music", "musical-expression": "expression",
  "portable-dsp": "portable-dsp", reproducibility: "reproducibility",
};

function schemaByName(name) {
  const document = ordered.find(item => item.name === name);
  if (!document) throw new Error("No diagram for " + name);
  return document;
}

const families = new Map(plan.families.map(family => {
  const inherited = documents.get(family.baselineSchema.id);
  if (!inherited) throw new Error("No baseline diagram for " + family.key);
  if (family.native6SchemaIssued && !nativeBindings[family.key]) {
    throw new Error("No public schema binding for " + family.key);
  }
  const published = nativeBindings[family.key] ? schemaByName(nativeBindings[family.key]) : inherited;
  return [family.key, { title: family.title, published, inherited }];
}));

const fixedEntries = plan.fixedExchangeEntryPoints.map(entry => {
  const { inherited: document } = families.get(entry.family);
  const pointer = entry.fragment.slice(1);
  if (!document.rows.has(pointer)) throw new Error("Missing entry point " + entry.name);
  return { name: entry.name, document, pointer };
});

function languageLinks(page, language) {
  const base = language === "en" ? "" : "../";
  const icons = base + "../nav/";
  return Object.entries(languageNames).map(([code, name]) => {
    const href = base + (code === "en" ? "" : code + "/") + page;
    return "[![" + name + "](" + icons + "lang-" + code + ".svg)](" + href + ")";
  }).join(" ");
}

function overview(language) {
  const rows = [];
  let y = 110;
  for (const document of ordered) {
    const refs = wrap([...document.links].join(" · "), 90);
    const height = Math.max(1, refs.length) * lineHeight + 9;
    rows.push(`<rect x="16" y="${y}" width="1268" height="${height}" fill="${rows.length % 2 ? "#ffffff" : "#edf4f2"}"/>`);
    rows.push(text(30, y + 19, document.name, "head"));
    if (refs.length) rows.push(text(470, y + 19, "→", "ref"));
    for (const [i, line] of refs.entries()) rows.push(text(503, y + 19 + i * lineHeight, line, "ref"));
    y += height;
  }
  return svg(label("map", language), label("mapLegend", language),
    y + 16, [text(30, 100, label("schema", language), "head"),
      text(503, 100, label("targets", language), "head"), ...rows].join("\n"), language);
}

function corePreview(language) {
  const core = schemaByName("core");
  const focus = [
    "/properties/tracks",
    "/properties/tracks/items",
    "/$defs/track",
    "/$defs/track/properties/clips",
    "/$defs/track/properties/clips/items",
    "/$defs/clip",
    "/$defs/clip/properties/notes",
    "/$defs/clip/properties/notes/items",
    "/$defs/note",
    "/$defs/note/properties/start",
    "/$defs/note/properties/duration",
    "/$defs/note/properties/pitch",
    "/$defs/note/properties/velocity",
  ];
  const panel = [];
  const spine = [];
  const note = "/$defs/note";
  let y = 91;
  for (const [index, pointer] of focus.entries()) {
    const description = coreNoteLabels[index][Object.keys(languageNames).indexOf(language)];
    const row = core.rows.get(pointer);
    if (!row) throw new Error(`Core overview field moved: ${pointer}`);
    if (!pointer.startsWith(note + "/")) spine.push(y);
    const depth = spine.length - 1 + Number(pointer.startsWith(note + "/"));
    const x = 20 + depth * 18;
    if (depth > 0) panel.push(`<path class="tree" d="M${x - 8} ${spine[depth - 1] + 37} V${y + 19} H${x}"/>`);
    panel.push(
      `<rect x="${x}" y="${y}" width="${1282 - x}" height="37" rx="6" fill="#e9f2ef"/>`,
      text(x + 12, y + 24, `[${numbered(core, pointer)}] ${pointer}`, "head"),
      text(555, y + 24, description),
    );
    if (row.schema.$ref) {
      const { target, pointer: to } = targetOf(documents, core, row.schema.$ref);
      panel.push(text(1165, y + 24, `→ [${numbered(target, to)}]`, "ref"));
    }
    y += 42;
  }
  return svg(
    "Core JSON · tracks → clips → notes",
    label("preview", language), y + 12, panel.join("\n"), language,
  );
}

function diagramLink(document, language, text = label("figure", language)) {
  return "[" + text + "](" + document.name + ".md)";
}

function referencePage(page, image, title, language, notes = []) {
  return [
    "# " + title, "", languageLinks(page, language), "",
    "[" + label("all", language) + "](README.md) · [" + label("full", language) + "](" + image + "?raw=true)", "",
    ...notes.flatMap(note => [note, ""]),
    "![" + title + "](" + image + ")", "",
  ].join("\n");
}

function index(language) {
  const t = key => label(key, language);
  const sections = ["current", "baseline", "draft"].flatMap(kind => [
    "## " + t(kind), "", ...(kind === "draft" ? [t("draftNote"), ""] : []),
    "| " + [t("schema"), t("count"), t("figure")].join(" | ") + " |",
    "|---|---:|---|",
    ...ordered.filter(document => document.kind === kind).map(document =>
      "| " + document.name + " | " + document.rows.size + " | " + diagramLink(document, language) + " |"),
    "",
  ]);
  const fence = String.fromCharCode(96).repeat(3);
  return [
    "# " + t("index"), "", languageLinks("README.md", language), "",
    t("prose"), "", t("translation"), "",
    "[" + t("map") + "](schema-map.md) · [" + t("tools") + "](tools-messages.md)", "",
    "## " + t("registry"), "", t("scope"), "", t("limits"), "",
    "| " + [t("family"), t("published"), t("inherited")].join(" | ") + " |", "|---|---|---|",
    ...[...families.values()].map(({ title, published, inherited }) =>
      "| " + [title, diagramLink(published, language, published.name),
        diagramLink(inherited, language, inherited.name)].join(" | ") + " |"),
    "", "## " + t("entryPoints"), "",
    ...fixedEntries.map(({ name, document, pointer }) =>
      "- " + diagramLink(document, language, name) + (pointer ? " · **[" + numbered(document, pointer) + "]** " + pointer : "")),
    "", ...sections,
    "<details><summary>" + t("regenerate") + "</summary>", "",
    fence + "sh",
    "python tools/bootstrap_baseline.py",
    "node tools/build_native_draft_schemas.mjs artifacts/schema-layout-new --candidate-public-layout",
    "node tools/build_schema_tree_atlas.mjs artifacts/schema-layout-new artifacts/schema-atlas-new",
    "node tools/build_native_draft_schemas.mjs artifacts/schema-drafts-new",
    "node tools/build_schema_tree_images.mjs artifacts/schema-atlas-new artifacts/schema-drafts-new artifacts/schema-images-new",
    fence, "", t("review"), "", "</details>", "",
  ].join("\n");
}

await mkdir(destination);
for (const language of Object.keys(languageNames)) {
  const dir = language === "en" ? destination : join(destination, language);
  if (dir !== destination) await mkdir(dir);
  const write = (name, content) => writeFile(join(dir, name), content, { flag: "wx" });
  for (const document of ordered) {
    const { name, kind } = document;
    await write(name + ".svg", schemaImage(document, documents, language));
    await write(name + ".md", referencePage(name + ".md", name + ".svg", name + ".schema.json", language, [
      ...(kind === "draft" ? [label("draftNote", language)] : []),
      label("translation", language),
    ]));
  }
  await write("schema-map.svg", overview(language));
  await write("schema-map.md", referencePage("schema-map.md", "schema-map.svg", label("map", language), language));
  await write("core-notes-preview.svg", corePreview(language));
  const toolsSource = (language === "en" ? "../../../" : "../../../../") +
    "spec/6.0/OSTF_TOOLS_DRAFT.ja.md";
  const toolsPanel = toolsMessages(language, { svg, text, wrap });
  await write("tools-messages.svg", toolsPanel);
  await write("tools-messages.md", referencePage("tools-messages.md", "tools-messages.svg", label("tools", language), language, [
    label("toolsNote", language), "[OSTF Tools Draft](" + toolsSource + ") · [Core](core.md) · [Production](production.md)",
  ]));
  await write("README.md", index(language));
}
console.log("Generated " + ordered.length + " full schema diagrams in each of " +
  Object.keys(languageNames).length + " languages; " + families.size + " families and " +
  fixedEntries.length + " registered entry points.");
