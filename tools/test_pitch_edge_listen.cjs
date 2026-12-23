// SPDX-License-Identifier: MIT
// Simulated end events, not browser playback or listener evidence.
"use strict";
const assert = require("node:assert/strict");
const fs = require("node:fs");
const vm = require("node:vm");
const template = fs.readFileSync(__dirname + "/pitch_edge_listen.html", "utf8");
const script = template.split("<script>")[1].split("</script>")[0];
const file = fs.readFileSync(process.argv[2], "utf8");
const state = JSON.parse(file.split("const data = ")[1].split(";")[0]);
const fields = new Map();
class Element {
  setAttribute(k, v) { this[k] = v; }
  click() { if (!this.disabled && !this.hidden) this.onclick?.(); }
}
const get = selector => {
  if (!fields.has(selector)) fields.set(selector, new Element());
  return fields.get(selector);
};
const choices = Array.from({length: 4}, () => new Element());
let audio, saved;
class Audio {
  constructor(url) {
    assert(url.startsWith("data:audio/wav;base64,UklGR"));
    audio = this;
  }
  play() { return Promise.resolve(); }
  pause() {}
  finish() { this.ended = true; this.onended(); }
}
get("input").value = 25;
vm.runInNewContext(script.replace("@STATE@", () => JSON.stringify(state)), {
  document: {querySelector:get, querySelectorAll:() => choices, createElement:() => new Element()},
  Audio, Blob, URL: {createObjectURL(blob) { saved = blob; return "test"; }}, setTimeout() {}
});
get("#save").onclick();
assert(!saved);
get("#A").click();
const paused = audio;
get("#B").click();
paused.finish();
audio.finish();
assert(choices.every(button => button.disabled));
get("input").value = 0;
get("#A").click();
audio.finish();
assert(choices.every(button => button.disabled));
get("input").value = 25;
for (let i = 0; i < state.trials.length; ++i) {
  assert(get("#next").disabled);
  for (const side of ["#A", "#B"]) {
    get(side).click();
    audio.finish();
  }
  choices[3].click();
  assert.equal(get("progress").max, state.trials.length);
  assert.equal(get("progress").value, i+1);
  if (i+1 < state.trials.length) get("#next").click();
}
get("#prev").click();
assert.equal(choices[3]["aria-pressed"], "true");
get("#next").click();
get("#save").click();
assert(saved);
saved.text().then(raw => {
  assert.deepEqual(JSON.parse(raw).answers, Array(state.trials.length).fill("unsure"));
  process.stdout.write(raw);
});
