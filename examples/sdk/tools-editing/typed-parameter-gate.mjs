import { readFileSync } from "node:fs";
import {
  checkDraftToolParameterProposal, parseDraftToolParameterCatalog, parseDraftToolProposalRequest,
} from "../../../sdk/typescript/dist/index.js";

const { cases } = JSON.parse(readFileSync(0, "utf8"));
const encoder = new TextEncoder();
const parse = (reader, value) => reader(encoder.encode(JSON.stringify(value)));
const results = cases.map(({ catalog, request, block, direct }) => checkDraftToolParameterProposal(
  parse(parseDraftToolParameterCatalog, catalog), direct ? request : parse(parseDraftToolProposalRequest, request), block,
));
process.stdout.write(JSON.stringify(results));
