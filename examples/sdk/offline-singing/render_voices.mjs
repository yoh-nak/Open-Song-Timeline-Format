// Accept a trusted host configuration separately from the OSTF score.
import {readFileSync} from "node:fs";
import {dirname,resolve} from "node:path";
import {singingHost} from "./singing_host.mjs";
import {ipaFontRoutes} from "./bind_voice.mjs";
import {exportStems} from "./export_stems.mjs";

async function main([python,scoreFile,config,directory]) {
  if (!directory) throw Error("expected PYTHON SCORE HOST_JSON NEW_DIRECTORY");
  const score=readFileSync(scoreFile);
  const routes=ipaFontRoutes(python,JSON.parse(readFileSync(config)),dirname(resolve(config)));
  const host=singingHost(python,routes);
  const plan=await host.inspect(score);
  if (!plan.ready) {
    const voices=plan.voices.map(({job})=>({voiceId:job.voice.id,unsupported:job.unsupported}));
    process.stderr.write(JSON.stringify({error:"unsupported-phoneme",voices})+"\n");
    process.exitCode=1;
    return;
  }
  const output=await host.render(score,plan);
  process.stdout.write(JSON.stringify(exportStems(plan,output,directory))+"\n");
}
main(process.argv.slice(2)).catch(error=>{
  process.stderr.write(JSON.stringify({error:error.message})+"\n");
  process.exitCode=1;
});
