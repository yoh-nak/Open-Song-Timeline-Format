import { label, languageNames } from "./schema_diagram_labels.mjs";

// Shapes from OSTF_TOOLS_DRAFT.ja.md. These messages are defined in prose.
const cards = [
  ["getToolDescription", "Host ← Tool", [
    "{",
    "  revisions: [integer, …]",
    "  operations: [{ operation, target, requiredHostFeatures: [string, …] }]",
    "}",
  ], ["Declare compatible revisions, operations and host capabilities.",
    "対応する改訂、操作、ホストに必要な機能を宣言する。",
    "Declara revisiones, operaciones y capacidades del host requeridas.",
    "声明支持的修订号、操作及宿主所需能力。"]],
  ["IToolProposal · getProposal", "Host → Tool → Host", [
    "{ revision, operation, target, input }",
    "input → operation-specific JSON → operation-specific proposal",
  ], ["Use the negotiated revision, operation and target. Each operation defines its payload.",
    "合意済みの改訂、操作、対象で要求する。入出力の内容は操作ごとに決まる。",
    "Usa la revisión, la operación y el destino acordados. Cada operación define sus datos.",
    "使用已协商的修订号、操作和目标。请求和提案的内容由具体操作定义。"]],
  ["split-notes", "Host → Tool → Host", [
    "[{ noteId, startTick, endTick }]",
    "  → [{ noteId, strokes: [{ startTick, endTick, velocity }] }]",
  ], ["Propose shorter notes within the original interval. The host checks IDs, positions and velocity.",
    "元のノート区間内で分割を提案する。ホストがID、位置、ベロシティを確認する。",
    "Propone subdividir la nota dentro de su intervalo. El host comprueba ID, posición y velocidad.",
    "提议在原音符区间内拆分。宿主核验标识、位置和力度。"]],
  ["edit-scale", "Host → Tool → Host", [
    "{ ppq, startTick, endTick, chords, scales }",
    "  → [{ id, start, duration, tonic: { step, alter }, intervals: [integer, …] }]",
  ], ["Provide Core harmony within the read scope. Return proposed scale additions within the write scope.",
    "読み取り範囲のCore和声を渡し、書き込み範囲内に追加するスケール候補を受け取る。",
    "Usa la armonía de Core del tramo de lectura y propone escalas en el tramo de escritura.",
    "传入读取范围内的 Core 和声，接收写入范围内新增音阶的提案。"]],
  ["edit-note-velocity", "Host → Tool → Host", [
    "[{ noteId, before }]",
    "  → [{ noteId, before, after }]",
    "before: null | 1…127   after: 1…127",
  ], ["Compare the previous value with the current selection before applying a velocity edit.",
    "編集を確定する前に、現在の選択と変更前のベロシティを照合する。",
    "Comprueba el valor anterior de la selección antes de aplicar un cambio de velocidad.",
    "应用力度修改前，核对当前选区和修改前的力度。"]],
];

const foot = [
  "Other interfaces use host-owned state or typed ABI data; see the draft for those contracts.",
  "ホストが保持する状態や型付きABIでやり取りする情報は、草案本文を参照。",
  "El borrador también describe estado del host e interfaces ABI tipadas.",
  "宿主持有的状态和使用类型化 ABI 传递的数据请参见草案。",
];

export function toolsMessages(language, { svg, text, wrap }) {
  const locale = Object.keys(languageNames).indexOf(language);
  const parts = [];
  let y = 95;
  for (const [name, flow, lines, captions] of cards) {
    const caption = wrap(captions[locale], 133);
    const height = 66 + (lines.length + caption.length) * 21;
    parts.push('<rect x="20" y="' + y + '" width="1260" height="' + height + '" rx="10" fill="#e9f2ef"/>');
    parts.push(text(38, y + 27, name, "head"), text(850, y + 27, flow, "ref"));
    lines.forEach((line, index) => parts.push(text(38, y + 51 + index * 21, line)));
    caption.forEach((line, index) => parts.push(text(38, y + 58 + (lines.length + index) * 21, line, "meta")));
    y += height + 12;
  }
  parts.push(...wrap(foot[locale], 133).map((line, index) => text(25, y + 14 + index * 21, line, "meta")));
  return svg(label("tools", language), label("toolsNote", language), y + 55, parts.join("\n"), language);
}
