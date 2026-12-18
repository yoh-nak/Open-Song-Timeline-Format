// node examples/sdk/notation-melody/check-multi-rests.mjs AJV_2020_MODULE_PATH
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { resolve } from "node:path";
import { pathToFileURL } from "node:url";

const { default: Ajv } = await import(pathToFileURL(resolve(process.argv[2])).href);
const ajv = new Ajv({ strict: false, allErrors: true });
const read = path => JSON.parse(readFileSync(new URL(path, import.meta.url), "utf8"));
const inherited = "../../../reference/ostf-5.4.0/schema/";
ajv.addSchema(read(inherited + "ostf-common-1.0.schema.json"));
const notation = ajv.compile(read(inherited + "ostf-notation-1.0.schema.json"));
const amendment = ajv.compile(read("../../../spec/6.0/notation-multi-measure-rest.schema.json"));
const legacy = read("multi-rests.ostf").notation;
const native = read("native-multi-rests.ostf").notation;
assert(notation(legacy), ajv.errorsText(notation.errors));
assert(notation(native), ajv.errorsText(notation.errors));
assert(amendment(native), ajv.errorsText(amendment.errors));
assert.deepEqual(legacy.events, native.events);
assert.deepEqual(legacy.measures, native.measures);
const [span] = native.spans;
assert.equal(span.code, "ostf:multi-measure-rest");
assert.equal(span.start.measureId, native.measures[1].id);
assert.equal(span.end.measureId, native.measures[4].id);
assert.deepEqual(span.end.offsetQuarter, native.measures[4].durationQuarter);
for (const change of [
  s => { s.kind = "slur"; },
  s => { s.start.offsetQuarter.numerator = 1; },
  s => { s.end.offsetQuarter.numerator = 0; },
  s => { s.start = { eventId: native.events[0].id, edge: "start" }; },
  s => { s.eventIds = [native.events[0].id]; }
]) {
  const copy = structuredClone(native);
  change(copy.spans[0]);
  assert.equal(amendment(copy), false);
}
assert.equal(amendment({ ...native, extensions: legacy.extensions }), false);
console.log("D6-113: both Notation documents valid, six invalid representations rejected.");
