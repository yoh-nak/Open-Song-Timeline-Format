// Build the dependency-free modules as one script for engines without
// an ES module loader. Accept only the static declarations used by this unit.
import {readFileSync} from "node:fs";
const files=["scales","chart","plan","voices"];
let script="(function (api) {\n'use strict';\n";
for (const file of files) {
  const source=readFileSync(new URL(file+".mjs",import.meta.url),"utf8");
  const names=[];
  const body=source.replace(/^import \{([\w, ]+)\} from "\.\/(?:scales|chart)\.mjs";$/gm,
    (_,symbols)=>"const {"+symbols+"}=api;")
    .replace(/^export (function|const) (\w+)/gm,(_,kind,name)=>{
      names.push(name);
      return kind+" "+name;
    });
  if (/^\s*(?:export|import)\b/m.test(body) || !names.length) throw Error("Unexpected module syntax in "+file);
  script+="{\n"+body+"\nObject.assign(api,{"+names.join(",")+"});\n}\n";
}
script+="globalThis.ostfTheory=Object.freeze(api);\n})({});\n";
process.stdout.write(script);
