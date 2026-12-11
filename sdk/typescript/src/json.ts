import { ByteSequence, SdkError } from "./index.js";

export function parseJson(source: Uint8Array, numberPolicy: "default" | "round-trip" = "default"): unknown {
  let decoded: string;
  try {
    decoded = new TextDecoder("utf-8", { fatal: true, ignoreBOM: true }).decode(source);
  } catch {
    throw new SdkError("SDK.INVALID_JSON", "Input must be UTF-8.");
  }

  inspectJsonTokens(decoded, numberPolicy === "round-trip");
  let value: unknown;
  try {
    value = JSON.parse(decoded);
  } catch {
    throw new SdkError("SDK.INVALID_JSON", "Input must be one BOM-free JSON value.");
  }
  return value;
}

const tokenPattern = /"(?:[^"\\\x00-\x1f]|\\(?:["\\/bfnrt]|u[0-9a-fA-F]{4}))*"|[{}\[\]:,]|-?(?:0|[1-9][0-9]*)(?:\.[0-9]+)?(?:[eE][+-]?[0-9]+)?|true|false|null|[ \t\r\n]+/gy;

function decimalIdentity(token: string): string {
  const [mantissa = "", exponent = "0"] = token.toLowerCase().split("e");
  const [whole = "", fraction = ""] = mantissa.replace(/^-/, "").split(".");
  const digits = (whole + fraction).replace(/^0+/, "");
  if (!digits) return "0";
  const significant = digits.replace(/0+$/, "");
  const scale = Number(exponent) - fraction.length + digits.length - significant.length;
  return (mantissa.startsWith("-") ? "-" : "") + significant + "e" + scale;
}

function inspectJsonTokens(decoded: string, requireRoundTrip: boolean): void {
  // JSON.parse checks grammar after this pass, including placement of keys and values.
  const tokens = new RegExp(tokenPattern);
  const colon = /[ \t\r\n]*:/y;
  const stack: (Set<string> | null)[] = [];
  while (tokens.lastIndex < decoded.length) {
    const match = tokens.exec(decoded);
    if (match === null) {
      throw new SdkError("SDK.INVALID_JSON", "Input must be one BOM-free JSON value.");
    }
    const token = match[0];
    if (token === "{" || token === "[") {
      if (stack.length === 64) {
        throw new SdkError("SDK.RESOURCE_LIMIT", "JSON nesting exceeds 64 containers.");
      }
      stack.push(token === "{" ? new Set<string>() : null);
    } else if (token === "}" || token === "]") {
      const frame = stack.pop();
      if (frame === undefined || (token === "]") !== (frame === null)) {
        throw new SdkError("SDK.INVALID_JSON", "Mismatched JSON containers.");
      }
    } else if (token.startsWith('"')) {
      colon.lastIndex = tokens.lastIndex;
      const keys = stack.at(-1);
      if (keys && colon.test(decoded)) {
        const key: string = JSON.parse(token);
        if (keys.has(key)) {
          throw new SdkError("SDK.DUPLICATE_KEY", "Duplicate decoded JSON object key.");
        }
        keys.add(key);
      }
    } else if (/^[-0-9]/.test(token)) {
      inspectNumber(token);
      if (requireRoundTrip && decimalIdentity(token) !== decimalIdentity(String(Number(token)))) {
        throw new SdkError("SDK.NUMBER_RANGE", "JSON number cannot round-trip through the Lite conversion.");
      }
    }
  }
}

/** Find a field's value token in an object whose JSON grammar has already been checked. */
function objectFieldToken(decoded: string, start: number, key: string): RegExpExecArray {
  const tokens = new RegExp(tokenPattern);
  const colon = /[ \t\r\n]*:[ \t\r\n]*/y;
  tokens.lastIndex = start;
  let depth = 0;
  for (let match = tokens.exec(decoded); match !== null; match = tokens.exec(decoded)) {
    const token = match[0];
    if (token === "{" || token === "[") depth++;
    else if (token === "}" || token === "]") {
      if (--depth === 0) break;
    } else if (depth === 1 && token.startsWith('"')) {
      colon.lastIndex = tokens.lastIndex;
      if (colon.test(decoded) && JSON.parse(token) === key) {
        tokens.lastIndex = colon.lastIndex;
        const value = tokens.exec(decoded);
        if (value !== null) return value;
        break;
      }
    }
  }
  throw new SdkError("SDK.INVALID_STRUCTURE", "Missing JSON field value for scoped edit.");
}

export function appendValidatedRootArrayMember(source: Uint8Array, key: string, value: object, maxByteLength: number): ByteSequence {
  return appendValidatedArrayMembers(source, [key], [value], maxByteLength);
}

/** Prepend a caller-serialized JSON object whose numeric tokens must stay exact. */
export function prependValidatedNestedArrayJson(
  source: Uint8Array, owner: string, key: string, itemJson: string, maxByteLength: number, fieldPresent = true,
): ByteSequence {
  const decoded = new TextDecoder("utf-8", { fatal: true, ignoreBOM: true }).decode(source);
  const object = objectFieldToken(decoded, 0, owner);
  const opening = fieldPresent ? objectFieldToken(decoded, object.index, key) : object;
  const offset = opening.index + opening[0].length;
  const addition = fieldPresent
    ? itemJson + (arrayValueTokens(decoded, opening).next().done ? "" : ",")
    : JSON.stringify(key) + ":[" + itemJson + "],";
  return ByteSequence.capture(new TextEncoder().encode(decoded.slice(0, offset) + addition + decoded.slice(offset)), maxByteLength);
}

export function appendValidatedArrayMembers(
  source: Uint8Array, path: readonly (string | number)[], values: readonly object[], maxByteLength: number,
): ByteSequence {
  return insertValidatedArrayMembers(source, path, values, maxByteLength);
}

export function insertValidatedArrayMembers(
  source: Uint8Array, path: readonly (string | number)[], values: readonly object[], maxByteLength: number,
  beforeIndex?: number,
): ByteSequence {
  const decoded = new TextDecoder("utf-8", { fatal: true, ignoreBOM: true }).decode(source);
  const open = arrayPathToken(decoded, path);
  const added = values.map(value => JSON.stringify(value)).join(",");
  if (beforeIndex !== undefined) {
    const { index } = arrayItemToken(decoded, open, beforeIndex);
    const next = decoded.slice(0, index) + added + "," + decoded.slice(index);
    return ByteSequence.capture(new TextEncoder().encode(next), maxByteLength);
  }
  const tokens = new RegExp(tokenPattern);
  tokens.lastIndex = open.index + 1;
  let depth = 0;
  let occupied = false;
  for (let match = tokens.exec(decoded); match !== null; match = tokens.exec(decoded)) {
    const token = match[0];
    if (token === "]" && depth === 0) {
      const next = decoded.slice(0, match.index) + (occupied ? "," : "") + added + decoded.slice(match.index);
      return ByteSequence.capture(new TextEncoder().encode(next), maxByteLength);
    }
    if (token === "[" || token === "{") depth++;
    else if (token === "]" || token === "}") depth--;
    if (token.trim()) occupied = true;
  }
  throw new SdkError("SDK.INVALID_STRUCTURE", "Missing root array close token.");
}

/** Remove exactly one array value and its separator, preserving unrelated tokens and whitespace. */
export function removeValidatedArrayMember(
  source: Uint8Array, path: readonly (string | number)[], index: number, maxByteLength: number,
): ByteSequence {
  const decoded = new TextDecoder("utf-8", { fatal: true, ignoreBOM: true }).decode(source);
  const item = arrayItemToken(decoded, arrayPathToken(decoded, path), index);
  const end = jsonValueEnd(decoded, item);
  const before = decoded.slice(0, item.index);
  const after = decoded.slice(end);
  const next = /^[ \t\r\n]*,/.exec(after);
  const updated = next
    ? before + after.slice(0, next[0].length - 1) + after.slice(next[0].length)
    : before.replace(/,([ \t\r\n]*)$/, "$1") + after;
  return ByteSequence.capture(new TextEncoder().encode(updated), maxByteLength);
}

function arrayPathToken(decoded: string, path: readonly (string | number)[]): RegExpExecArray {
  let open: RegExpExecArray | undefined;
  for (const part of path) {
    if (typeof part === "number") {
      if (!open) throw new SdkError("SDK.INVALID_STRUCTURE", "A scoped array edit starts in a JSON object.");
      open = arrayItemToken(decoded, open, part);
    } else {
      open = objectFieldToken(decoded, open?.index ?? 0, part);
    }
  }
  if (!open) throw new SdkError("SDK.INVALID_ARGUMENT", "Expected an array field path.");
  if (open[0] !== "[") throw new SdkError("SDK.INVALID_STRUCTURE", "Expected an array for scoped edit.");
  return open;
}

function* arrayValueTokens(decoded: string, open: RegExpExecArray): Generator<RegExpExecArray> {
  if (open[0] !== "[") throw new SdkError("SDK.INVALID_STRUCTURE", "Expected an array for scoped edit.");
  const tokens = new RegExp(tokenPattern);
  tokens.lastIndex = open.index + 1;
  let depth = 0;
  let expectItem = true;
  for (let match = tokens.exec(decoded); match !== null; match = tokens.exec(decoded)) {
    const token = match[0];
    if (depth === 0) {
      if (token === "]") break;
      if (token === ",") {
        expectItem = true;
      } else if (expectItem && token.trim() !== "") {
        yield match;
        expectItem = false;
      }
    }
    if (token === "{" || token === "[") depth++;
    else if (token === "}" || token === "]") depth--;
  }
}

function arrayItemToken(decoded: string, open: RegExpExecArray, index: number): RegExpExecArray {
  let position = 0;
  for (const match of arrayValueTokens(decoded, open)) if (position++ === index) return match;
  throw new SdkError("SDK.INVALID_STRUCTURE", "Missing array member for scoped edit.");
}

/** Recover a selected numeric token as an exact, bounded integer ratio. */
export function scopedDecimalRatio(source: Uint8Array, path: readonly (string | number)[]): readonly [bigint, bigint] {
  return scopedDecimalReader(source).ratio(path);
}

export function scopedDecimalReader(source: Uint8Array) {
  const value = parseJson(source);
  const decoded = new TextDecoder("utf-8", { fatal: true, ignoreBOM: true }).decode(source);
  return { value, ratio: (path: readonly (string | number)[]) => decimalRatioAt(decoded, path) };
}

function decimalRatioAt(decoded: string, path: readonly (string | number)[]): readonly [bigint, bigint] {
  const scanner = new RegExp(tokenPattern);
  scanner.lastIndex = decoded.search(/[^ \t\r\n]/u);
  let token = scanner.exec(decoded)!;
  for (const part of path) {
    if (typeof part === "number" && token[0] === "[") token = arrayItemToken(decoded, token, part);
    else if (typeof part === "string" && token[0] === "{") token = objectFieldToken(decoded, token.index, part);
    else throw new SdkError("SDK.INVALID_STRUCTURE", "Invalid path to a JSON number.");
  }
  return decimalTokenRatio(token[0]);
}

function decimalTokenRatio(token: string): readonly [bigint, bigint] {
  const match = /^(-?)(\d+)(?:\.(\d+))?(?:[eE]([+-]?\d+))?$/u.exec(token);
  if (!match) throw new SdkError("SDK.INVALID_STRUCTURE", "Selected JSON value must be a number.");
  const fraction = match[3] ?? "";
  const digits = match[2]! + fraction;
  const scale = Number(match[4] ?? "0") - fraction.length;
  if (!Number.isSafeInteger(scale) || Math.abs(scale) > 768) {
    throw new SdkError("SDK.NUMBER_RANGE", "Selected decimal exceeds the exact arithmetic bounds.");
  }
  const coefficient = BigInt(match[1]! + digits);
  return scale >= 0 ? [coefficient * 10n ** BigInt(scale), 1n] : [coefficient, 10n ** BigInt(-scale)];
}

/** Read exact numbers in a validated object array in source order. */
export function* validatedDecimalArrayFieldRatios(
  source: Uint8Array, owner: string, array: string, field: string,
): Generator<readonly [bigint, bigint], void> {
  const decoded = new TextDecoder("utf-8", { fatal: true, ignoreBOM: true }).decode(source);
  const parent = objectFieldToken(decoded, 0, owner);
  const opening = objectFieldToken(decoded, parent.index, array);
  for (const row of arrayValueTokens(decoded, opening)) {
    yield decimalTokenRatio(objectFieldToken(decoded, row.index, field)[0]);
  }
}

export function omitValidatedRootArrayItems(
  source: Uint8Array, field: string, omittedIndices: ReadonlySet<number>, maxByteLength: number,
  ownerKey: string | null = null, ownerIndex?: number,
): ByteSequence {
  const decoded = new TextDecoder("utf-8", { fatal: true, ignoreBOM: true }).decode(source);
  const owner = ownerKey === null ? null : objectFieldToken(decoded, 0, ownerKey);
  const ownerStart = owner === null ? 0 : (ownerIndex === undefined ? owner : arrayItemToken(decoded, owner, ownerIndex)).index;
  const open = objectFieldToken(decoded, ownerStart, field);
  const kept: string[] = [];
  let index = 0;
  for (const item of arrayValueTokens(decoded, open)) {
    if (!omittedIndices.has(index++)) kept.push(decoded.slice(item.index, jsonValueEnd(decoded, item)));
  }
  const text = decoded.slice(0, open.index + 1) + kept.join(",") + decoded.slice(jsonValueEnd(decoded, open) - 1);
  return ByteSequence.capture(new TextEncoder().encode(text), maxByteLength);
}

export function rewriteValidatedObjectArray(
  source: Uint8Array, owner: string | null, field: string,
  updates: readonly { strings: Readonly<Record<string, string>>; appendAfter: string; added: Readonly<Record<string, unknown>>;
    objects?: Readonly<Record<string, object>> }[],
  maxByteLength: number,
): ByteSequence {
  const decoded = new TextDecoder("utf-8", { fatal: true, ignoreBOM: true }).decode(source);
  const array = objectFieldToken(decoded, owner === null ? 0 : objectFieldToken(decoded, 0, owner).index, field);
  const fragments: string[] = [];
  let cursor = 0, index = 0;
  for (const item of arrayValueTokens(decoded, array)) {
    const update = updates[index++];
    if (!update || item[0] !== "{") throw new SdkError("SDK.INVALID_STRUCTURE", "Unexpected object array in scoped edit.");
    const edits = Object.entries(update.strings).map(([key, value]) => {
      const token = objectFieldToken(decoded, item.index, key);
      if (!token[0].startsWith('"')) throw new SdkError("SDK.INVALID_STRUCTURE", "Expected a string for scoped edit.");
      return { at: token.index, end: token.index + token[0].length, text: JSON.stringify(value) };
    });
    for (const [key, value] of Object.entries(update.objects ?? {})) {
      const token = objectFieldToken(decoded, item.index, key);
      if (token[0] !== "{") throw new SdkError("SDK.INVALID_STRUCTURE", "Expected an object for scoped edit.");
      edits.push({ at: token.index, end: jsonValueEnd(decoded, token), text: JSON.stringify(value) });
    }
    const anchor = objectFieldToken(decoded, item.index, update.appendAfter);
    const end = anchor.index + anchor[0].length;
    edits.push({ at: end, end, text: Object.entries(update.added).map(([key, value]) => "," + JSON.stringify(key) + ":" + JSON.stringify(value)).join("") });
    for (const edit of edits.sort((a, b) => a.at - b.at)) {
      fragments.push(decoded.slice(cursor, edit.at), edit.text);
      cursor = edit.end;
    }
  }
  if (index !== updates.length) throw new SdkError("SDK.INVALID_STRUCTURE", "Missing object array member in scoped edit.");
  fragments.push(decoded.slice(cursor));
  return ByteSequence.capture(new TextEncoder().encode(fragments.join("")), maxByteLength);
}

export function replaceValidatedNestedString(
  source: Uint8Array, ownerKey: string | null, field: string, value: string, maxByteLength: number, index?: number,
): ByteSequence {
  const decoded = new TextDecoder("utf-8", { fatal: true, ignoreBOM: true }).decode(source);
  let start = 0;
  if (ownerKey !== null) {
    const container = objectFieldToken(decoded, 0, ownerKey);
    const owner = index === undefined ? container : arrayItemToken(decoded, container, index);
    if (owner[0] !== "{") throw new SdkError("SDK.INVALID_STRUCTURE", "Expected an object for scoped edit.");
    start = owner.index;
  }
  const old = objectFieldToken(decoded, start, field);
  if (!old[0].startsWith('"')) throw new SdkError("SDK.INVALID_STRUCTURE", "Expected a string for scoped edit.");
  const next = decoded.slice(0, old.index) + JSON.stringify(value) + decoded.slice(old.index + old[0].length);
  return ByteSequence.capture(new TextEncoder().encode(next), maxByteLength);
}

/** Replace one member of a validated root array while retaining every surrounding token. */
export function replaceValidatedRootArrayMember(
  source: Uint8Array, arrayKey: string, index: number, value: object, maxByteLength: number,
): ByteSequence {
  const decoded = new TextDecoder("utf-8", { fatal: true, ignoreBOM: true }).decode(source);
  const item = arrayItemToken(decoded, objectFieldToken(decoded, 0, arrayKey), index);
  const updated = decoded.slice(0, item.index) + JSON.stringify(value) + decoded.slice(jsonValueEnd(decoded, item));
  return ByteSequence.capture(new TextEncoder().encode(updated), maxByteLength);
}

/** Replace existing scalar fields of validated root array rows in one pass. */
export function replaceValidatedArrayScalars(
  source: Uint8Array, arrayKey: string | readonly (string | number)[], field: string,
  replacements: ReadonlyMap<number, string | number | boolean | null>, maxByteLength: number,
): ByteSequence {
  const decoded = new TextDecoder("utf-8", { fatal: true, ignoreBOM: true }).decode(source);
  const array = arrayPathToken(decoded, typeof arrayKey === "string" ? [arrayKey] : arrayKey);
  const fragments: string[] = [];
  let cursor = 0, index = 0, replaced = 0;
  for (const row of arrayValueTokens(decoded, array)) {
    const value = replacements.get(index++);
    if (value === undefined) continue;
    const old = objectFieldToken(decoded, row.index, field);
    fragments.push(decoded.slice(cursor, old.index), JSON.stringify(value));
    cursor = jsonValueEnd(decoded, old);
    replaced++;
  }
  if (replaced !== replacements.size) throw new SdkError("SDK.INVALID_STRUCTURE", "Missing array row for scoped edit.");
  fragments.push(decoded.slice(cursor));
  return ByteSequence.capture(new TextEncoder().encode(fragments.join("")), maxByteLength);
}

/** Replace a scalar in an existing nested array row, retaining the other JSON tokens. */
export function replaceValidatedNestedArrayNumber(source: Uint8Array,
  arrayKey: string, index: number, nestedKey: string, nestedIndex: number,
  field: string, value: number, maxByteLength: number,
): ByteSequence {
  const decoded = new TextDecoder("utf-8", { fatal: true, ignoreBOM: true }).decode(source);
  const row = arrayItemToken(decoded, objectFieldToken(decoded, 0, arrayKey), index);
  const nested = arrayItemToken(decoded, objectFieldToken(decoded, row.index, nestedKey), nestedIndex);
  const old = objectFieldToken(decoded, nested.index, field);
  const updated = decoded.slice(0, old.index) + JSON.stringify(value) + decoded.slice(jsonValueEnd(decoded, old));
  return ByteSequence.capture(new TextEncoder().encode(updated), maxByteLength);
}

/** Replace selected Note rows while retaining unrelated Score tokens. */
export function replaceValidatedClipNoteRows(
  source: Uint8Array, trackIndex: number, clipIndex: number,
  replacements: ReadonlyMap<number, readonly object[]>, maxByteLength: number,
): ByteSequence {
  const decoded = new TextDecoder("utf-8", { fatal: true, ignoreBOM: true }).decode(source);
  const track = arrayItemToken(decoded, objectFieldToken(decoded, 0, "tracks"), trackIndex);
  const clip = arrayItemToken(decoded, objectFieldToken(decoded, track.index, "clips"), clipIndex);
  const notes = objectFieldToken(decoded, clip.index, "notes");
  const fragments: string[] = [];
  let cursor = 0, index = 0;
  for (const item of arrayValueTokens(decoded, notes)) {
    const rows = replacements.get(index++);
    if (!rows) continue;
    fragments.push(decoded.slice(cursor, item.index), rows.map(row => JSON.stringify(row)).join(","));
    cursor = jsonValueEnd(decoded, item);
  }
  fragments.push(decoded.slice(cursor));
  return ByteSequence.capture(new TextEncoder().encode(fragments.join("")), maxByteLength);
}

/** Append fragment targets immediately after their original Note target tokens. */
export function extendValidatedScaleTargets(
  source: ByteSequence, targetAdditions: ReadonlyMap<number, ReadonlyMap<number, readonly string[]>>, maxByteLength: number,
): ByteSequence {
  if (!targetAdditions.size) return source;
  const decoded = new TextDecoder("utf-8", { fatal: true, ignoreBOM: true }).decode(source.copyBytes());
  const scales = objectFieldToken(decoded, objectFieldToken(decoded, 0, "harmony").index, "scales");
  const fragments: string[] = [];
  let scaleIndex = 0, cursor = 0, addedBytes = 0;
  for (const scale of arrayValueTokens(decoded, scales)) {
    const additions = targetAdditions.get(scaleIndex++);
    if (!additions) continue;
    let targetIndex = 0;
    for (const target of arrayValueTokens(decoded, objectFieldToken(decoded, scale.index, "targets"))) {
      const ids = additions.get(targetIndex++);
      if (!ids) continue;
      const text = ids.map(id => "," + JSON.stringify({ type: "note", id })).join("");
      addedBytes += text.length; // New Note IDs are restricted to ASCII.
      if (addedBytes > maxByteLength - source.byteLength) {
        throw new SdkError("SDK.RESOURCE_LIMIT", "Note split Scale targets exceed the byte limit.");
      }
      const end = jsonValueEnd(decoded, target);
      fragments.push(decoded.slice(cursor, end), text);
      cursor = end;
    }
  }
  fragments.push(decoded.slice(cursor));
  return ByteSequence.capture(new TextEncoder().encode(fragments.join("")), maxByteLength);
}

/** Change only the selected performed Note velocity tokens in an inspected Core Clip. */
export function rewriteValidatedNoteVelocities(
  source: Uint8Array, trackIndex: number, clipIndex: number,
  updates: ReadonlyMap<number, { before: number | null; after: number }>, maxByteLength: number,
): ByteSequence {
  const decoded = new TextDecoder("utf-8", { fatal: true, ignoreBOM: true }).decode(source);
  const track = arrayItemToken(decoded, objectFieldToken(decoded, 0, "tracks"), trackIndex);
  const clip = arrayItemToken(decoded, objectFieldToken(decoded, track.index, "clips"), clipIndex);
  const notes = objectFieldToken(decoded, clip.index, "notes");
  const fragments: string[] = [];
  let cursor = 0, index = 0;
  for (const item of arrayValueTokens(decoded, notes)) {
    const update = updates.get(index++);
    if (!update) continue;
    if (update.before === null) {
      const id = objectFieldToken(decoded, item.index, "id");
      const end = id.index + id[0].length;
      fragments.push(decoded.slice(cursor, end), ',"velocity":' + String(update.after));
      cursor = end;
    } else {
      const token = objectFieldToken(decoded, item.index, "velocity");
      fragments.push(decoded.slice(cursor, token.index), String(update.after));
      cursor = token.index + token[0].length;
    }
  }
  fragments.push(decoded.slice(cursor));
  return ByteSequence.capture(new TextEncoder().encode(fragments.join("")), maxByteLength);
}

/** Add a member after a known string field in an already validated object. */
export function insertValidatedNestedString(
  source: Uint8Array, ownerKey: string | null, afterKey: string, key: string, value: unknown, maxByteLength: number, index?: number,
): ByteSequence {
  const decoded = new TextDecoder("utf-8", { fatal: true, ignoreBOM: true }).decode(source);
  const owner = ownerKey === null ? undefined : objectFieldToken(decoded, 0, ownerKey);
  const start = owner && index !== undefined ? arrayItemToken(decoded, owner, index).index : owner?.index ?? 0;
  const anchor = objectFieldToken(decoded, start, afterKey);
  const end = anchor.index + anchor[0].length;
  const next = decoded.slice(0, end) + "," + JSON.stringify(key) + ":" + JSON.stringify(value) + decoded.slice(end);
  return ByteSequence.capture(new TextEncoder().encode(next), maxByteLength);
}

/** Remove one string field and one adjacent comma from a validated non-singleton object. */
export function removeValidatedNestedString(
  source: Uint8Array, ownerKey: string, key: string, maxByteLength: number,
): ByteSequence {
  return removeValidatedObjectField(source, ownerKey, key, maxByteLength);
}

export function removeValidatedObjectField(
  source: Uint8Array, ownerKey: string | null, key: string, maxByteLength: number,
): ByteSequence {
  const decoded = new TextDecoder("utf-8", { fatal: true, ignoreBOM: true }).decode(source);
  const ownerStart = ownerKey === null ? decoded.indexOf("{") : objectFieldToken(decoded, 0, ownerKey).index;
  const value = objectFieldToken(decoded, ownerStart, key);
  const end = jsonValueEnd(decoded, value);
  const tokens = new RegExp(tokenPattern);
  const colon = /[ \t\r\n]*:[ \t\r\n]*/y;
  tokens.lastIndex = ownerStart + 1;
  let depth = 0;
  let precedingComma = -1;
  for (let match = tokens.exec(decoded); match !== null; match = tokens.exec(decoded)) {
    const token = match[0];
    if (depth === 0) {
      if (token === "}") break;
      if (token === ",") precedingComma = match.index;
      if (token.startsWith('"')) {
        colon.lastIndex = tokens.lastIndex;
        if (colon.test(decoded) && colon.lastIndex === value.index) {
          const following = /[ \t\r\n]*,/y;
          following.lastIndex = end;
          const nextComma = following.exec(decoded);
          if (nextComma !== null) {
            const next = decoded.slice(0, match.index) + decoded.slice(end, following.lastIndex - 1) +
              decoded.slice(following.lastIndex);
            return ByteSequence.capture(new TextEncoder().encode(next), maxByteLength);
          }
          if (precedingComma >= 0) {
            const next = decoded.slice(0, precedingComma) + decoded.slice(precedingComma + 1, match.index) +
              decoded.slice(end);
            return ByteSequence.capture(new TextEncoder().encode(next), maxByteLength);
          }
        }
      }
    }
    if (token === "{" || token === "[") depth++;
    else if (token === "}" || token === "]") depth--;
  }
  throw new SdkError("SDK.INVALID_STRUCTURE", "Missing member separator for scoped removal.");
}

function inspectNumber(token: string): void {
  if (token.length > 128) {
    throw new SdkError("SDK.RESOURCE_LIMIT", "JSON number token exceeds 128 characters.");
  }
  const value = Number(token);
  const [mantissa = "", exponent = "0"] = token.toLowerCase().split("e");
  const [whole = "", fraction = ""] = mantissa.replace(/^-/, "").split(".");
  const digits = (whole + fraction).replace(/^0+/, "");
  if (digits === "") return;
  const significant = digits.replace(/0+$/, "");
  const scale = Number(exponent) - fraction.length + digits.length - significant.length;
  if (!Number.isFinite(value) || value === 0 || Math.abs(value) > Number.MAX_SAFE_INTEGER ||
      (Number.isInteger(value) &&
       (scale < 0 || significant.padEnd(significant.length + scale, "0") !== String(Math.abs(value))))) {
    throw new SdkError("SDK.NUMBER_RANGE", "JSON number exceeds the inspection range or rounds to an integer.");
  }
}

/** Count the encoded bytes of a top-level member value after strict JSON parsing. */
export function jsonMemberByteLength(source: Uint8Array, key: string): number {
  const text = new TextDecoder("utf-8", { fatal: true, ignoreBOM: true }).decode(source);
  const first = objectFieldToken(text, 0, key);
  return new TextEncoder().encode(text.slice(first.index, jsonValueEnd(text, first))).byteLength;
}

function jsonValueEnd(text: string, first: RegExpExecArray): number {
  let end = first.index + first[0].length;
  if (first[0] === "{" || first[0] === "[") {
    const tokens = new RegExp(tokenPattern);
    tokens.lastIndex = end;
    let depth = 1;
    for (let token = tokens.exec(text); token; token = tokens.exec(text)) {
      if (token[0] === "{" || token[0] === "[") depth++;
      if (token[0] === "}" || token[0] === "]") depth--;
      if (depth === 0) {
        end = tokens.lastIndex;
        break;
      }
    }
  }
  return end;
}

export function equalJson(a: unknown, b: unknown): boolean {
  if (a === b) return true;
  if (Array.isArray(a)) return Array.isArray(b) && a.length === b.length && a.every((v, i) => equalJson(v, b[i]));
  if (!a || !b || typeof a !== "object" || typeof b !== "object" || Array.isArray(b)) return false;
  const entries = Object.entries(a);
  const right = b as Record<string, unknown>;
  return entries.length === Object.keys(right).length && entries.every(([key, value]) =>
    Object.prototype.hasOwnProperty.call(right, key) && equalJson(value, right[key]));
}

export function resolvePointer(value: unknown, pointer: string): unknown {
  if (pointer === "") return value;
  for (const token of pointer.slice(1).split("/")) {
    const key = token.replace(/~1/g, "/").replace(/~0/g, "~");
    if (Array.isArray(value)) {
      if (!/^(?:0|[1-9][0-9]*)(?![\s\S])/.test(key) || Number(key) >= value.length) return undefined;
      value = value[Number(key)];
    } else if (value !== null && typeof value === "object" && Object.prototype.hasOwnProperty.call(value, key)) {
      value = (value as Record<string, unknown>)[key];
    } else {
      return undefined;
    }
  }
  return value;
}
