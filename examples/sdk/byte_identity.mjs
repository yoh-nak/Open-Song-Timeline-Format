// Authored example. First build sdk/typescript; no execution claimed here.
// From repository root: node examples/sdk/byte_identity.mjs
import { ByteSequence, SDK_VERSION } from "../../sdk/typescript/dist/index.js";

const input = new TextEncoder().encode("abc");
const snapshot = ByteSequence.capture(input, 1024);
input[0] = 120;
const identity = await snapshot.identify();
console.log(JSON.stringify({
  sdkVersion: SDK_VERSION,
  purpose: "Original byte identity; no OSTF parsing or music processing",
  identity,
  retainedText: new TextDecoder().decode(snapshot.copyBytes()),
}, null, 2));
