import { readFileSync } from "node:fs";
import { readCatalogReply } from "./catalog-reply.mjs";

const cases = JSON.parse(readFileSync(0, "utf8"));
const result = cases.map(({ wire, expected }) => {
  try {
    return readCatalogReply(Buffer.from(wire), expected);
  } catch (error) {
    if (error.message === "catalog identity does not match request") return "wrong-target";
    if (error.diagnostic?.code) return error.diagnostic.code;
    throw error;
  }
});
process.stdout.write(JSON.stringify(result));
