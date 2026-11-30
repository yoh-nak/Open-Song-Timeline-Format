import { readFile } from "node:fs/promises";
import { LiteCollapseError, projectCoreToLite } from "ostf-sdk-development";

const source = await readFile(new URL("rehearsal.ostf", import.meta.url));
try {
  const result = await projectCoreToLite(source, 16384, 16384, 512, ["subtitle"],
    { sourceUri: "rehearsal.ostf", outputUri: "rehearsal.ostfl.json" });
  console.log(JSON.stringify(result.report, null, 2));
} catch (error) {
  if (!(error instanceof LiteCollapseError) || !error.report) throw error;
  console.log(JSON.stringify(error.report, null, 2));
}
