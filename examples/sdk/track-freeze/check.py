"""Check draft freeze declaration diagnostics in the JavaScript and Python SDKs."""

from copy import deepcopy
import json
from pathlib import Path
import subprocess

from ostf_sdk import SdkError, inspect_draft_track_freezes

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
SOURCE = json.loads((HERE / "production.draft.json").read_bytes())
ACTIVE_SHA256 = SOURCE["score"]["sha256"]
CASES = []


def add(name, issues=None, *, mutate=lambda _: None, digest=ACTIVE_SHA256, limit=65_536, error=None):
    document = deepcopy(SOURCE)
    mutate(document)
    CASES.append((name, json.dumps(document), limit, digest, error or {"issues": issues}))


add("declared MIDI freeze", [[]])
add("declared audio freeze", [[]], mutate=lambda doc: doc["trackFreezes"][0].update(channelId="recording"))
add("legacy live channels", [], mutate=lambda doc: doc.pop("trackFreezes"))
add("empty freeze array", [], mutate=lambda doc: doc.update(trackFreezes=[]))
add("missing render", [["missing-render-asset"]], mutate=lambda doc: doc["assets"].clear())
add("ambiguous render", [["ambiguous-render-asset"]], mutate=lambda doc: doc["assets"].extend(doc["assets"]))
add("wrong channels", [["channel-count-mismatch"]], mutate=lambda doc: doc["assets"][0].update(audioChannels=2))
add("invalid render fields", [["invalid-render-declaration"]], mutate=lambda doc: doc["assets"][0].update(frameCount=0))
add("absent channel", [["missing-channel"]], mutate=lambda doc: doc["trackFreezes"][0].update(channelId="other"))
add("ambiguous channel", [["ambiguous-channel"]], mutate=lambda doc: doc["channels"].append(doc["channels"][0]))
add("bus", [["ineligible-channel"]], mutate=lambda doc: doc["channels"][0].update(kind="bus"))
add("active Score differs", [["stale-score"]], digest="a" * 64)
add("Production Score differs", [["stale-score"]], mutate=lambda doc: doc["score"].update(sha256="a" * 64))
add("duplicate freeze", mutate=lambda doc: doc["trackFreezes"].extend(doc["trackFreezes"]),
    error={"error": "SDK.INVALID_STRUCTURE", "pointer": "/trackFreezes/1/channelId"})
add("malformed freeze", mutate=lambda doc: doc["trackFreezes"][0].update(endTick=0),
    error={"error": "SDK.INVALID_STRUCTURE", "pointer": "/trackFreezes/0"})
add("future field", mutate=lambda doc: doc["trackFreezes"][0].update(extra=True),
    error={"error": "SDK.INVALID_STRUCTURE", "pointer": "/trackFreezes/0"})
add("malformed Score digest", digest="wrong", error={"error": "SDK.INVALID_ARGUMENT", "pointer": None})
add("byte bound", limit=32, error={"error": "SDK.RESOURCE_LIMIT", "pointer": None})


def inspect_python(source, limit, sha):
    try:
        result = inspect_draft_track_freezes(source.encode(), limit, sha)
    except SdkError as error:
        return {"error": error.diagnostic.code, "pointer": error.pointer}
    assert result.original.copy_bytes() == source.encode()
    return {"issues": [list(record.issues) for record in result.records]}


NODE = """
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { inspectDraftTrackFreezes } from "./sdk/typescript/dist/index.js";
const cases = JSON.parse(readFileSync(0, "utf8"));
const results = cases.map(([name, text, limit, sha]) => {
  const source = Buffer.from(text);
  let result;
  try {
    result = inspectDraftTrackFreezes(source, limit, sha);
  } catch (error) {
    return {error: error.diagnostic.code, pointer: error.pointer ?? null};
  }
  assert.deepEqual(Buffer.from(result.original.copyBytes()), source, name);
  return {issues: result.records.map(record => record.issues)};
});
console.log(JSON.stringify(results));
"""


if __name__ == "__main__":
    result = subprocess.run(["node", "--input-type=module", "-e", NODE], cwd=ROOT,
                            input=json.dumps(CASES), text=True, capture_output=True, check=True)
    for (name, source, limit, digest, expected), javascript in zip(CASES, json.loads(result.stdout), strict=True):
        assert javascript == inspect_python(source, limit, digest) == expected, name
    print(f"PASS: {len(CASES)} draft track freeze cases across JavaScript and Python")
