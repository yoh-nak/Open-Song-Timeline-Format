// Only the host registers trusted callbacks. A score cannot choose a file or command.
import {isDeepStrictEqual} from "node:util";

export function bindVoice(selection, engine) {
  const selected=structuredClone(selection);
  const names=["singerId","singerVersion","fontId","fontVersion"];
  if (!selected || Object.keys(selected).length!==5 ||
      names.some(k=>typeof selected[k]!=="string" || !/^[A-Za-z0-9._-]{1,80}$/.test(selected[k])) ||
      typeof selected.fontSha256!=="string" || !/^[a-f0-9]{64}$/.test(selected.fontSha256))
    throw Error("invalid-voice-selection");
  if (typeof engine!=="function") throw Error("missing-voice-route");
  return async (job,signal)=>{
    const inspect=job.operation==="capabilities";
    if (!inspect && (job.operation!=="render" ||
        !isDeepStrictEqual(job.capabilities?.voiceSelection,selected)))
      throw Error("stale-voice-selection");
    const expected=job.capabilities?.engineId;
    const reply=await engine(job,signal,structuredClone(selected));
    if (inspect ? !isDeepStrictEqual(reply?.voiceSelection,selected) :
        reply?.engineId!==expected) throw Error("voice-selection-mismatch");
    return reply;
  };
}

import {fileURLToPath} from "node:url";
import {statSync} from "node:fs";
import {resolve} from "node:path";
import {processEngine} from "./singing_host.mjs";

export function ipaFontRoutes(python, assignments, directory) {
  const routes=new Map();
  for (const {voiceId,fontFile,selection} of assignments) {
    if (typeof voiceId!=="string" || !voiceId || routes.has(voiceId))
      throw Error("invalid-voice-route");
    const font=resolve(directory,fontFile);
    if (!statSync(font,{throwIfNoEntry:false})?.isFile())
      throw Error("missing-voice-font: "+voiceId);
    const call=processEngine(python,["-B","-X","utf8",
      fileURLToPath(new URL("./ipa_font.py",import.meta.url)),font]);
    routes.set(voiceId,bindVoice(selection,call));
  }
  return routes;
}
