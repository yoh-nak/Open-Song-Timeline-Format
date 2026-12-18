// Use the published schemas extracted by compatibility.py without fetching remote references.
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { resolve } from "node:path";
import { pathToFileURL } from "node:url";
const {default: Ajv} = await import(pathToFileURL(resolve(process.argv[2])).href);
const ajv = new Ajv({strict:false, allErrors:true});
const read = path => JSON.parse(readFileSync(path,"utf8"));
const dir = "artifacts/d6113-compat/";
const schemas = read(dir+"schemas.json");
ajv.addSchema(Object.values(schemas));
const core = ajv.getSchema(schemas["schema/6.0.0/core.schema.json"].$id);
const overlay = ajv.compile(read("spec/6.0/notation-multi-measure-rest.schema.json"));
for (const name of ["base","legacy","preserved","migrated","added","resized","cleared","released"]) {
  const score = read(dir+name+".ostf");
  assert(core(score),name+" "+ajv.errorsText(core.errors));
  assert(overlay(score.notation),name+" "+ajv.errorsText(overlay.errors));
  console.log(name,"OSTF 6.0.0 Core + D6-113 structural checks passed");
}
