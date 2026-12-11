import { readFileSync } from "node:fs";
import { resolve } from "node:path";
import { pathToFileURL } from "node:url";

const installed = process.env.OSTF_TEST_INSTALLED_NPM;
const entry = name => installed
  ? pathToFileURL(resolve(installed, "dist", name))
  : new URL(`../../../sdk/typescript/dist/${name}`, import.meta.url);
const { checkDraftToolParameterProposal, parseDraftToolParameterCatalog } = await import(entry("plugin-entry.js"));
const { parseDraftToolProposalRequest } = await import(entry("tools-entry.js"));

const { cases } = JSON.parse(readFileSync(0, "utf8"));
const encoder = new TextEncoder();
const parse = (reader, value) => reader(encoder.encode(JSON.stringify(value)));
const results = cases.map(({ catalog, request, block, direct }) => checkDraftToolParameterProposal(
  parse(parseDraftToolParameterCatalog, catalog), direct ? request : parse(parseDraftToolProposalRequest, request), block,
));
process.stdout.write(JSON.stringify(results));
