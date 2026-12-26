// One revision 1 scale context from stdin. Empty output array means no edit.
import {proposeScales} from "./plan.mjs";
const chunks=[];
let bytes=0;
for await (const chunk of process.stdin) {
  bytes+=chunk.length;
  if (bytes>65536) throw RangeError("Scale context exceeds 65536 bytes");
  chunks.push(chunk);
}
const decoder=new TextDecoder("utf-8",{fatal:true});
const context=JSON.parse(decoder.decode(Buffer.concat(chunks)));
process.stdout.write(JSON.stringify(proposeScales(context)));
