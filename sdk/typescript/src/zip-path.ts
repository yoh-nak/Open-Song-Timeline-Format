import { SdkError } from "./index.js";
import { FOLDS, REPERTOIRE } from "./unicode15-data.js";

const ranges = REPERTOIRE.split(/\s+/).map((row) => row.split(":").map((hex) => Number.parseInt(hex, 16)));
const folds = new Map(FOLDS.split(/\s+/).map((row): [string, string] => {
  const [from, to] = row.split(":") as [string, string];
  return [String.fromCodePoint(Number.parseInt(from, 16)),
    String.fromCodePoint(...to.split(",").map((hex) => Number.parseInt(hex, 16)))];
}));
const utf8 = new TextDecoder("utf-8", { fatal: true, ignoreBOM: true });
// Kawi sign killer gained canonical combining class 9 in Unicode 15.
const hasNormalization = "a\u0300\u{11F41}".normalize("NFD") === "a\u{11F41}\u0300";

function inRepertoire(value: number): boolean {
  let low = 0;
  let high = ranges.length;
  while (low < high) {
    const mid = (low + high) >>> 1;
    const [start, end] = ranges[mid] as [number, number];
    if (value < start) high = mid;
    else if (value > end) low = mid + 1;
    else return true;
  }
  return false;
}

export function decodeZipPath(name: Uint8Array, flags: number): string {
  const nonAscii = name.some((byte) => byte >= 128);
  if (nonAscii && ((flags & 0x800) === 0 || !hasNormalization)) {
    throw new SdkError("SDK.UNSUPPORTED_FORMAT", "Unicode ZIP names require the UTF-8 flag and Unicode 15 normalization.");
  }
  let path: string;
  try {
    path = utf8.decode(name);
  } catch {
    throw new SdkError("SDK.INVALID_PACKAGE_HEADER", "ZIP name is not valid UTF-8.");
  }
  const value = path.endsWith("/") ? path.slice(0, -1) : path;
  const points = [...value];
  if (points.length > 1024 || /[\\:%\u0000-\u001f\u007f-\u009f]/u.test(value) ||
      value.split("/").some((part) => part === "" || part === "." || part === "..")) {
    throw new SdkError("SDK.INVALID_PACKAGE_HEADER", "ZIP path is not a supported NFC relative path.");
  }
  if (nonAscii && points.some((char) => !inRepertoire(char.codePointAt(0)!))) {
    throw new SdkError("SDK.UNSUPPORTED_FORMAT", "ZIP path uses a code point outside the Unicode 15 repertoire.");
  }
  if (value !== value.normalize("NFC")) {
    throw new SdkError("SDK.INVALID_PACKAGE_HEADER", "ZIP path is not NFC.");
  }
  return path;
}

/** For collision checks only. Member lookup continues to use the exact name. */
export function zipPathKey(path: string): string {
  return [...path.normalize("NFD")].map((char) => folds.get(char) ?? char).join("").normalize("NFC");
}

