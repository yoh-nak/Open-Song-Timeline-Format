import { readFile } from "node:fs/promises";
import { projectOstfpToLite } from "ostf-sdk-development";

const source = await readFile(new URL("rehearsal.ostfp", import.meta.url));
const limits = { maxArchiveBytes: 65536, maxExpandedBytes: 65536, maxMembers: 3 };
const { output, report } = await projectOstfpToLite(source, limits, "rehearsal", 16384, 512,
  ["subtitle", "languages"], { sourceUri: "rehearsal.ostfp", outputUri: "four-bars.ostfl.json" });
console.log(JSON.stringify({ liteJson: new TextDecoder().decode(output.copyBytes()), report }, null, 2));
