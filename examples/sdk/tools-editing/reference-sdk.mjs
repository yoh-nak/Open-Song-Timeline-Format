import { resolve } from "node:path";
import { pathToFileURL } from "node:url";

const installed = process.env.OSTF_TEST_INSTALLED_NPM;

export function sdkModule(name) {
  return installed
    ? pathToFileURL(resolve(installed, "dist", name))
    : new URL(`../../../sdk/typescript/dist/${name}`, import.meta.url);
}
