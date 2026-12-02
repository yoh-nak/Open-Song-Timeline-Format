import { mkdir, readFile, readdir, writeFile } from "node:fs/promises";
import { basename, join } from "node:path";
import { schemaRows } from "./edition_schema_reference.mjs";

const [atlas, destination, extra] = process.argv.slice(2);
if (!atlas || !destination || extra !== undefined) {
  throw new Error("Usage: node tools/build_schema_tree_images.mjs ATLAS_DIRECTORY NEW_DIRECTORY");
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

function svg(title, caption, height, content) {
  return `<svg xmlns="http://www.w3.org/2000/svg" width="${width}" height="${height}" viewBox="0 0 ${width} ${height}" role="img" aria-labelledby="title desc">
<title id="title">${escape(title)}</title><desc id="desc">${escape(caption)}</desc>
<style>text{font:14px Consolas,"Yu Gothic",monospace;fill:#163843}.title{font:bold 26px Arial,"Yu Gothic",sans-serif}.head{font-weight:bold}.meta{fill:#345c68}.ref{fill:#124c99}.tree{stroke:#809b9f;stroke-width:1.2;fill:none}</style>
<rect width="${width}" height="${height}" fill="#f6faf9"/>
<rect x="10" y="10" width="1280" height="67" rx="10" fill="#d9ebe4"/>
<text x="27" y="39" class="title">${escape(title)}</text>
<text x="28" y="64" class="meta">${escape(caption)}</text>
${content}
</svg>\n`;
}

const text = (x, y, value, style = "") =>
  `<text x="${x}" y="${y}" xml:space="preserve"${style ? ` class="${style}"` : ""}>${escape(value)}</text>`;

const caption = "枝線 = 親子 / parent–child    → = 参照先 / schema reference    ◆ = 親で必須 / locally required";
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

function schemaImage(document, documents) {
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
      right.push([schema ? "true — any value allowed" : "false — value forbidden", "head"]);
    } else {
      for (const [key, value] of Object.entries(rules)) {
        const rendered = key === "description" && typeof value === "string" ? value : `${key}: ${JSON.stringify(value)}`;
        right.push(...wrap(rendered, 82).map(line => [line, key === "description" ? "" : "meta"]));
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
  const headings = text(28, 97, "JSON Pointer / tree", "head") + text(612, 97, "Description, constraints and target / 説明・制約・参照", "head");
  return svg(document.name + ".schema.json", caption, y + 15, [headings, ...bands, ...branches, ...labels].join("\n"));
}

async function readDocuments() {
  const documents = new Map();
  const native = (await readdir(join(atlas, "schema"), { withFileTypes: true })).filter(entry => entry.isDirectory());
  const groups = [join(atlas, "baseline"), ...native.map(entry => join(atlas, "schema", entry.name))];
  for (const group of groups) {
    const names = (await readdir(group)).filter(name => name.endsWith(".schema.json")).sort();
    for (const filename of names) {
      const schema = JSON.parse(await readFile(join(group, filename), "utf8"));
      const name = diagramName(filename);
      const rows = schemaRows(schema);
      const numbers = new Map([...rows.keys()].map((pointer, index) => [pointer, index + 1]));
      if (!schema.$id || documents.has(schema.$id) || [...documents.values()].some(document => document.name === name)) {
        throw new Error(`Duplicate diagram name or schema ID: ${filename}`);
      }
      documents.set(schema.$id, { id: schema.$id, name, rows, numbers, links: new Set() });
    }
  }
  return documents;
}

const documents = await readDocuments();
const ordered = [...documents.values()].sort((a, b) => Number(a.name.startsWith("ostf-")) - Number(b.name.startsWith("ostf-")) ||
  (a.name < b.name ? -1 : a.name > b.name ? 1 : 0));
await mkdir(destination);
for (const document of ordered) {
  await writeFile(join(destination, document.name + ".svg"), schemaImage(document, documents), { flag: "wx" });
  await writeFile(join(destination, document.name + ".md"), [
    `# ${document.name}.schema.json`, "",
    "[全形式の索引 / All schemas](README.md) · " +
      `[原寸SVG / Full-size SVG](${document.name}.svg?raw=true)`, "",
    `![${document.name} JSON parameter tree](${document.name}.svg)`, "",
  ].join("\n"), { flag: "wx" });
}

function overview() {
  const rows = [];
  let y = 110;
  for (const document of ordered) {
    const refs = wrap([...document.links].join(" · "), 96);
    const height = Math.max(1, refs.length) * lineHeight + 9;
    rows.push(`<rect x="16" y="${y}" width="1268" height="${height}" fill="${rows.length % 2 ? "#ffffff" : "#edf4f2"}"/>`);
    rows.push(text(30, y + 19, document.name, "head"));
    if (refs.length) rows.push(text(446, y + 19, "→", "ref"));
    for (const [i, line] of refs.entries()) rows.push(text(481, y + 19 + i * lineHeight, line, "ref"));
    y += height;
  }
  return svg("OSTF JSON仕様 · 全ファイルの参照関係", "1行 = 1スキーマ / one schema per row    → = そのファイルから参照する別スキーマ / cross-file reference",
    y + 16, [text(30, 100, "Schema image / 形式ごとの全項目図", "head"),
      text(481, 100, "Referenced schemas / 参照先の形式", "head"), ...rows].join("\n"));
}

await writeFile(join(destination, "schema-map.svg"), overview(), { flag: "wx" });
await writeFile(join(destination, "schema-map.md"),
  "# JSONスキーマの参照関係 / JSON schema references\n\n" +
  "[全形式の索引 / All schemas](README.md) · [原寸SVG / Full-size SVG](schema-map.svg?raw=true)\n\n" +
  "![Cross-file JSON schema references](schema-map.svg)\n", { flag: "wx" });

const core = ordered.find(document => document.name === "core");
if (core) {
  const focus = [
    ["/properties/tracks", "曲が持つ演奏パートの配列 / Tracks in the score"],
    ["/properties/tracks/items", "各要素は Track 定義を参照 / Each item refers to a Track"],
    ["/$defs/track", "演奏パートの定義 / Track definition"],
    ["/$defs/track/properties/clips", "各トラックのクリップ / Clips in this track"],
    ["/$defs/track/properties/clips/items", "各要素は Clip 定義を参照 / Each item refers to a Clip"],
    ["/$defs/clip", "クリップの定義 / Clip definition"],
    ["/$defs/clip/properties/notes", "各クリップのノート / Notes in this clip"],
    ["/$defs/clip/properties/notes/items", "各要素は Note 定義を参照 / Each item refers to a Note"],
    ["/$defs/note", "ノートの定義 / Note definition"],
    ["/$defs/note/properties/start", "クリップ起点の開始位置 / Start tick relative to the clip"],
    ["/$defs/note/properties/duration", "ノートの長さ / Note duration in ticks"],
    ["/$defs/note/properties/pitch", "音程のあるノートのMIDI番号 / MIDI pitch number"],
    ["/$defs/note/properties/velocity", "発音時の強さ / Note-on velocity"],
  ];
  const panel = [];
  const spine = [];
  const note = "/$defs/note";
  let y = 91;
  for (const [pointer, description] of focus) {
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
  await writeFile(join(destination, "core-notes-preview.svg"), svg(
    "Core JSON · tracks → clips → notes",
    "Core全項目図から抜粋。番号は全項目図で共通 / Excerpt using the same row numbers as the full diagram.",
    y + 12, panel.join("\n"),
  ), { flag: "wx" });
}

const rows = ordered.map(document =>
  `| ${document.name} | ${document.rows.size} | [図 / Image](${document.name}.md) |`);
await writeFile(join(destination, "README.md"), [
  "# OSTF JSON仕様の全項目図 / OSTF JSON parameter diagrams", "",
  "[全ファイルの参照関係 / Cross-file map](schema-map.md)", "",
  "全項目を描画しています。SVGを開いて拡大できます。左は親子関係とJSON Pointer、右はスキーマにある説明・制約・参照先です。参照先の角括弧内の番号は、該当する画像内の項目番号です。", "",
  "Open an SVG at full size. The left column shows parent-child relations and JSON Pointers. The right column shows source descriptions, constraints and references. Brackets on a reference give the numbered row in its target image.", "",
  "| Schema | Nodes | Image |", "|---|---:|---|", ...rows, "",
  "<details><summary>仕様更新時の再生成手順 / Regenerate after a schema update</summary>", "",
  "```sh",
  "python tools/bootstrap_baseline.py",
  "node tools/build_native_draft_schemas.mjs artifacts/schema-layout-new --candidate-public-layout",
  "node tools/build_schema_tree_atlas.mjs artifacts/schema-layout-new artifacts/schema-atlas-new",
  "node tools/build_schema_tree_images.mjs artifacts/schema-atlas-new artifacts/schema-images-new",
  "```", "",
  "出力の差分を確認してこのディレクトリの図と索引を更新します。Use fresh output directories, review the diff, then update the diagrams and index here.", "",
  "</details>", "",
].join("\n"), { flag: "wx" });
console.log(`Generated ${documents.size} full schema images plus the cross-file map.`);
