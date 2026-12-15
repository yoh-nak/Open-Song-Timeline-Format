import { resolve } from "node:path";
import { pathToFileURL } from "node:url";

const installed = process.env.OSTF_TEST_INSTALLED_NPM;

export function sdkModule(name) {
  return installed
    ? pathToFileURL(resolve(installed, "dist", name))
    : new URL(`../../../sdk/typescript/dist/${name}`, import.meta.url);
}

export function reserveSplitNoteIds(selection, changes) {
  const count = changes.reduce((sum, row) => sum + Math.max(0, row.strokes.length - 1), 0);
  const ids = Object.hasOwn(selection, "newNoteIds")
    ? selection.newNoteIds : Array.from({ length: count }, (_, index) => `js.split.${index + 1}`);
  if (!Array.isArray(ids) || !ids.every(id => typeof id === "string" && id.length > 0)) {
    throw new Error("Expected a list of reserved note IDs.");
  }
  return ids;
}
