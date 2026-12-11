import { readFile, writeFile } from "node:fs/promises";
import { inspectOstfp, validateCoreSongReferences, SdkError } from "../../sdk/typescript/dist/index.js";
import { projectOstfpToScore } from "../../sdk/typescript/dist/conversion-entry.js";

const [input, archiveOutput, scoreOutput] = process.argv.slice(2);
if (!input || !archiveOutput) {
  console.error("Usage: node examples/sdk/inspect_ostfp.mjs INPUT.ostfp COPY.ostfp [SCORE.ostf]");
  process.exitCode = 2;
} else {
  try {
    const pkg = await inspectOstfp(await readFile(input), {
      maxArchiveBytes: 32 * 1024 * 1024,
      maxMembers: 512,
      maxExpandedBytes: 64 * 1024 * 1024,
    });
    const scoreBytes = pkg.score.original.copyBytes();
    const validation = validateCoreSongReferences(scoreBytes, scoreBytes.length);
    await writeFile(archiveOutput, pkg.original.copyBytes(), { flag: "wx" });
    const projection = scoreOutput ? projectOstfpToScore(pkg) : undefined;
    if (projection) await writeFile(scoreOutput, projection.output.copyBytes(), { flag: "wx" });
    console.log(JSON.stringify({
      scope: pkg.scope,
      validation: validation.scope,
      title: pkg.score.title,
      paths: pkg.memberPaths,
      requiredOpaque: pkg.requiredOpaqueDocumentPaths,
      dspGraphIds: pkg.dspGraphIds,
      playback: pkg.playback,
      storedRenderers: pkg.storedRenderers,
      productionRouting: pkg.productionRouting,
      portableDeviceDependencies: pkg.portableDeviceDependencies,
      resourceUses: pkg.resourceUses,
      unboundResources: pkg.unboundResources,
      unresolvedExternalAssets: pkg.unresolvedExternalAssetIds,
      omittedFromScore: projection?.omittedMemberPaths,
    }, null, 2));
  } catch (error) {
    console.error(error instanceof SdkError ? error.diagnostic : error);
    process.exitCode = 1;
  }
}
