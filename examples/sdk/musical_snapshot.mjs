import { readFile } from "node:fs/promises";
import { EfficientCommitHost, makeMusicalSnapshotInventory, projectOstfpMusicalSnapshot } from "../../sdk/typescript/dist/index.js";

const source = await readFile(new URL("../../reference/ostf-5.4.0/examples/10-generative-portable-project.ostfp", import.meta.url));
const limits = { maxArchiveBytes: 2000000, maxExpandedBytes: 2000000, maxMembers: 100 };
const projection = await projectOstfpMusicalSnapshot(source, limits);
const { inventory } = await makeMusicalSnapshotInventory(projection.snapshot.original.copyBytes(), limits, 100000, 300000);
const host = new EfficientCommitHost(inventory, 32);
console.log(JSON.stringify({
  parent: await projection.original.identify(),
  snapshot: await projection.snapshot.original.identify(),
  members: projection.snapshot.memberPaths,
  omitted: projection.omittedMemberPaths,
  activeInventory: host.current().inventoryIdentity,
}, null, 2));
