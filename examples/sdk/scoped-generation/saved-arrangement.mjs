// SPDX-License-Identifier: MIT
// One host-owned selection session per namespace. No executable handles are persisted.
import assert from "node:assert/strict";
import {createHash} from "node:crypto";
import {ByteSequence} from "../../../sdk/typescript/dist/index.js";
import {SqliteEfficientCheckpointStorage} from "../../../sdk/typescript/storage/sqlite.mjs";
import {ReviewHost} from "./staged-review.mjs";

const limit = 4 * 1024 * 1024;
const schema = "staged-session/1";
const digest = bytes => createHash("sha256").update(bytes).digest("hex");
const operation = revision => schema + "/" + revision;

function decode(text) {
  assert(typeof text === "string" && text.length <= 349528);
  const bytes = Buffer.from(text, "base64");
  assert(bytes.length <= 262144 && bytes.toString("base64") === text);
  return bytes;
}

function snapshot(host) {
  const {source,revision} = host.snapshot();
  return {revision, sha256:digest(source), score:source.toString("base64")};
}

function review(host, data, name) {
  assert(Object.hasOwn(data.selections,name), "unknown selection");
  return host.review(data.context,data.selections[name],data.records,data.context.use);
}

function advance(host, data, action, choice) {
  let selected;
  if (action === "apply") {
    const handle = review(host,data,choice);
    selected = handle.selected;
    host.apply(handle);
  } else {
    assert.equal(action,"undo");
    assert.equal(choice,undefined);
    host.undo();
  }
  const {revision,sha256} = snapshot(host);
  return action === "apply" ? {action,choice,selected,revision,sha256} : {action,revision,sha256};
}

function recover(data, use) {
  assert.equal(data.schema,schema);
  assert.equal(data.context.use,use,"wrong use");
  const original = decode(data.original);
  assert.equal(digest(original),data.context.sha256,"wrong source");
  const host = new ReviewHost(original,data.context.revision);
  assert(data.history.length <= 2);
  for (const [index,event] of data.history.entries()) {
    assert.equal(event.action,index === 0 ? "apply" : "undo");
    assert.deepEqual(advance(host,data,event.action,event.choice),event,"inconsistent history");
  }
  assert.deepEqual(snapshot(host),data.current,"inconsistent saved score");
  return host;
}

export class SavedArrangement {
  #store;
  #key;
  constructor(path, project) {
    assert(typeof project === "string" && project.length > 0);
    this.#key = schema + "/" + project;
    this.#store = new SqliteEfficientCheckpointStorage(path,limit);
  }
  close() { this.#store.close(); }

  async #save(data, previous) {
    const next = String(data.history.length+1);
    const bytes = ByteSequence.capture(Buffer.from(JSON.stringify(data)),limit);
    const result = await this.#store.replace(this.#key,previous,bytes,operation(next));
    assert(result.state === "saved" && result.revision === next,"concurrent update");
    return this.#summary(data,next);
  }

  #summary(data,version) {
    return {version,...data.current, history:data.history, selections:data.selections};
  }

  async #load(use) {
    const row = await this.#store.read(this.#key);
    assert(row,"unknown session");
    const {revision,bytes} = row;
    assert(["1","2","3"].includes(revision));
    const prior = revision === "1" ? undefined : String(Number(revision)-1);
    const receipt = await this.#store.readSaveReceipt(this.#key,prior,bytes,operation(revision));
    assert.equal(receipt?.revision,revision,"missing or inconsistent receipt");
    const data = JSON.parse(Buffer.from(bytes.copyBytes()));
    assert.equal(String(data.history.length+1),revision);
    return {data,version:revision,host:recover(data,use)};
  }

  async saveCandidates(source, context, selections, records) {
    const names = Object.keys(selections);
    assert(names.length > 0 && names.length <= 16);
    const retained = Object.create(null);
    for (const ids of Object.values(selections)) {
      for (const id of Object.values(ids)) {
        const raw = records[id];
        assert(typeof raw === "string" && Buffer.byteLength(raw) <= 262144 && digest(raw) === id,
          "missing or damaged candidate");
        retained[id] = raw;
      }
    }
    const host = new ReviewHost(source,context.revision);
    const current = snapshot(host);
    const data = structuredClone({schema,original:current.score,current,context,selections,records:retained,history:[]});
    recover(data,context.use);
    assert(!await this.#store.read(this.#key),"session already exists");
    return this.#save(data,undefined);
  }

  async open(use) {
    const {data,version} = await this.#load(use);
    return this.#summary(data,version);
  }

  async candidate(use, name, stage) {
    const {data} = await this.#load(use);
    assert(Object.hasOwn(data.selections,name), "unknown selection");
    const ids = data.selections[name];
    assert(Object.hasOwn(ids,stage), "unknown stage");
    const id = ids[stage], raw = data.records[id];
    assert.equal(digest(raw),id);
    return {id,...JSON.parse(raw)};
  }

  async compare(use, left, right) {
    const {host,data,version} = await this.#load(use);
    assert.equal(version,"1","selection is closed");
    const a = review(host,data,left), b = review(host,data,right);
    return {version,left:a.resultSha256,right:b.resultSha256,...host.compare(a,b)};
  }

  async apply(use, expectedVersion, name, expectedDigest) {
    const {host,data,version} = await this.#load(use);
    assert(version === "1" && version === expectedVersion,"stale selection");
    const event = advance(host,data,"apply",name);
    assert.equal(event.sha256,expectedDigest,"reviewed result changed");
    data.history.push(event);
    data.current = snapshot(host);
    return this.#save(data,version);
  }

  async undo(use, expectedVersion) {
    const {host,data,version} = await this.#load(use);
    assert(version === "2" && version === expectedVersion,"stale undo");
    data.history.push(advance(host,data,"undo"));
    data.current = snapshot(host);
    return this.#save(data,version);
  }
}
