// SPDX-License-Identifier: MIT
// One host-owned selection session per namespace. No executable handles are persisted.
import {isDeepStrictEqual} from "node:util";
import assert from "node:assert/strict";
import {createHash} from "node:crypto";
import {ByteSequence} from "../../../sdk/typescript/dist/index.js";
import {SqliteEfficientCheckpointStorage} from "../../../sdk/typescript/storage/sqlite.mjs";
import {parseJson} from "../../../sdk/typescript/dist/json.js";
import {ReviewHost, selectionOrigins} from "./staged-review.mjs";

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

const extended = "staged-session/2";
const maxEvents = 128;

function captureRound(context, selections, records) {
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
  return structuredClone({context,selections,records:retained});
}

// Rebuild the active path from the immutable base. Redo restores a verified
// snapshot, never a fresh provider call. New commits cut only the redo path.
function advance(state, action, choice) {
  const {data,path} = state;
  const event = {action};
  if (action === "stage") {
    const round = data.rounds[state.round++];
    assert(round && round.context.use === data.context.use, "wrong use");
    assert(round.context.revision === state.current.revision &&
      round.context.sha256 === state.current.sha256, "stale generation base");
    state.pending = true;
    event.round = state.round;
  } else {
    if (action === "apply") {
      assert(state.pending,"stale selection");
      const host = new ReviewHost(decode(state.current.score),state.current.revision);
      const handle = review(host,state.round ? data.rounds[state.round-1] : data,choice);
      host.apply(handle);
      path.splice(++state.cursor,Infinity,snapshot(host));
      Object.assign(event,{choice,selected:handle.selected});
      if (state.round) event.round = state.round;
    } else if (action === "undo") {
      assert(state.cursor > 0,"stale undo");
      state.cursor--;
    } else {
      assert.equal(action,"redo");
      assert(state.cursor+1 < path.length,"stale redo");
      state.cursor++;
    }
    state.pending = false;
    state.current = {...path[state.cursor], revision:state.current.revision+":"+ ++state.sequence};
  }
  return {...event,revision:state.current.revision,sha256:state.current.sha256};
}

function recover(data, use) {
  assert(data.schema === schema || data.schema === extended);
  assert.equal(data.context.use,use,"wrong use");
  const original = decode(data.original);
  assert.equal(digest(original),data.context.sha256,"wrong source");
  const current = snapshot(new ReviewHost(original,data.context.revision));
  const state = {data,current,path:[current],cursor:0,round:0,sequence:0,pending:true};
  assert(data.history.length <= maxEvents);
  if (data.schema === schema) {
    assert(!data.rounds && data.history.length <= 2);
    assert(data.history.every((e,i) => e.action === (i ? "undo" : "apply")));
  }
  for (const event of data.history) {
    assert.deepEqual(advance(state,event.action,event.choice),event,"inconsistent history");
  }
  assert.equal(state.round,data.rounds?.length ?? 0);
  assert.deepEqual(state.current,data.current,"inconsistent saved score");
  return state;
}

function roundAt(data, round = data.rounds?.length ?? 0) {
  const index = Number(round);
  assert(Number.isSafeInteger(index) && index >= 0 && index <= (data.rounds?.length ?? 0),"unknown round");
  return index ? data.rounds[index-1] : data;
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
    assert(data.history.length <= maxEvents,"history limit");
    const next = String(data.history.length+1);
    const bytes = ByteSequence.capture(Buffer.from(JSON.stringify(data)),limit);
    const result = await this.#store.replace(this.#key,previous,bytes,operation(next));
    assert(result.state === "saved" && result.revision === next,"concurrent update");
    return this.#summary(data,next);
  }

  #summary(data,version) {
    return {version,...data.current, history:data.history, selections:roundAt(data).selections};
  }

  async #load(use) {
    const row = await this.#store.read(this.#key);
    assert(row,"unknown session");
    const {revision,bytes} = row;
    assert(Number(revision) >= 1 && Number(revision) <= maxEvents+1);
    const prior = revision === "1" ? undefined : String(Number(revision)-1);
    const receipt = await this.#store.readSaveReceipt(this.#key,prior,bytes,operation(revision));
    assert.equal(receipt?.revision,revision,"missing or inconsistent receipt");
    const data = JSON.parse(Buffer.from(bytes.copyBytes()));
    assert.equal(String(data.history.length+1),revision);
    return {data,version:revision,state:recover(data,use)};
  }

  async saveCandidates(source, context, selections, records) {
    const round = captureRound(context,selections,records);
    const host = new ReviewHost(source,context.revision);
    const current = snapshot(host);
    const data = {schema,original:current.score,current,...round,history:[]};
    recover(data,context.use);
    assert(!await this.#store.read(this.#key),"session already exists");
    return this.#save(data,undefined);
  }

  async open(use) {
    const {data,version} = await this.#load(use);
    return this.#summary(data,version);
  }

  async origins(use, name, round) {
    const {data,version} = await this.#load(use);
    const index = round === undefined ? data.rounds?.length ?? 0 : round;
    assert((typeof index === "string" && /^(0|[1-9][0-9]*)$/.test(index)) ||
      (Number.isSafeInteger(index) && index >= 0),"invalid round");
    const {context,selections,records} = roundAt(data,index);
    assert.equal(context.use,use,"wrong use");
    assert(Object.hasOwn(selections,name),"unknown selection");
    return {version,round:Number(index),name,revision:context.revision,sha256:context.sha256,
      use,stages:selectionOrigins(records,selections[name],context)};
  }

  async candidate(use, name, stage, round) {
    const data = roundAt((await this.#load(use)).data,round);
    assert(Object.hasOwn(data.selections,name), "unknown selection");
    const ids = data.selections[name];
    assert(Object.hasOwn(ids,stage), "unknown stage");
    const id = ids[stage], raw = data.records[id];
    assert.equal(digest(raw),id);
    return {id,...JSON.parse(raw)};
  }

  async stage(use, expectedVersion, context, selections, records) {
    const round = captureRound(context,selections,records);
    const {state,version,data} = await this.#load(use);
    assert.equal(version,expectedVersion,"stale checkpoint");
    data.schema = extended;
    (data.rounds ??= []).push(round);
    data.history.push(advance(state,"stage"));
    return this.#save(data,version);
  }

  async stagePart(use, expectedVersion, name, role, id, raw) {
    const {state,version,data} = await this.#load(use);
    assert.equal(version,expectedVersion,"stale checkpoint");
    assert(state.pending,"selection is closed");
    const {context,selections,records} = roundAt(data);
    assert(Object.hasOwn(selections,name),"unknown selection");
    const original = selections[name];
    assert(["melody","bass","rhythm"].includes(role) && context.parts.includes(role) &&
      Object.hasOwn(original,role),"unknown part");
    assert(typeof raw === "string" && Buffer.byteLength(raw) <= 262144 && digest(raw) === id,
      "damaged replacement");
    assert.notEqual(id,original[role],"unchanged candidate");
    const record = parseJson(Buffer.from(raw),"round-trip");
    assert.deepEqual(Object.keys(record).sort(),["payload","request"]);
    const {stage,parents,context:base,provider} = record.request.input;
    assert.equal(stage,role,"wrong part");
    assert.deepEqual(parents,{structure:original.structure,harmony:original.harmony},"stale parents");
    assert.deepEqual(base,context,"stale context");
    if (Object.hasOwn(provider,"allowedUses")) {
      assert(Array.isArray(provider.allowedUses) && provider.allowedUses.includes(use),"use denied");
    }
    // Reuse stored bytes. Only the selected combination is replayed on apply.
    const round = captureRound(context,{original,variation:{...original,[role]:id}}, {...records,[id]:raw});
    data.schema = extended;
    (data.rounds ??= []).push(round);
    data.history.push(advance(state,"stage"));
    return this.#save(data,version);
  }

  async choices(use) {
    const {state,version,data} = await this.#load(use);
    const active = roundAt(data);
    const rounds = [data,...(data.rounds ?? [])].map(({context,selections},round) => ({
      round, selections, revision:context.revision, sha256:context.sha256,
      compatible:state.pending && isDeepStrictEqual(context,active.context)
    }));
    return {version,pending:state.pending,rounds};
  }

  async recall(use, expectedVersion, currentName, priorRound, priorName) {
    const {state,version,data} = await this.#load(use);
    assert.equal(version,expectedVersion,"stale checkpoint");
    assert(state.pending,"selection is closed");
    assert((typeof priorRound === "string" && /^(0|[1-9][0-9]*)$/.test(priorRound)) ||
      (Number.isSafeInteger(priorRound) && priorRound >= 0),"invalid round");
    assert(Number(priorRound) < state.round,"expected an earlier round");
    const active = roundAt(data);
    const prior = roundAt(data,priorRound);
    assert(isDeepStrictEqual(active.context,prior.context),"incompatible generation context");
    assert(Object.hasOwn(active.selections,currentName) &&
      Object.hasOwn(prior.selections,priorName),"unknown selection");
    const current = active.selections[currentName], recalled = prior.selections[priorName];
    assert(!isDeepStrictEqual(current,recalled),"identical choices");
    // Verify each record in its own round before sharing content-addressed bytes.
    const a = captureRound(active.context,{current},active.records);
    const b = captureRound(prior.context,{recalled},prior.records);
    const round = captureRound(active.context,{current,recalled},{...a.records,...b.records});
    data.schema = extended;
    data.rounds.push(round);
    data.history.push(advance(state,"stage"));
    return this.#save(data,version);
  }

  async compare(use, left, right) {
    const {state,data,version} = await this.#load(use);
    assert(state.pending,"selection is closed");
    const host = new ReviewHost(decode(state.current.score),state.current.revision);
    const round = roundAt(data);
    const a = review(host,round,left), b = review(host,round,right);
    return {version,left:a.resultSha256,right:b.resultSha256,...host.compare(a,b)};
  }

  async apply(use, expectedVersion, name, expectedDigest) {
    const {state,data,version} = await this.#load(use);
    assert(state.pending && version === expectedVersion,"stale selection");
    const event = advance(state,"apply",name);
    assert.equal(event.sha256,expectedDigest,"reviewed result changed");
    data.history.push(event);
    data.current = state.current;
    return this.#save(data,version);
  }

  async #move(use, expectedVersion, action) {
    const {state,data,version} = await this.#load(use);
    assert.equal(version,expectedVersion,"stale "+action);
    if (action === "redo") {
      data.schema = extended;
      data.rounds ??= [];
    }
    data.history.push(advance(state,action));
    data.current = state.current;
    return this.#save(data,version);
  }

  undo(use, expectedVersion) { return this.#move(use,expectedVersion,"undo"); }
  redo(use, expectedVersion) { return this.#move(use,expectedVersion,"redo"); }
}
