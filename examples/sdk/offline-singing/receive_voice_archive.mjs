// Offline receiver. Only a host-supplied configuration may reference local files.
import {readFileSync} from "node:fs";
import {dirname,resolve} from "node:path";
import {localFontRoute} from "./voice_archive.mjs";
import {exportVoiceArchive} from "./export_stems.mjs";

async function main([file,pin,config,output,mode,python,...span]) {
  if (!["stored","auto","fresh"].includes(mode) ||
      (mode==="stored" ? python!=="-" : !python || python==="-") ||
      (span.length!==0 && span.length!==2) || !span.every(x=>/^-?\d+$/.test(x)))
    throw Error("expected OSTFP SHA256 HOST_JSON NEW_DIRECTORY stored|auto|fresh PYTHON_OR_DASH [START END]");
  const cast=JSON.parse(readFileSync(config));
  const routes=mode==="stored" ? [] :
    cast.map(a=>[a.voiceId,localFontRoute(python,a,dirname(resolve(config)))]);
  const result=await exportVoiceArchive(readFileSync(file),pin,cast,output,{
    routes,requireFresh:mode==="fresh",range:span.length ? span.map(Number) : undefined
  });
  process.stdout.write(JSON.stringify(result)+"\n");
}
main(process.argv.slice(2)).catch(error=>{
  process.stderr.write(JSON.stringify({error:error.message})+"\n");
  process.exitCode=1;
});
