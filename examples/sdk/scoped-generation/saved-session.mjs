// SPDX-License-Identifier: MIT
// Each command runs in a separate process. Only save receives source bytes.
import {readFileSync} from "node:fs";
import {SavedArrangement} from "./saved-arrangement.mjs";

const [path,project,action,...args] = process.argv.slice(2);
const session = new SavedArrangement(path,project);
try {
  let result;
  if (action === "save") {
    const {source,context,selections,records} = JSON.parse(readFileSync(0));
    result = await session.saveCandidates(Buffer.from(source,"base64"),context,selections,records);
  } else if (action === "stage-part") {
    const {id,raw} = JSON.parse(readFileSync(0));
    result = await session.stagePart(...args,id,raw);
  } else if (action === "stage") {
    const {context,selections,records} = JSON.parse(readFileSync(0));
    result = await session.stage(args[0],args[1],context,selections,records);
  } else {
    if (!["open","candidate","origins","choices","recall","compare","apply","undo","redo"].includes(action)) throw new Error("Unknown command");
    result = await session[action](...args);
  }
  process.stdout.write(JSON.stringify(result));
} finally {
  session.close();
}
