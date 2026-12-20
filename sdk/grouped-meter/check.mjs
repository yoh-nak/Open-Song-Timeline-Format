// SPDX-License-Identifier: MIT
import assert from "node:assert/strict";
import {readFileSync} from "node:fs";
import {groupSpans} from "./grouped-meter.mjs";

const cases = JSON.parse(readFileSync(new URL("./cases.json", import.meta.url)));
for (const [args, expected] of cases.valid) assert.deepEqual(groupSpans(...args), expected);
for (const args of cases.invalid) assert.throws(() => groupSpans(...args), RangeError);
console.log("JavaScript grouped meter OK");
