import assert from "node:assert/strict";
import { createHash } from "node:crypto";

export const liteOutcomeFiles = Object.freeze({
  javascript: "lite-outcomes-javascript.json",
  python: "lite-outcomes-python.json",
});

const cases = [
  ["strict", "rejected", "strict", ["/song/subtitle", "/song/languages"]],
  ["partial", "partial", "allow-loss", ["/song/subtitle", "/song/languages"]],
  ["insufficient-permission", "rejected", "allow-loss", ["/song/languages"]],
  ["complete", "complete", "strict", []],
  ["ostfp-partial", "partial", "allow-loss", ["/song/subtitle", "/song/languages"]],
  ["ostfp-rejected", "rejected", "allow-loss", ["/projectId", "/song/languages"]],
  ["ostfp-wrapper-retained", "rejected", "strict", ["/projectId", "/song/subtitle", "/song/languages"]],
];

function artifact(bytes, uri, mediaType) {
  return { uri, mediaType, byteLength: bytes.byteLength, sha256: createHash("sha256").update(bytes).digest("hex") };
}

export function verifyLiteConversionOutcomes(javascript, python, originalCore, originalArchive) {
  const clean = JSON.parse(originalCore);
  delete clean.song.subtitle;
  delete clean.song.languages;
  const strictCore = Buffer.from(JSON.stringify(clean));
  const expectedChart = {
    format: "OSTF-Lite", version: "1.0.0", title: "Four bars", tempo: 96, key: "Am",
    sections: [{ name: "A", bars: 4, chords: ["Am", "F", "C", "G"] }],
  };

  function inspect(rows) {
    assert.ok(Array.isArray(rows));
    assert.equal(rows.length, cases.length, "Lite case count");
    return rows.map(({ example, status, candidate, report }, index) => {
      const [name, expectedStatus, policy, pointers] = cases[index];
      assert.equal(example, name, "Lite case identity");
      assert.equal(status, expectedStatus, name);
      const archived = name.startsWith("ostfp-");
      const rejected = status === "rejected";
      const source = archived
        ? artifact(originalArchive, "rehearsal.ostfp", "application/vnd.ostf-project+zip")
        : artifact(name === "complete" ? strictCore : originalCore, "rehearsal.ostf", "application/json");
      assert.deepEqual(report.source, source, name + " source identity");
      assert.equal(report.format, "OSTF-Lite-Conversion-Report", name);
      assert.equal(report.version, "1.0.0", name);
      assert.equal(report.direction, "collapse", name);
      assert.equal(report.basis, "implementation-report", name);
      assert.equal(report.policy, policy, name);
      assert.equal(report.status, rejected ? "rejected" : "completed", name);
      assert.deepEqual(report.identityMappings, [], name);
      assert.deepEqual(report.losses.map(({ pointer, documentPath, code, severity }) => [pointer, documentPath, code, severity]),
        pointers.map(pointer => [
          pointer,
          archived ? (pointer === "/projectId" ? "manifest.json" : "music/rehearsal.ostf") : "rehearsal.ostf",
          pointer === "/projectId" ? "identity-change" : "unsupported-field",
          rejected ? "not-representable" : "information-loss",
        ]), name + " loss locations and disposition");
      if (rejected) {
        assert.equal(candidate, undefined, name + " candidate");
        assert.ok(!Object.hasOwn(report, "output"), name + " output identity");
        return report;
      }
      assert.equal(typeof candidate, "string", name + " candidate");
      const { output, ...common } = report;
      assert.deepEqual(output, artifact(Buffer.from(candidate), "four-bars.ostfl", "application/json"), name + " output identity");
      assert.deepEqual(JSON.parse(candidate), expectedChart, name + " musical result");
      return common;
    });
  }

  assert.deepEqual(inspect(javascript), inspect(python), "JavaScript and Python Lite conversion reports");
}
