import { createHash } from "node:crypto";
import { readFileSync, statSync } from "node:fs";
import { resolve } from "node:path";
import { fileURLToPath } from "node:url";

const root = fileURLToPath(new URL("../", import.meta.url));
const read = (path) => readFileSync(resolve(root, path));
const json = (path) => JSON.parse(read(path));
const sha256 = (bytes) => createHash("sha256").update(bytes).digest("hex");

const plan = json("registry/specification-plan.json");
const lock = json("baseline.lock.json");
const audit = json("registry/conformance-inventory.json");
const archive = read(lock.archive);
if (audit.baselineVersion !== lock.sourceRelease ||
    plan.baseline.version !== lock.sourceRelease ||
    plan.baseline.archivePath !== lock.archive ||
    plan.baseline.sha256 !== lock.sha256 ||
    archive.length !== lock.byteLength ||
    sha256(archive) !== lock.sha256) {
  throw new Error("Pinned baseline identity mismatch");
}

const members = new Map(lock.members.map((member) => [member.path, member]));
const familyKeys = new Set(plan.families.map((family) => family.key));
for (const key of Object.keys(audit.families)) {
  if (!familyKeys.has(key)) throw new Error(`Unknown family: ${key}`);
}
for (const family of plan.families) {
  const record = audit.families[family.key];
  if (!record?.nextWitness || !record.normativeMembers.length) {
    throw new Error(`Missing audit scope for ${family.key}`);
  }
  for (const path of record.normativeMembers) {
    if (!members.has(path)) throw new Error(`Unpinned normative member: ${path}`);
  }
  const schema = family.baselineSchema;
  if (members.get(schema.archiveMember)?.sha256 !== schema.sha256) {
    throw new Error(`Schema pin mismatch for ${family.key}`);
  }
  for (const path of record.witnessPaths) {
    if (!statSync(resolve(root, path)).isFile()) {
      throw new Error(`Witness path is not a file: ${path}`);
    }
  }
}
console.log(`Inventory references checked for ${familyKeys.size} families. SDK conformance was not evaluated.`);
