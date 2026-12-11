import assert from "node:assert/strict";
import { createHash } from "node:crypto";

function pythonDigest(surface, group, name) {
  const parameters = surface.groups[group]?.[name];
  assert.ok(Array.isArray(parameters), "Missing inspectable Python API ostf_sdk." + group + "." + name);
  assert.deepEqual(parameters, surface.root[name], "Python group signature differs from root: " + name);
  return createHash("sha256").update(JSON.stringify(parameters)).digest("hex");
}

function typeScriptDigest(surfaces, group, name) {
  const digest = surfaces[group]?.get(name)?.digest;
  assert.ok(digest, "Missing TypeScript API " + group + "/" + name);
  assert.equal(digest, surfaces["."]?.get(name)?.digest, "TypeScript group declaration differs from root: " + name);
  return digest;
}

function introductions({ id, typescript, introducedTypeScript = [] }) {
  assert.ok(Array.isArray(introducedTypeScript), "Expected an array of introduced TypeScript APIs: " + id);
  const names = new Set(introducedTypeScript);
  assert.ok(names.size === introducedTypeScript.length && [...names].every(name => typescript.includes(name)),
    "Introduced TypeScript APIs must be unique scoped names: " + id);
  return names;
}

export function buildStabilityApiInventory(stability, releasedTypes, candidateTypes, releasedPython, candidatePython) {
  return stability.operations.map(operation => {
    const { id, group, typescript, python } = operation;
    const introduced = introductions(operation);
    return {
      id, group,
      typescript: typescript.map(name => {
        if (introduced.has(name)) {
          assert.ok(!releasedTypes["."]?.has(name) && !releasedTypes["./" + group]?.has(name),
            "Introduced TypeScript API is already released: " + name);
        }
        return {
          name, releasedSha256: introduced.has(name) ? null : typeScriptDigest(releasedTypes, "./" + group, name),
          candidateSha256: typeScriptDigest(candidateTypes, "./" + group, name),
        };
      }),
      python: python.map(name => ({
        name, releasedSha256: pythonDigest(releasedPython, group.replaceAll("-", "_"), name),
        candidateSha256: pythonDigest(candidatePython, group.replaceAll("-", "_"), name),
      })),
    };
  });
}

export function verifyStabilityApiInventory(inventory, stability, typeScriptChanges) {
  assert.ok(Array.isArray(inventory), "Missing SDK stability API inventory");
  assert.deepEqual(inventory.map(({ id, group, typescript, python }) => ({
    id, group, typescript: typescript.map(({ name }) => name), python: python.map(({ name }) => name),
  })), stability.operations.map(({ id, group, typescript, python }) => ({ id, group, typescript, python })),
  "SDK stability API inventory differs from the proposed scope");
  const sha256 = /^[a-f0-9]{64}$/u;
  let typeScriptApis = 0;
  let pythonApis = 0;
  let changedTypeScriptApis = 0;
  let changedPythonApis = 0;
  let introducedTypeScriptApis = 0;
  for (const [index, { group, typescript, python }] of inventory.entries()) {
    const introduced = introductions(stability.operations[index]);
    for (const { name, releasedSha256, candidateSha256 } of python) {
      assert.match(releasedSha256 ?? "", sha256, "Invalid released API digest: " + name);
      assert.match(candidateSha256 ?? "", sha256, "Invalid candidate API digest: " + name);
    }
    for (const { name, releasedSha256, candidateSha256 } of typescript) {
      const isIntroduced = introduced.has(name);
      assert.match(candidateSha256 ?? "", sha256, "Invalid candidate API digest: " + name);
      if (isIntroduced) {
        assert.equal(releasedSha256, null, "Introduced TypeScript API has a released digest: " + name);
        introducedTypeScriptApis++;
      } else {
        assert.match(releasedSha256 ?? "", sha256, "Invalid released API digest: " + name);
      }
      for (const entry of [".", "./" + group]) {
        const audit = typeScriptChanges[entry];
        const added = audit?.added?.find(row => row.name === name);
        assert.deepEqual(added, isIntroduced ? { name, candidateSha256 } : undefined,
          "TypeScript stability inventory disagrees with export additions: " + entry + "/" + name);
        const change = audit?.changed.find(row => row.name === name);
        assert.deepEqual(change && [change.previousSha256, change.candidateSha256],
          isIntroduced || releasedSha256 === candidateSha256 ? undefined : [releasedSha256, candidateSha256],
          "TypeScript stability inventory disagrees with export review: " + entry + "/" + name);
      }
      typeScriptApis++;
      if (!isIntroduced && releasedSha256 !== candidateSha256) changedTypeScriptApis++;
    }
    pythonApis += python.length;
    changedPythonApis += python.filter(row => row.releasedSha256 !== row.candidateSha256).length;
  }
  const result = { operations: inventory.length, typeScriptApis, pythonApis, changedTypeScriptApis, changedPythonApis };
  if (introducedTypeScriptApis) result.introducedTypeScriptApis = introducedTypeScriptApis;
  if (Object.hasOwn(stability, "reviewedChanges")) {
    result.reviewedChanges = verifyStabilityApiReviews(inventory, stability.reviewedChanges);
  }
  return result;
}

function reviewKey({ operation, language, name, releasedSha256, candidateSha256 }) {
  return JSON.stringify([operation, language, name, releasedSha256, candidateSha256]);
}

function verifyStabilityApiReviews(inventory, reviews) {
  assert.ok(Array.isArray(reviews), "Invalid SDK stability API review list");
  const pending = new Map();
  for (const entry of inventory) {
    for (const language of ["typescript", "python"]) {
      for (const { name, releasedSha256, candidateSha256 } of entry[language]) {
        if (releasedSha256 !== null && releasedSha256 !== candidateSha256) {
          const change = { operation: entry.id, language, name, releasedSha256, candidateSha256 };
          pending.set(reviewKey(change), change);
        }
      }
    }
  }
  const applied = [];
  for (const review of reviews) {
    assert.ok(review && typeof review === "object", "Invalid SDK stability API review");
    const { operation, language, name, reason, evidence } = review;
    const label = [operation, language, name].join("/");
    assert.ok([reason, evidence].every(value => typeof value === "string" && value.trim()),
      "SDK stability API review requires a reason and evidence: " + label);
    const key = reviewKey(review);
    const change = pending.get(key);
    assert.ok(change, "Unused, stale or duplicate SDK stability API review: " + label);
    pending.delete(key);
    applied.push({ ...change, reason, evidence });
  }
  assert.equal(pending.size, 0, "Unreviewed SDK stability API changes:\n" +
    [...pending.values()].map(({ operation, language, name, releasedSha256, candidateSha256 }) =>
      `${operation}/${language}/${name} ${releasedSha256} -> ${candidateSha256}`).join("\n"));
  return applied;
}
