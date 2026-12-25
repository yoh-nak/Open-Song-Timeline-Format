// Control thread. Host retains the preview digest outside the new OSTFP.
import {execFileSync} from "node:child_process";
import {createHash} from "node:crypto";
import {mkdtempSync,readFileSync,rmSync,writeFileSync} from "node:fs";
import {tmpdir} from "node:os";
import {join} from "node:path";
import {fileURLToPath,pathToFileURL} from "node:url";
import {readCastState,saveReviewedCastState} from "./cast_receiver.mjs";
import {playStoredCast} from "./play_stored_cast.mjs";

// Host-owned executable and local registration options only. This blocks
// while the full score is rendered and the independent reader checks PCM.
export function bakeReviewedTake(python,{request,reply,held},voiceOrder,options=[]) {
  const state=saveReviewedCastState(request,reply,voiceOrder,held);
  const score=Buffer.from(request.score,"base64");
  const project=bake(python,score,state.bytes,state.sha256,options);
  return {score,state,project};
}

function bake(python,original,bytes,pin,options) {
  const state=readCastState(bytes,pin);
  const plain=state.format==="offline-cast-state/2";
  if (!plain && !["offline-cast-state/3","offline-cast-state/4","offline-cast-state/5"].includes(state.format))
    throw Error("expected an archive, timing preview or reviewed state");
  const castBytes=Buffer.from(JSON.stringify(state.cast));
  if (plain && createHash("sha256").update(castBytes).digest("hex")!==state.castSha256)
    throw Error("original cast bytes required for this archive");
  if (createHash("sha256").update(original).digest("hex")!==state.cast.sourceSha256)
    throw Error("wrong preview score");
  const dir=mkdtempSync(join(tmpdir(),"ostf-preview-"));
  try {
    const cast=join(dir,"cast.json"),source=join(dir,"source.ostf");
    const project=join(dir,"preview.ostfp"),preview=join(dir,"preview.json");
    writeFileSync(cast,castBytes);
    writeFileSync(source,original);
    writeFileSync(preview,bytes);
    const script=fileURLToPath(new URL("bake_cast.py",import.meta.url));
    const digest=execFileSync(python,["-I","-B","-X","utf8",script,source,cast,project,
      ...options,...(plain ? [] : ["--preview-state",preview])],{encoding:"utf8",timeout:180000,windowsHide:true}).trim();
    playStoredCast(bytes,pin,project,digest);
    const archive=readFileSync(project);
    if (createHash("sha256").update(archive).digest("hex")!==digest) throw Error("project changed");
    return {bytes:archive,sha256:digest};
  } finally {
    rmSync(dir,{recursive:true,force:true});
  }
}

if (process.argv[1] && pathToFileURL(process.argv[1]).href===import.meta.url) {
  const [python,score,statePath,pin,output,...options]=process.argv.slice(2);
  if (!output) throw Error("expected python score preview sha256 new-project [local singer options]");
  const project=bake(python,readFileSync(score),readFileSync(statePath),pin,options);
  writeFileSync(output,project.bytes,{flag:"wx"});
  console.log(project.sha256);
}
