import { readFile } from "node:fs/promises";
import { inspectDraftTrackFreezes, openProject } from "../../../sdk/typescript/dist/index.js";

const limits = { maxArchiveBytes: 200_000, maxExpandedBytes: 200_000, maxMembers: 16 };
const packageBytes = await readFile(new URL("../mixer-sends/two-sends.ostfp", import.meta.url));
const project = await openProject(packageBytes, limits);
const score = await project.score.original.identify();
const source = await readFile(new URL("./production.draft.json", import.meta.url));
const inspection = inspectDraftTrackFreezes(source, 65_536, score.sha256);
console.log(inspection.records);
