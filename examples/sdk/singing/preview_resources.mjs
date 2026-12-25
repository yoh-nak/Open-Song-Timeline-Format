// Reference host only. Never resolve code or data paths supplied by the score.
import assert from "node:assert/strict";
import {createHash} from "node:crypto";
import {readFileSync} from "node:fs";

const sha = bytes => createHash("sha256").update(bytes).digest("hex");
const fileHash = name => sha(readFileSync(new URL(name, import.meta.url)));

export function bundledResources(singers) {
  const sdk = "../../../sdk/python/src/ostf_sdk/";
  const engineSha256 = fileHash(sdk+"_singing.py");
  const settings = sha([fileHash("refresh.py"), fileHash(sdk+"_offline_singing.py"),
                        fileHash(sdk+"_validation.py")].join("\n"));
  const renderProfile = {format:"offline-render-profile/1", engineId:"preview-ipa/1",
                         engineSha256, settingsId:"timed-ipa/1."+settings};
  const singerBindings = Object.fromEntries(Object.entries(singers).map(([track,id]) => {
    assert.ok(["warm","bright"].includes(id));
    const singer = {id, version:"1", sha256:sha(engineSha256+"\n"+id)};
    return [track, {format:"offline-singer/1", singer, model:null, voicebank:null}];
  }));
  return {renderProfile, singerBindings};
}

function keys(value, expected) {
  assert.ok(value && typeof value === "object" && !Array.isArray(value));
  assert.deepEqual(Object.keys(value).sort(), expected.sort());
}
const text = v => typeof v === "string" && v.trim().length > 0;
const digest = v => typeof v === "string" && /^[0-9a-f]{64}$/.test(v);

export function validateResources(resources, singers) {
  keys(resources, ["renderProfile","singerBindings"]);
  const {renderProfile:p, singerBindings} = resources;
  keys(p, ["format","engineId","engineSha256","settingsId"]);
  assert.ok(p.format === "offline-render-profile/1" && text(p.engineId) &&
            digest(p.engineSha256) && text(p.settingsId), "invalid render profile");
  keys(singerBindings, Object.keys(singers));
  for (const [track,b] of Object.entries(singerBindings)) {
    keys(b, ["format","singer","model","voicebank"]);
    assert.ok(b.format === "offline-singer/1" && b.singer?.id === singers[track],
              "singer resource mismatch");
    for (const r of [b.singer, b.model, b.voicebank]) {
      if (r === null) continue;
      keys(r, ["id","version","sha256"]);
      assert.ok(text(r.id) && text(r.version) && digest(r.sha256), "invalid resource identity");
    }
  }
}
