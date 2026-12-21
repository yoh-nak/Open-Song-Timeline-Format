// SPDX-License-Identifier: MIT
// Each command runs in a separate process. Only the first receives source and candidates.
import {readFileSync} from "node:fs";
import {SavedArrangement} from "./saved-arrangement.mjs";

const [path,project,action,...args] = process.argv.slice(2);
const session = new SavedArrangement(path,project);
try {
  let result;
  if (action === "save") {
    const {source,context,selections,records} = JSON.parse(readFileSync(0));
    result = await session.saveCandidates(Buffer.from(source,"base64"),context,selections,records);
  } else {
    if (!["open","candidate","compare","apply","undo"].includes(action)) throw new Error("Unknown command");
    result = await session[action](...args);
  }
  process.stdout.write(JSON.stringify(result));
} finally {
  session.close();
}
