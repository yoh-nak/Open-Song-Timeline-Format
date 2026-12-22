// Offline CLI. The caller supplies a trusted package digest and chooses both singers.
import {readFileSync} from "node:fs";
import {exportProjectStems} from "./export_stems.mjs";

async function main(args) {
  const [file,pin,directory,lead,lower,policy="exact",...span] = args;
  if (args.length<5 || !/^[a-f0-9]{64}$/.test(pin) ||
      !["exact","allow-approximation"].includes(policy) ||
      (span.length!==0 && span.length!==2) || !span.every(s=>/^-?\d+$/.test(s)))
    throw Error("expected FILE SHA256 NEW_DIRECTORY LEAD LOWER [POLICY [START END]]");
  const range = span.length ? span.map(Number) : undefined;
  const manifest = await exportProjectStems(readFileSync(file),pin,[lead,lower],directory,{policy,range});
  process.stdout.write(JSON.stringify(manifest)+"\n");
}
main(process.argv.slice(2)).catch(error=>{
  process.stderr.write(JSON.stringify({error:error.message})+"\n");
  process.exitCode=1;
});
