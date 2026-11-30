import { projectOstfpToLite } from "ostf-sdk-development";

// Call with the bytes of rehearsal.ostfp to list the project fields left out of the chart.
export async function listOmissions(project: Uint8Array): Promise<string[]> {
  const limits = { maxArchiveBytes: 65536, maxExpandedBytes: 65536, maxMembers: 3 };
  const { report } = await projectOstfpToLite(project, limits, "rehearsal", 16384, 512,
    ["subtitle", "languages"], { sourceUri: "rehearsal.ostfp", outputUri: "four-bars.ostfl.json" });
  return report.losses.map(loss => loss.documentPath + "#" + loss.pointer);
}
