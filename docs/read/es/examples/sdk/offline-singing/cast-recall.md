# offline-cast-worker/1 · OSTFP recall

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/cast-recall.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/cast-recall.md) [![Español](../../../../../images/nav/lang-es.svg)](cast-recall.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/cast-recall.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/cast-recall.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [Protocol](cast-worker.md) · [Worker](../../../../../../examples/sdk/offline-singing/cast_worker.py) · [Writer](../../../../../../examples/sdk/phoneme-window/cast_fallback.py) · [Reader](../../../../../../examples/sdk/phoneme-window/read_cast.mjs) · [Fixture](../../../../../../examples/sdk/offline-singing/check_cast_recall.py) · [Host](../../../../../../examples/sdk/offline-singing/check_cast_recall.mjs) · [Receiver](../../../../../../examples/sdk/offline-singing/cast_receiver.mjs) · [CLAP](../../../../../../examples/sdk/offline-singing/clap/host.cpp) · [Build](clap/README.md)

Machine-assisted translations · 機械翻訳支援あり · Traducción asistida · 机器辅助翻译

~~~powershell
# From repository root, with Node and the built TypeScript SDK (sdk/typescript/dist/index.js)
python -I -B -X utf8 examples/sdk/offline-singing/check_cast_recall.py
python -I -B -X utf8 examples/sdk/offline-singing/check_cast_recall.py --profiled-state
# Optional, after building the current host and player from clap/README.md
python -I -B -X utf8 examples/sdk/offline-singing/check_cast_recall.py build/singing-clap-demo
python -I -B -X utf8 examples/sdk/offline-singing/check_cast_recall.py --profiled-state build/singing-clap-demo
# In a host, pass a locally approved file and its independently retained digest
python -I -B -X utf8 examples/sdk/offline-singing/cast_worker.py --fallback $project $approvedSha256
python -I -B -X utf8 examples/sdk/offline-singing/cast_worker.py --fallback $project $approvedSha256 --hybrid --reuse-hybrid
~~~

| --fallback · mixed.ostf · 48 kHz | voice.lead | voice.lower |
|---|---|---|
| Both available | full | full |
| Bank absent | stored | stored |
| Same bank restored in warm session | reused | reused |
| New session, bank absent | stored | stored |
| Bank installed in new session | full | full |
| Present bank with different SHA-256 | error | error |

| --fallback + --hybrid · [35000,44600) | voice.lead | voice.lower | render calls |
|---|---|---|---:|
| extended | full | stored | 1 |
| alto | stored | full | 1 |
| — | stored | stored | 0 |

`receiveCast(request, reply, voiceOrder, approved?, held?) → Map<string, Buffer>`

`joinCast(windows, voiceOrder, start, frames, approved?) → Map<string, Buffer>`

`prepareCast(windows, voiceOrder, start, frames, approved, host) → Promise<Map<string, Buffer>>`

~~~js
// Host-owned generation and serial worker. Commit on the control thread.
const generation = session.generation;
const host = {
  isCurrent: () => session.generation === generation,
  nextTicket: () => session.reserveTicket(),
  exchange: request => session.sendAndWait(request)
};
const next = await prepareCast(windows, voiceOrder, start, frames, approved, host);
if (host.isCurrent()) session.replaceGroup(next);
~~~

~~~js
// Retain requests and the approved OSTFP digest independently of worker replies.
const packets = joinCast([{request: left, reply: a}, {request: right, reply: b}],
                         ["voice.lead", "voice.lower"], 21000, 231480, approved);
~~~

~~~text
48 kHz              [21000,87001)    [87001,252480)
--fallback          stored/stored    stored/stored     ✓
--hybrid            local/stored     local/stored      ✓
joinCast            local/stored     local/local       ×
prepareCast         local/stored     local/local       → [21000,252480) local/local

Windows x64 CLAP 0.2.0 · 44.1/48/96 kHz · float32
stored/stored vs local/local    2,263,368 / 2,263,368 =
local/stored  vs local/local    2,263,368 / 2,263,368 =
~~~

| CLAP 0.2.0 · 48 kHz | Start | Frames per voice | Voices |
|---|---:|---:|---:|
| Hybrid | 21000 | 231480 | 2 |
| Seek | 35000 | 9600 | 2 |
| Region | 35000 | 9600 | 2 |
| Recovery rejected | 35000 | 9600 | 2 |
| Recovery accepted | 21000 | 231480 | 2 |

| --reuse-hybrid · 48 kHz · 9600 frames | Start | voice.lead | voice.lower | render calls |
|---|---:|---|---|---:|
| 1 | 35000 | full | stored | 1 |
| 2 | 65000 | reused | stored | 0 |
| 3 | 21000 | reused | stored | 0 |
| 4 | 35000 | stored | full | 1 |
| 5 | 65000 | stored | reused | 0 |
| 6 | 35000 | stored | stored | 0 |
| 7 | 35000 | stored | full | 1 |

[Benchmark](../../../../../../examples/sdk/offline-singing/bench_cast_seek.py) · Windows x64 · 48 kHz · mixed.ostf · 2 × 9600 frames

~~~powershell
python -I -B -X utf8 examples/sdk/offline-singing/bench_cast_seek.py
~~~

| JSONL round trip · ms | First | 35000 | 65000 | 21000 | 90000 | 170000 | 242880 | 35000 | Median after first | Reader launches |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Before | 5583.52 | 1958.47 | 2673.45 | 2138.02 | 2432.43 | 2121.94 | 1991.74 | 1786.17 | 2121.94 | 8 |
| Cached | 4930.64 | 1077.41 | 1040.06 | 1011.82 | 905.03 | 970.85 | 1393.20 | 948.85 | 1011.82 | 1 |

[prepareTransportCast](../../../../../../examples/sdk/offline-singing/cast_receiver.mjs) · [sourceWindow](clap/group.md) · [check_cast_recall.mjs](../../../../../../examples/sdk/offline-singing/check_cast_recall.mjs)

`prepareTransportCast(windows, voiceOrder, rateHz, first, count, approved, host) → Promise<Map<string, Buffer>>`

~~~js
// Use the same generation guard and serial worker as prepareCast.
// Each window includes first and count on the DAW clock, request and reply.
const ready = await prepareTransportCast(parts, voiceOrder, 96000, 207002, 10000, approved, host);
if (host.isCurrent()) session.replaceGroup(ready);
~~~

| Host Hz | Host frames | 48 kHz retry interval | Stable / recovery requests (extra) |
|---:|---:|---|---:|
| 44100 | 4594 | [103501,108502) | 0 / 1 |
| 48000 | 5000 | [103501,108501) | 0 / 1 |
| 96000 | 10000 | [103501,108502) | 0 / 1 |

~~~js
// Optional bank-loss policy on a control worker with a pinned OSTFP.
const replacement = await prepareTransportCast(windows, voiceOrder, rateHz, first, count,
                                                approved, {...host, retryOnBankLoss:true});
if (host.isCurrent()) session.replaceGroup(replacement);
~~~

~~~text
257 host frames      remaining host frames       full interval retry
local / local        local / stored              local / stored
~~~

[GroupHandoff](../../../../../../examples/sdk/offline-singing/clap/group_handoff.hpp) · [cancel()](clap/group.md) · [host.cpp](../../../../../../examples/sdk/offline-singing/clap/host.cpp) · [check_cast_recall.mjs](../../../../../../examples/sdk/offline-singing/check_cast_recall.mjs) · [Build](clap/README.md)

~~~text
--recall-rate · 48 kHz source frames
103501                    105501        105981
prior   extended / extended   |-- 480 --| extended / alto
live    extended / alto       |-- 480 --| extended / alto
late    original pair         |------------------------→
cancel  original pair         |------------------------→
~~~

[assessCastRecall](../../../../../../examples/sdk/offline-singing/play_stored_cast.mjs) · [check_stored_state.mjs](../../../../../../examples/sdk/offline-singing/check_stored_state.mjs) · Windows x64 · Node 24.19.0 · CPython 3.12.14

~~~js
import {assessCastRecall} from "./play_stored_cast.mjs";
function inspect(stateBytes, stateSha256, scoreBytes, hello, ostfpPath, approvedSha256) {
  const check = assessCastRecall(stateBytes, stateSha256, scoreBytes, hello, ostfpPath, approvedSha256);
  if (check.automaticFallback) return check.handle.saved();
  return check;
}
~~~

| worker / 音源 / motor / 引擎 | OSTFP | resources.ready | playback.ready | automaticFallback |
|---|---|---|---|---|
| available | verified | ✓ | ✓ | — |
| missing-bank | verified | — | ✓ | ✓ |
| voicebank.version | verified | — | ✓ | — |
| unregistered | verified | — | ✓ | — |
| no-worker | verified | — | ✓ | — |
| available | rejected | ✓ | — | — |
| missing-bank | mix only | — | — | — |

[createCastRecovery](../../../../../../examples/sdk/offline-singing/play_stored_cast.mjs) · [check_stored_state.mjs](../../../../../../examples/sdk/offline-singing/check_stored_state.mjs)

~~~js
import {createCastRecovery} from "./play_stored_cast.mjs";
async function resume(bytes, pin, score, handle, approved, hello, exchange) {
  const session = createCastRecovery(bytes, pin, score, handle, approved);
  const pending = session.recover(hello, 1, exchange);
  const first = session.read(48000, 103501, 257);
  await pending;
  const next = session.read(48000, 103758, 257);
  return {session, first, next};
}
~~~

~~~text
48 kHz     103501             103758             104015
lower      [stored · 257      )[local · 257       )
lead       [stored · 257      )[local · 257       )
           └────────────── 514 frames ───────────┘
~~~

[recover(hello, ticket, exchange, {startupTimeoutMs, timeoutMs, retry})](../../../../../../examples/sdk/offline-singing/play_stored_cast.mjs) → Promise&lt;boolean&gt; · [check_stored_state.mjs](../../../../../../examples/sdk/offline-singing/check_stored_state.mjs)

~~~js
function reconnect(session, primary, spare, ticket, timeoutMs, spareMs = timeoutMs) {
  return session.recover(primary.hello, ticket,
    (request, signal) => primary.send(request, signal), {
      timeoutMs,
      retry: {
        hello: spare.hello, ticket: ticket + 1, timeoutMs: spareMs,
        exchange: (request, signal) => spare.send(request, signal)
      }
    });
}
~~~

~~~text
ticket 8   [exchange ── timeout] → abort
ticket 9                          [exchange ── verify] → local
PCM        [────────────── stored ────────────────────)[local …)
~~~

[checkDualRecovery](../../../../../../examples/sdk/offline-singing/check_stored_state.mjs) · [createCastRecovery](../../../../../../examples/sdk/offline-singing/play_stored_cast.mjs)

~~~js
function startRecovery(session, primary, spare, ticket) {
  return session.recover(signal => primary.open(signal), ticket,
    (request, signal) => primary.send(request, signal), {
      startupTimeoutMs: 30000, timeoutMs: 90000,
      retry: {
        hello: signal => spare.open(signal), ticket: ticket + 1,
        startupTimeoutMs: 30000, timeoutMs: 90000,
        exchange: (request, signal) => spare.send(request, signal)
      }
    });
}
~~~

~~~text
primary   open ── no hello ── abort (25 ms)
spare                         open ── hello ── verify ── send ── accept
PCM       [──────────────────────── stored ─────────────────────)[local …)
~~~

[createRecoveryRunner](../../../../../../examples/sdk/offline-singing/clap/paired_worker.mjs) · [checkDualRecovery](../../../../../../examples/sdk/offline-singing/check_stored_state.mjs)

~~~js
import {createRecoveryRunner} from "./clap/paired_worker.mjs";
import {spawn} from "node:child_process";

function bindHost(session, primary, spare) {
  const runner = createRecoveryRunner(session, 5000);
  const launch = ({program, args}) => () => spawn(program, args, {
    windowsHide: true, stdio: ["pipe", "pipe", "pipe"]
  });
  return ticket => runner.run(ticket, launch(primary), {
    startupTimeoutMs: 30000, timeoutMs: 90000,
    retry: {ticket: ticket + 1, launch: launch(spare),
            startupTimeoutMs: 30000, timeoutMs: 90000}
  });
}
~~~

~~~text
stored -> hello -> request -> ticket -> clean exit -> validate -> local
             timeout -> close all pipes + child -> spare hello
child closing | queued 40,41 expire | 42..73 cancelled | 74 waits | child closes -> 74 starts
~~~

[createCastRecovery](../../../../../../examples/sdk/offline-singing/play_stored_cast.mjs) · [checkDualRecovery](../../../../../../examples/sdk/offline-singing/check_stored_state.mjs)

~~~js
async function recoverAndReport(runner, ticket, launch, report) {
  try {
    return await runner.run(ticket, launch);
  } catch (error) {
    if (error.recovery) report(error.recovery);
    throw error;
  }
}
~~~

~~~json
{"phase":"response","ticket":80,"active":"stored","voices":[{"voiceId":"voice.lower","route":"alto","status":"binding-mismatch","fields":["voicebank.sha256"]}]}
~~~

[prepareArchiveRecast](../../../../../../examples/sdk/offline-singing/cast_receiver.mjs) · [createCastRecovery](../../../../../../examples/sdk/offline-singing/play_stored_cast.mjs) · [createRecoveryRunner](../../../../../../examples/sdk/offline-singing/clap/paired_worker.mjs) · [checkDualRecovery](../../../../../../examples/sdk/offline-singing/check_stored_state.mjs)

~~~js
async function auditionReplacement(session, runner, launch, savedCast, selection, ticket, first) {
  const voiceId = "voice.lower";
  const current = savedCast.voices[voiceId];
  const change = {voiceId, current, selection}; // selection = {route, binding}
  if (!await runner.run(ticket, launch, {change})) return null;
  return {change: session.activeChange(), window: session.read(48000, first, 257)};
}
// session.useStored() restores the approved archive at the host's next read.
~~~

~~~text
offline-cast-state/2     original      host selection      useStored()
voice.lower              alto       -> extended         -> alto
voice.lead               extended   -> extended         -> extended
48 kHz                   [103501, 103758) × 2 voices
~~~

[Reviewed recast](../../../../../../examples/sdk/offline-singing/check_review_archive.mjs) · [Recovery session](../../../../../../examples/sdk/offline-singing/play_stored_cast.mjs)

~~~js
// offline-cast-state/4 or /5 with languagePolicies
function auditionReviewed(runner, launch, spare, saved, selection, ipaByLanguage, ticket) {
  const voiceId = "voice.lower";
  const change = {voiceId, current: saved.cast.voices[voiceId], selection,
    policy: {singerBinding: selection.binding, ipaByLanguage}};
  return runner.run(ticket, launch, {
    change, renderTicket: ticket + 1, timeoutMs: 90000,
    retry: {ticket: ticket + 2, renderTicket: ticket + 3, launch: spare}
  });
}
~~~

~~~text
18 preflight -> timeout -> 20 fresh preflight -> 21 local render -> verify both stems
19 reserved               lead boundary 102000 -> 103500 at 48 kHz
                           /5 pitch edits: lead -32 cents, lower -20 cents
~~~

~~~powershell
node examples/sdk/offline-singing/check_review_archive.mjs (Get-Command python).Source --recast-only
node examples/sdk/offline-singing/check_review_archive.mjs (Get-Command python).Source --recast-only --pitch
~~~

[exportRecast](../../../../../../examples/sdk/offline-singing/play_stored_cast.mjs) · [bake_preview.mjs](../../../../../../examples/sdk/offline-singing/bake_preview.mjs) · [restore_cast.mjs](../../../../../../examples/sdk/offline-singing/restore_cast.mjs)

~~~js
import {writeFileSync} from "node:fs";
import {execFileSync} from "node:child_process";

// Working directory: examples/sdk/offline-singing. Use new paths.
function saveReplacement(session, python, score, json, project, options) {
  const {bytes, sha256} = session.exportRecast();
  writeFileSync(json, bytes, {flag:"wx"});
  const projectSha256 = execFileSync(process.execPath,
    ["bake_preview.mjs", python, score, json, sha256, project, ...options],
    {encoding:"utf8", windowsHide:true}).trim();
  return {stateSha256:sha256, projectSha256};
}
~~~

~~~text
accepted recast -> exportRecast() -> new .json + stateSha256
new .json + .ostf + local resources -> bake_preview.mjs -> new .ostfp + projectSha256
restore_cast.mjs --stored PROJECT JSON STATE_SHA OUT PROJECT_SHA
restore_cast.mjs PYTHON SCORE JSON STATE_SHA OUT [worker options]
~~~

[createCastRecovery](../../../../../../examples/sdk/offline-singing/play_stored_cast.mjs) · [createRecoveryRunner](../../../../../../examples/sdk/offline-singing/clap/paired_worker.mjs) · [Bank removal and return](../../../../../../examples/sdk/offline-singing/check_review_archive.mjs)

~~~js
import {openStoredCast, createCastRecovery} from "./play_stored_cast.mjs";
import {createRecoveryRunner} from "./clap/paired_worker.mjs";

// Use the replacement state and its own independently approved project.
function openRecipient(bytes, pin, score, project, approved) {
  const audio = openStoredCast(bytes, pin, project, approved);
  const session = createCastRecovery(bytes, pin, score, audio, approved);
  const runner = createRecoveryRunner(session);
  return {
    read: session.read,
    refresh: (ticket, launch) => runner.run(ticket, launch, {onMissingBank:"stored"})
  };
}
~~~

~~~text
--recast-bank-only                  /4       /5 (--pitch)
second bank absent -> restored      stored -> local    × 2
48 kHz source                       2 × 5000 frames
44.1 / 96 kHz host                  2 adjacent 257-frame reads per rate
~~~

~~~powershell
node examples/sdk/offline-singing/check_review_archive.mjs (Get-Command python).Source --recast-bank-only
node examples/sdk/offline-singing/check_review_archive.mjs (Get-Command python).Source --recast-bank-only --pitch
~~~

[Late bank loss](../../../../../../examples/sdk/offline-singing/check_review_archive.mjs) · [Worker](../../../../../../examples/sdk/offline-singing/cast_worker.py) · [Controlled interruption](../../../../../../examples/sdk/offline-singing/check_exit_worker.py)

~~~js
function refreshWithConfirmation(runner, ticket, launch, launchFresh) {
  return runner.run(ticket, launch, {
    onMissingBank: "stored", timeoutMs: 90000,
    retry: {ticket: ticket + 1, launch: launchFresh}
  });
}
~~~

~~~text
12  hello -> render -> file removed -> discard pending PCM and cache
13  fresh hello -> same missing voices and pins -> verified stored group
14  file restored -> new render -> compare both voices -> local
~~~

[Bank confirmation](../../../../../../examples/sdk/offline-singing/play_stored_cast.mjs) · [Two-bank fixture](../../../../../../examples/sdk/offline-singing/check_review_archive.mjs)

~~~js
async function checkBanks(runner, ticket, launch, launchFresh, showConflict) {
  try {
    return await refreshWithConfirmation(runner, ticket, launch, launchFresh);
  } catch (error) {
    if (error.code === "OSTF_BANK_CONFIRMATION_CONFLICT") {
      const {reported, observed} = error.confirmation;
      showConflict(reported, observed);
    }
    throw error;
  }
}
~~~

~~~text
missing at render     missing on spare       result
lower                 lead                   conflict
lead                  lower + lead           conflict
lower + lead          lower                  conflict
lead                  lower after rendering  conflict
lower + lead          lower + lead           stored
lower                 none                   local after verification
~~~

~~~powershell
node examples/sdk/offline-singing/check_review_archive.mjs (Get-Command python).Source --bank-conflict-only
node examples/sdk/offline-singing/check_review_archive.mjs (Get-Command python).Source --bank-conflict-only --pitch
~~~

[Shared voicebank](../../../../../../examples/sdk/offline-singing/check_cast_trio_recall.mjs) · [Route checks](../phoneme-window/cast.md)

~~~powershell
node examples/sdk/offline-singing/check_cast_trio_recall.mjs (Get-Command python).Source --shared-recovery-only
~~~

~~~text
/5 · 48 kHz · 6000 frames per voice
route absent      affected voices in saved order   source
alto              lead, lower                      stored
alto + mid        middle, lead, lower              stored
mid               middle                           stored
none              —                                local
~~~

~~~js
// In the host's catch block
if (error.code === "OSTF_INCOMPLETE_BANK_REPORT") {
  for (const {voiceId, route} of error.omitted) console.warn(error.ticket, voiceId, route);
}
~~~

[Shared singer reassignment](../../../../../../examples/sdk/offline-singing/check_cast_trio_recall.mjs) · [prepareArchiveRecast](../../../../../../examples/sdk/offline-singing/cast_receiver.mjs)

~~~js
// /4 and /5. inventoryFor returns the host's verified IPA table for a binding.
function moveVoice(runner, ticket, launch, saved, voiceId, selection, inventoryFor) {
  const current = saved.cast.voices[voiceId];
  const policyFor = ({binding}) => ({
    singerBinding: binding, ipaByLanguage: inventoryFor(binding)
  });
  const policies = saved.languagePolicies === null
    ? {languagePolicies: Object.fromEntries(saved.voiceOrder.map(id => [
        id, policyFor(id === voiceId ? selection : saved.cast.voices[id])
      ]))}
    : {policy: policyFor(selection)};
  const change = {voiceId, current, selection, ...policies};
  return runner.run(ticket, launch, {change, renderTicket: ticket + 1});
}
~~~

~~~text
voice     before       after        PCM at 48 kHz [34000, 40000)
middle    mid          mid          identical
lead      alto         alto         identical
lower     alto         mid          changed
~~~

~~~powershell
node examples/sdk/offline-singing/check_cast_trio_recall.mjs (Get-Command python).Source --shared-timing-recast-only
node examples/sdk/offline-singing/check_cast_trio_recall.mjs (Get-Command python).Source --shared-recast-only
~~~

[openRecoveryWorker](../../../../../../examples/sdk/offline-singing/clap/paired_worker.mjs) · [Engine calls](../../../../../../examples/sdk/offline-singing/check_cast_trio_recall.mjs) · [Cancellation](../../../../../../examples/sdk/offline-singing/check_paired_worker.mjs)

~~~js
import {openRecoveryWorker} from "./clap/paired_worker.mjs";

// Fresh recovery session. launch() returns a dedicated host-owned child
// with three pipes, --pin-profile --event-plan --preflight --state-reuse.
async function auditionOnOneWorker(session, launch, change) {
  const worker = await openRecoveryWorker(session, launch());
  try {
    if (!await worker.run(11)) return null;
    if (!await worker.run(12, {change, renderTicket:13})) return null;
    return session.exportRecast();
  } finally {
    await worker.close();
  }
}
~~~

~~~text
/4 and /5 · 48 kHz · 6000 frames per voice
ticket    action                          engine render calls
11        original local render           3   lead, middle, lower
12 / 13   review and move lower to mid    1   lower
14 / 15   useStored(), repeat same edit   0
~~~

[Persistent bank check](../../../../../../examples/sdk/offline-singing/clap/paired_worker.mjs) · [Cache](../../../../../../examples/sdk/offline-singing/cast_worker.py) · [Test](../../../../../../examples/sdk/offline-singing/check_cast_trio_recall.mjs)

~~~js
// Opt in on a request using the original saved assignment.
try {
  await worker.run(16, {keepOnBankMismatch: true});
} catch (error) {
  if (error.recovery) showBankIssues(error.recovery.voices);
  throw error;
}
// After independently restoring the pinned bytes, the host can explicitly
// use session.useStored() and audition the previous change with tickets 17/18.
~~~

~~~text
last accepted      lead: alto    middle: mid    lower: mid
request 16         lead: alto    middle: mid    lower: alto   -> mid rejected
retry 17/18        reused        rendered       rendered      -> 2 calls
~~~

[Preflight diagnostics](../../../../../../examples/sdk/offline-singing/play_stored_cast.mjs) · [Persistent worker](../../../../../../examples/sdk/offline-singing/clap/paired_worker.mjs) · [Three voices](../../../../../../examples/sdk/offline-singing/check_cast_trio_recall.mjs)

~~~js
async function reviewChange(worker, ticket, change, showIssue) {
  try {
    return await worker.run(ticket, {
      change, renderTicket: ticket + 1,
      keepOnBankMismatch: true, keepOnPronunciationBlock: true
    });
  } catch (error) {
    if (error.recovery?.phase === "preflight") {
      for (const row of error.recovery.voices) {
        showIssue(row, error.pronunciationIssues?.filter(d => d.voiceId === row.voiceId) ?? []);
      }
    }
    throw error;
  }
}
~~~

~~~text
ticket   preflight result                            engine render calls
19       mid digest mismatch: middle + lower         0
21       lower / ja / ɯ / unit.sa / lower.a          0
23,24    corrected policy, verified bank             2 (middle + lower)
25       middle en ɑ / lead es i / lower ja ɯ        0
27       lead es i / lower ja ɯ                      0
29,30    original policy, warm cache                 0
~~~

[retryCastNotation](../../../../../../examples/sdk/offline-singing/cast_receiver.mjs) · [check_cast_preflight.mjs](../../../../../../examples/sdk/offline-singing/check_cast_preflight.mjs)

~~~js
// Control thread, Node 24. Keep candidate.score for undo.
const revised = retryCastNotation(candidate, report, nextTicket, {
  sourceSha256: candidate.cast.sourceSha256,
  voiceId: "voice.lead", eventId: "s.lead", ipa: "s"
});
const checked = await exchange(revised);
const rows = receiveCastPreflight(revised, checked);
if (checked.supported) {
  const take = prepareReviewedCast(revised, checked, voiceOrder, nextTicket + 1, 21000, 18000);
  const packets = take.accept(await exchange(take.request));
}
~~~

~~~text
48 kHz      21000     24000                  36000   39000          60000
lead        [   s    )
lower                 [   ɯ  ·  120 BPM        |    60 BPM            )
PCM check   [                                        )
~~~

[retryCastSinger](../../../../../../examples/sdk/offline-singing/cast_receiver.mjs) · [check_cast_preflight.py](../../../../../../examples/sdk/offline-singing/check_cast_preflight.py)

~~~js
// After user selection in the host, on the control thread.
const job = retryCastSinger(fixed, refusal, hello, ticket, {
  sourceSha256: fixed.cast.sourceSha256,
  voiceId, current: fixed.cast.voices[voiceId],
  selection: {route, binding: hello.routes[route]},
  policy: {singerBinding: hello.routes[route], ipaByLanguage}
});
const report = await exchange(job);
const checks = receiveCastPreflight(job, report);
if (report.supported) {
  const take = prepareReviewedCast(job, report, voiceOrder, ticket + 1, 90000, 18000);
  const packets = take.accept(await exchange(take.request));
}
~~~

~~~text
44   unknown X-SAMPA       →  unmapped-token
45   manual IPA ɑ          →  unsupported-phoneme (limited)
46   host selects guest    →  fresh review
47   [90000,108000)        →  guest IPA = guest X-SAMPA A, lower unchanged
~~~

[retryCastSingers](../../../../../../examples/sdk/offline-singing/cast_receiver.mjs) · [check_cast_preflight.mjs](../../../../../../examples/sdk/offline-singing/check_cast_preflight.mjs)

~~~js
// Both edits use the single-voice change object shown above.
const job = retryCastSingers(candidate, refusal, hello, ticket, [leadEdit, lowerEdit]);
const report = await exchange(job);
const checks = receiveCastPreflight(job, report);
if (report.supported) {
  const take = prepareReviewedCast(job, report, voiceOrder, ticket + 1, 90000, 18000);
  const packets = take.accept(await exchange(take.request));
}
~~~

~~~text
                           lead                 lower
initial                    ɑ unsupported        en unsupported
sequential, first review   extended              en unsupported
sequential, final review   extended              guest
batch, one review          extended              guest
~~~

[bakeReviewedTake](../../../../../../examples/sdk/offline-singing/bake_preview.mjs) · [assessCastRecall](../../../../../../examples/sdk/offline-singing/play_stored_cast.mjs) · [check_cast_preflight.mjs](../../../../../../examples/sdk/offline-singing/check_cast_preflight.mjs)

~~~js
// Host-owned Python executable, options, output path and approvals.
const {score, state, project} = bakeReviewedTake(
  python, {request: take.request, reply}, voiceOrder,
  ["--bank", "guest", guestPath, guestPin]
);
writeFileSync(newProject, project.bytes, {flag: "wx"});
// Persist score and state.bytes. Retain both approved digests separately.
const recall = assessCastRecall(state.bytes, state.sha256, score, hello, newProject, project.sha256);
if (recall.automaticFallback) {
  const packets = recall.handle.saved();
}
~~~

~~~text
                                      stored PCM    local synthesis
no worker, approved OSTFP                 yes              no
guest missing, approved OSTFP             yes              no
guest missing, wrong project digest       no               no
all banks, wrong project digest           no               yes
~~~

[prepareSeek / acceptWithReceipt](../../../../../../examples/sdk/offline-singing/play_stored_cast.mjs) · [check_cast_preflight.mjs](../../../../../../examples/sdk/offline-singing/check_cast_preflight.mjs)

~~~js
const seek = handle.prepareSeek(score, hello, ticket, 96000, 180001, 513);
const {packets, receipt} = seek.acceptWithReceipt(await exchange(seek.request));
// receipt.transport retains the DAW interval. Packets are at 48 kHz.
for (const {voiceId, route, mode, requestId} of receipt.voices)
  showSource(voiceId, route, mode, requestId);
~~~

~~~text
DAW Hz    first    count    lead       lower     render calls
48000     90000    18000    full       stored         1
48000     21000    18000    reused     stored         0
96000    180001      513    reused     stored         0
~~~

[createSeekSession](../../../../../../examples/sdk/offline-singing/play_stored_cast.mjs) · [check_cast_preflight.mjs](../../../../../../examples/sdk/offline-singing/check_cast_preflight.mjs)

~~~js
// Keep one session per host playback destination and worker connection.
const session = handle.createSeekSession(score, hello);
async function seek(ticket, firstFrame) {
  const plan = session.prepare(ticket, 48000, firstFrame, 18000);
  return plan.accept(await exchange(plan.request)); // {packets, receipt, changes}
}
~~~

~~~text
ticket   guest file     lead     lower    change (lower)     renders
62       missing        full     stored   initial                1
63       restored       reused   full     stored → local         1
64       available      reused   reused   —                       0
65       missing        reused   stored   local → stored         0
66       wrong digest   rejected          —                       0
67       restored       reused   full     stored → local         1
~~~

[Three voices](../../../../../../examples/sdk/offline-singing/check_cast_trio_recall.mjs) · [HybridCache](../../../../../../examples/sdk/phoneme-window/cast_fallback.py)

~~~powershell
node examples/sdk/offline-singing/check_cast_trio_recall.mjs python --independent-banks-only
~~~

~~~text
/5   middle   lead     lower    render calls
 3   stored   full     stored        1
 4   full     reused   stored        1
 5   reused   reused   full          1
 6   stored   reused   stored        0
 7   stored   reused   reused        0
 8   reused   reused   stored        0
 9   reused   reused   reused        0
10   stored   reused   stored        0
11   wrong middle digest, rejected   0
12   stored   reused   reused        0
13   full     reused   reused        1
14   wrong bank + OSTFP, rejected    0
15   changed OSTFP, rejected         0
16   stored   reused   reused        0
17   changed OSTFP, rejected         0
18   missing OSTFP, rejected         0
19   stored   reused   reused        0
20   full     reused   reused        1
~~~

[cast_worker.py](../../../../../../examples/sdk/offline-singing/cast_worker.py) · [check_cast_preflight.py](../../../../../../examples/sdk/offline-singing/check_cast_preflight.py)

~~~json
{"code":"stored-project-digest-mismatch"}
~~~

[renderWindowsWithReceipts](../../../../../../examples/sdk/offline-singing/play_stored_cast.mjs) · [joinTransportReceipts](../../../../../../examples/sdk/offline-singing/cast_receiver.mjs) · [Three voices](../../../../../../examples/sdk/offline-singing/check_cast_trio_recall.mjs)

~~~js
const result = await handle.renderWindowsWithReceipts(
  score, hello, 96000, 68000, [3999, 4000, 4000],
  {nextTicket, isCurrent, exchange, retryOnBankLoss: true}
);
const {packets, windows, retried} = result;
const checked = joinTransportReceipts(windows, state.bytes, state.sha256,
  96000, 68000, 11999, approved);
~~~

~~~text
tickets    change                           returned tickets
21–24      OSTFP replaced on retry          none
25–27      stable, middle stored            25, 26, 27
28–31      middle returns, lower lost       31
32–33      OSTFP replaced on fragment 2     none
34–37      lower returns                    37
~~~

[createWindowSession](../../../../../../examples/sdk/offline-singing/play_stored_cast.mjs) · [Three voices](../../../../../../examples/sdk/offline-singing/check_cast_trio_recall.mjs) · [Transport faults](../../../../../../examples/sdk/offline-singing/check_cast_preflight.mjs)

~~~js
const session = handle.createWindowSession(score, hello, {
  nextTicket, exchange, retryOnBankLoss: true
});
const result = await session.render(96000, 68000, [3999, 4000, 4000]);
if (result !== null) publish(result.packets, result.windows);
~~~

~~~text
41–44   cancel during whole retry         null
45–47   latest seek                       middle stored
48–51   source changes again at retry     rejected
52–54   next seek                         lower stored
55–57   two changes across fragments      rejected
58–60   next seek                         middle stored
~~~

[renderWindowGroup](../../../../../../examples/sdk/offline-singing/clap/paired_worker.mjs) · [Transport tests](../../../../../../examples/sdk/offline-singing/check_paired_worker.mjs) · [Archive test](../../../../../../examples/sdk/offline-singing/check_cast_preflight.mjs)

~~~js
import {renderWindowGroup} from "./clap/paired_worker.mjs";
const result = await renderWindowGroup(handle, score, launch, 48000, 90000,
  [6000, 12000], {timeoutMs: 18000, reconnect: true, retryOnBankLoss: true, signal});
const {packets, windows, recovery, retried} = result;
~~~

~~~text
worker 1   1 accepted internally    2 timeout     close and discard both
worker 2   3 verified               4 verified    publish 18000 frames per voice

guest registration     retryOnBankLoss    lower source
available → missing    false              rejected
available → missing    true               verified OSTFP
missing → available    false              local
~~~

[renderWindowGroup](../../../../../../examples/sdk/offline-singing/clap/paired_worker.mjs) · [Test](../../../../../../examples/sdk/offline-singing/check_cast_trio_recall.mjs)

~~~js
const group = await renderWindowGroup(handle, score, launch, 96000, 68000,
  [3999, 4000, 4000], {reconnect:true, retryOnBankLoss:true,
    storedVoiceIds:["voice.middle","voice.lower"]});
~~~

~~~text
node check_cast_trio_recall.mjs python --reconnect-banks-only
/5              ticket 1    2     tickets 3–5    PCM (48 kHz)
stored voice    middle      EOF   lower          6000 frames exact
stored voice    lower       EOF   middle         6000 frames exact
~~~

[Host policy](../../../../../../examples/sdk/offline-singing/stored_voice_policy.mjs) · [Persistent worker test](../../../../../../examples/sdk/offline-singing/check_cast_trio_recall.mjs)

~~~js
const storedVoiceIds = ["voice.middle"];
const seek = handle.createSeekSession(score, hello, {storedVoiceIds});
const windows = handle.createWindowSession(score, hello, {
  storedVoiceIds, nextTicket, exchange, retryOnBankLoss:true
});
~~~

~~~text
node check_cast_trio_recall.mjs python --independent-banks-only
61–62   middle allowed, lower disappears     reject at 62
63      packets only, lower still missing    reject
64–66   lower restored                       3 × 6000 frames exact
67–69   34000 → 35500 → 36400 @ 48 kHz       accept → reject → accept
~~~

[createWindowSession](../../../../../../examples/sdk/offline-singing/play_stored_cast.mjs) · [--independent-banks-only](../../../../../../examples/sdk/offline-singing/check_cast_trio_recall.mjs)

~~~js
const session = handle.createWindowSession(score, hello, {
  nextTicket, exchange, storedVoiceIds:["voice.middle"]
});
const initial = await session.render(48000, 34001, [5998]);
if (initial !== null) {
  const next = await session.reclock(44100, 2048);
  if (next !== null) publish(next.packets, next.windows, next.transport);
}
~~~

~~~text
host Hz   [startFrame, endFrame)   frameCount   windows
48000     [34001, 39999)           5998         1
44100     [31239, 36750)           5511         3
96000     [68002, 79998)          11996         6
48000     [34001, 39999)           5998         3
~~~

[renderReclock](../../../../../../examples/sdk/offline-singing/clap/render_reclock.mjs) · [CLAP host](../../../../../../examples/sdk/offline-singing/clap/host.cpp) · [Test](../../../../../../examples/sdk/offline-singing/check_cast_trio_recall.mjs)

~~~js
const group = await session.reclock(44100, 2048);
if (group !== null) {
  const output = renderReclock(nativeDir, group, {
    handle, bytes:state.bytes, pin:state.sha256, approved, storedVoiceIds:["voice.lower"],
    rateHz:44100, startFrame:31239, frameCount:5511, blockSize:257
  });
  // output.stems.get(voiceId) -> mono Buffer, float32 little endian
}
~~~

~~~text
node check_cast_trio_recall.mjs python --native-reclock-only NATIVE_DIR
CLAP --gain-bus     44100 Hz    96000 Hz    48000 Hz
frames per voice       5511       11996        5998
128 vs 257             exact       exact       exact
~~~

[renderReclockParts](../../../../../../examples/sdk/offline-singing/clap/render_reclock.mjs) · [--native-reclock-only](../../../../../../examples/sdk/offline-singing/check_cast_trio_recall.mjs)

~~~js
// Expected host interval [31239, 36750) at 44100 Hz
const parts = renderReclockParts(nativeDir, group, options, [
  {startFrame:33074, frameCount:1},
  {startFrame:36749, frameCount:1}
]);
~~~

~~~text
host Hz    five half-open intervals, absolute boundaries
44100      31239 | 33074 | 33075 | 33076 | 36749 | 36750
96000      68002 | 71999 | 72000 | 72001 | 79997 | 79998
48000      34001 | 35999 | 36000 | 36001 | 39998 | 39999
~~~

[createWindowSession](../../../../../../examples/sdk/offline-singing/play_stored_cast.mjs) · [renderReclock](../../../../../../examples/sdk/offline-singing/clap/render_reclock.mjs) · [--native-reclock-only](../../../../../../examples/sdk/offline-singing/check_cast_trio_recall.mjs)

~~~js
const ranges = [{startFrame:33074,frameCount:1}, {startFrame:36749,frameCount:1}];
const session = handle.createWindowSession(score, hello, {
  nextTicket, exchange, storedVoiceIds:["voice.lower"]
});
const groups = await session.renderRanges(44100, ranges);
if (groups !== null) {
  const output = groups.map((group,i)=>renderReclock(nativeDir, group, {
    handle, bytes:state.bytes, pin:state.sha256, approved,
    storedVoiceIds:["voice.lower"], rateHz:44100, ...ranges[i]
  }));
  publish(output);
}
~~~

~~~text
host Hz    two single-frame positions   worker (48 kHz start, frames)
44100      33074    36749                (35998, 2)    (39998, 2)
96000      71999    79997                (35999, 2)    (39998, 2)
48000      35999    39998                (35999, 1)    (39998, 1)
~~~

[Worker](../../../../../../examples/sdk/offline-singing/cast_worker.py) · [Hybrid](../../../../../../examples/sdk/phoneme-window/cast_fallback.py) · [Validation](../../../../../../examples/sdk/offline-singing/negotiate.py) · [Counters](../../../../../../examples/sdk/offline-singing/check_exit_worker.py)

~~~text
node check_cast_trio_recall.mjs python --native-reclock-only NATIVE_DIR
ticket                       1       2       3       4
requested frames             7       8       7       8
engine render calls          2       0       0       0
mix frames before       231480  231480  231480  231480
mix frames after             0       0       0       0
cached live PCM frames  462960  462960  462960  462960
~~~

[read_bundle](../../../../../../examples/sdk/offline-singing/cast_worker.py) · [Cache tests](../../../../../../examples/sdk/offline-singing/check_cast_recall.py) · [Host](../../../../../../examples/sdk/offline-singing/check_cast_recall.mjs)

~~~text
python check_cast_recall.py
python check_cast_recall.py --profiled-state
node check_cast_trio_recall.mjs python --native-reclock-only NATIVE_DIR
                                    before       after
archive Base64 decodes (7/8/7/8)    3/3/3/3      3/0/0/0
archive cache payload bytes         1854768      1391775
~~~

[Reader](../../../../../../examples/sdk/phoneme-window/read_cast.mjs) · [Worker](../../../../../../examples/sdk/offline-singing/cast_worker.py) · [Bounds](../../../../../../examples/sdk/offline-singing/check_cast_preflight.py) · [--native-reclock-only](../../../../../../examples/sdk/offline-singing/check_cast_trio_recall.mjs)

~~~text
3 voices / ticket                  1          2          3          4
archive reader                    Node       Python     Python     Python
Python verification bytes          —          1868742    1868742    1868742
Base64 decodes                     3          0          0          0
~~~

[createWindowDestination](../../../../../../examples/sdk/offline-singing/play_stored_cast.mjs) · [Test](../../../../../../examples/sdk/offline-singing/check_cast_trio_recall.mjs) · [Native output](../../../../../../examples/sdk/offline-singing/clap/render_reclock.mjs)

~~~js
const destination = createWindowDestination();
const player = destination.replace({handle, pin:state.sha256, approved, score, hello, host});
const pending = await player.render(48000, 34000, [6000]);
// Recheck at the actual control-thread handoff, even after a queue delay.
if (pending) pending.publish(group => install(group.packets, group.windows));
const next = destination.replace(nextBinding);
const ready = await next.renderRanges(48000, [{startFrame:34000, frameCount:257}]);
if (ready) ready.publish(groups => installRanges(groups));
destination.close();
~~~

~~~text
node check_cast_trio_recall.mjs python --destination-only NATIVE_DIR
                     lower @ tick 480     tickets     result
first connection         -20 cents          1, 2       accepted, held then retired
second connection        +65 cents          1          accepted, 3 × 6000 frames
~~~

[openWindowWorker](../../../../../../examples/sdk/offline-singing/clap/paired_worker.mjs) · [Transport faults](../../../../../../examples/sdk/offline-singing/check_paired_worker.mjs) · [--destination-only](../../../../../../examples/sdk/offline-singing/check_cast_trio_recall.mjs)

~~~js
const worker = await openWindowWorker(child, 60000, startupSignal);
try {
  const player = destination.replace({handle, pin, approved, score,
    hello:worker.hello, host:{...worker, storedVoiceIds:["voice.lower"]}});
  const pending = await player.render(48000, 34000, [6000]);
  pending?.publish(group => install(group.packets, group.windows));
} finally {
  await worker.close();
}
~~~

~~~text
old worker exit     replacement @ 48 kHz     next seek @ 96 kHz
during request      3 × 6000 exact           12000 host frames / 6001 source frames
before publish      3 × 6000 exact           12000 host frames / 6001 source frames
~~~

[createWindowDestination](../../../../../../examples/sdk/offline-singing/play_stored_cast.mjs) · [openWindowWorker](../../../../../../examples/sdk/offline-singing/clap/paired_worker.mjs) · [--destination-only](../../../../../../examples/sdk/offline-singing/check_cast_trio_recall.mjs)

~~~js
// After OSTF_TRANSPORT_LOST on a player with a successful publish()
const spare = await openWindowWorker(newChild, 60000);
const restored = await player.recover(spare);
restored?.publish(result => install(result));
// Keep spare connected until the session is retired, then await spare.close().
~~~

~~~text
48 kHz      [34001,39999)     published
44.1 kHz    [31239,36750)     published
48 kHz      [35000,35257)     received only
48 kHz      [36000,36512)     exit 23
44.1 kHz    [31239,36750)     recovered, new tickets 1–3
48 kHz      [34001,39999)     original anchor
~~~

[player.cancel / recover](../../../../../../examples/sdk/offline-singing/play_stored_cast.mjs) · [Interruption test](../../../../../../examples/sdk/offline-singing/check_cast_trio_recall.mjs)

~~~js
const replay = player.recover(spare);
const seek = player.render(48000, 36111, [257]);
const skipped = await replay; // null if superseded while pending
const ready = await seek;
ready?.publish(group => install(group.packets, group.windows));
~~~

~~~text
node check_cast_trio_recall.mjs python --interrupt-recovery-only
old connection      cancel → transport loss delivered → recovery allowed
replacement 1       superseded → lower stored without opt-in → refused
replacement 2       cancel during second fragment → no publication
replacement 3       latest seek [36111,36368) → 96 kHz [72222,72736)
~~~

[publishWithSources](../../../../../../examples/sdk/offline-singing/play_stored_cast.mjs) · [Test](../../../../../../examples/sdk/offline-singing/check_cast_trio_recall.mjs)

~~~js
const player = destination.replace({handle, pin, approved, score, hello,
  host:{...worker, retryOnBankLoss:true, storedVoiceIds:["voice.lower"]}});
const pending = await player.render(48000, 34000, [3000,3000]);
pending?.publishWithSources((result, report) => {
  install(result.packets, report.voices, report.changes);
});
~~~

~~~text
node check_cast_trio_recall.mjs python --interrupt-recovery-only NATIVE_DIR
                            middle   lead   lower    changes
first publish               local    local  local    []
superseded recovery         —        —      —        —
consumer throws             —        —      —        —
sparse publish (7 + 8)      local    local  stored   lower local → stored
44100 Hz                    local    local  stored   []
bank restored               local    local  local    lower stored → local
~~~

[publishWithSources](../../../../../../examples/sdk/offline-singing/play_stored_cast.mjs) · [Source swap](../../../../../../examples/sdk/offline-singing/check_cast_trio_recall.mjs)

~~~js
const pending = await player.reclock(44100, 2048);
pending?.publishWithSources((group, report) => {
  for (const {ticket, transport, pcm} of report.intervals)
    recordInterval(ticket, transport, pcm);
  install(group.packets, report.voices, report.changes);
});
~~~

~~~text
node check_cast_trio_recall.mjs python --source-swap-only NATIVE_DIR
ticket    middle   lead   lower    host 44100 Hz       PCM 48000 Hz
5         local    local  stored   [31238,36750)       [34000,40000)
9         stored   local  local    [31238,36750)       [34000,40000)
10        stored   local  local    [33074,33075)       [35998,36000)
11        stored   local  local    [36749,36750)       [39998,40000)
~~~

[renderPublishedWindows / receivePublishedWindows](../../../../../../examples/sdk/offline-singing/clap/render_reclock.mjs) · [Python receiver](../../../../../../examples/sdk/offline-singing/clap/receive_windows.py) · [Test](../../../../../../examples/sdk/offline-singing/check_cast_trio_recall.mjs)

~~~js
const ranges = [{rateHz:44100, startFrame:31238, frameCount:5512}];
const pending = await player.reclock(44100, 2048);
pending?.publishWithSources((result, report) => {
  const expected = structuredClone({report, ranges});
  const batch = renderPublishedWindows(nativeDir, result, report, {
    handle, bytes:state.bytes, pin:state.sha256, approved, storedVoiceIds, ranges
  });
  const outputs = receivePublishedWindows(batch, expected.report, expected.ranges);
  install(outputs);
});
~~~

~~~text
node check_cast_trio_recall.mjs python --source-swap-only NATIVE_DIR
python clap/receive_windows.py HOST.json HOST_SHA256 OUTPUT_DIR
HOST.json       {report, ranges}  (UTF-8, SHA-256 from host)
OUTPUT_DIR      receipt.json      batch.receipt
                0-0.f32le         outputs[0].stems.get(report.voices[0].voiceId)
                0-1.f32le         outputs[0].stems.get(report.voices[1].voiceId)
                ...               rangeIndex-voiceIndex.f32le
~~~

[writePublishedWindows](../../../../../../examples/sdk/offline-singing/clap/render_reclock.mjs) · [receive](../../../../../../examples/sdk/offline-singing/clap/receive_windows.py) · [Test](../../../../../../examples/sdk/offline-singing/check_cast_trio_recall.mjs)

~~~js
// Inside publishWithSources, with trusted options.ranges from the host
const batch = renderPublishedWindows(nativeDir, result, report, options);
const {directory, expected, sha256} =
  writePublishedWindows(outputParent, batch, report, options.ranges);
writeFileSync(hostFile, expected, {flag:"wx"});
// Pass hostFile, sha256 and directory separately to the receiver.
~~~

~~~text
python clap/receive_windows.py HOST.json HOST_SHA256 OUTPUT_DIR
node check_cast_trio_recall.mjs python --destination-only NATIVE_DIR
node check_cast_trio_recall.mjs python --source-swap-only NATIVE_DIR

48 kHz [34000,40000)   ticket    lower at tick 480   lead / middle
connection A               1       -20 cents          unchanged
connection B               1       +65 cents          unchanged
~~~

[receive_placed](../../../../../../examples/sdk/offline-singing/clap/receive_windows.py) · [Python test](../../../../../../examples/sdk/offline-singing/clap/check_window_placement.py) · [CLAP test](../../../../../../examples/sdk/offline-singing/check_cast_trio_recall.mjs)

~~~python
from receive_windows import receive_placed

# Existing 5512-frame mono f32le buffers keyed by voice ID
updated = receive_placed(host_file, host_sha256, output_dir,
                         rate_hz=44100, start_frame=31238, stems=base)
~~~

~~~text
node check_cast_trio_recall.mjs python --sparse-takes-only NATIVE_DIR
Hz      base             257 frames       513 frames       tickets
44100   [31238,36750)    [32946,33203)    [36080,36593)    2,3
96000   [68000,79999)    [71871,72128)    [79329,79842)    16,17
48000   [34000,40000)    [35871,36128)    [39330,39843)    30,31
~~~

[PlacementTarget](../../../../../../examples/sdk/offline-singing/clap/receive_windows.py) · [Concurrency test](../../../../../../examples/sdk/offline-singing/clap/check_window_placement.py)

~~~python
from receive_windows import PlacementTarget

target = PlacementTarget(rate_hz=44100, start_frame=31238, stems=base)
apply = target.begin()  # keep with this job before dispatch
# On worker completion, with this job's pinned host file and digest
if apply(host_file, host_sha256, output_dir):
    current = target.snapshot()
~~~

~~~text
begin → verify → replace(B) → replace(A) → apply returns False
begin → verify → publish all voices      → apply returns True
~~~

~~~python
apply = target.begin(fade_frames=32)
# Or when the host controls publication
updated = receive_placed(host_file, host_sha256, output_dir, rate_hz=44100,
                         start_frame=31238, stems=base, fade_frames=32)
~~~

~~~text
257 frames, N = 32
index         0    16    32 ... 224    240   256
base          1   0.5     0       0    0.5     1
incoming      0   0.5     1       1    0.5     0
~~~

~~~python
apply = target.begin(fade_frames=128, join_adjacent=True)
~~~

~~~text
host frames   [0,17) [17,145) [145,257) [257,258) [258,515)
join_adjacent [         257 frames    )  original [257 frames)
~~~

~~~python
apply = target.begin(voice_ids=["voice.lower"], fade_frames=32, join_adjacent=True)
target.replace_voices({"voice.lead": edited_lead})
if apply(host_file, host_sha256, output_dir):
    current = target.snapshot()
    assert current["stems"]["voice.lead"] == edited_lead
~~~

~~~text
pending lower        + edit lead      → keep lead and apply lower
pending lower+middle + edit middle    → discard both incoming voices
~~~

~~~js
const solo = writePublishedWindows(outputParent, batch, report, options.ranges, ["voice.lower"]);
~~~

~~~python
apply = target.begin(voice_ids=["voice.lower"])
# host_file contains solo.expected, host_sha256 is solo.sha256
accepted = apply(host_file, host_sha256, output_dir)
~~~

~~~text
514 frames × float32   files   PCM bytes
3 voices                 12        6168
1 voice                   4        2056
2 voices                  8        4112
~~~

[receive_selected](../../../../../../examples/sdk/offline-singing/clap/receive_windows.py) · [check_direct](../../../../../../examples/sdk/offline-singing/clap/check_window_placement.py)

~~~python
from receive_windows import receive_selected

parts = receive_selected(host_file, host_sha256, output_dir,
                         voice_ids=["voice.lower"])
for part in parts:
    start = part["startFrame"]
    stop = start + part["frameCount"]
    pcm = part["stems"]["voice.lower"]
    assert len(pcm) == 4 * (stop - start)
    print(part["rateHz"], start, stop, part["format"])
~~~

~~~text
44100 Hz  [32946,32963) [32963,33091) [33091,33203)   gap   [33204,33461)
96000 Hz  [71871,71888) [71888,72016) [72016,72128)   gap   [72129,72386)
48000 Hz  [35871,35888) [35888,36016) [36016,36128)   gap   [36129,36386)
~~~

[receive_tracks](../../../../../../examples/sdk/offline-singing/clap/receive_windows.py) · [check_tracks](../../../../../../examples/sdk/offline-singing/clap/check_window_placement.py)

~~~python
from receive_windows import receive_tracks

tracks = receive_tracks(host_file, host_sha256, output_dir,
                        voice_ids=["voice.lower", "voice.middle"],
                        rate_hz=48000, start_frame=35852, frame_count=571)
assert list(tracks["stems"]) == ["voice.lower", "voice.middle"]
for pcm in tracks["stems"].values():
    assert len(pcm) == 571 * 4
    assert pcm[276*4:277*4] == bytes(4)
~~~

~~~text
48000 Hz  [35852,35871) [35871,36128) [36128,36129) [36129,36386) [36386,36423)
frames      19 zero         257 PCM        1 zero       257 PCM       37 zero
~~~

[TrackBlocks](../../../../../../examples/sdk/offline-singing/clap/receive_windows.py) · [check_blocks](../../../../../../examples/sdk/offline-singing/clap/check_window_placement.py)

~~~python
from receive_windows import TrackBlocks

reader = TrackBlocks(tracks)
outputs = {key: bytearray(4 * 257) for key in tracks["stems"]}
for offset in range(0, tracks["frameCount"], 257):
    count = min(257, tracks["frameCount"] - offset)
    overlap = reader.read_into(outputs, rate_hz=tracks["rateHz"],
                               start_frame=tracks["startFrame"] + offset,
                               frame_count=count)
    assert overlap == count
~~~

~~~text
515 frames  [ 257 ][ 257 ][ 1 ]
571 frames  [ 257 ][ 257 ][ 57 ]
~~~

[TrackBlocks.read_loop_into](../../../../../../examples/sdk/offline-singing/clap/receive_windows.py) · [check_loops](../../../../../../examples/sdk/offline-singing/clap/check_window_placement.py)

~~~python
from receive_windows import TrackBlocks

reader = TrackBlocks(tracks)
outputs = {key: bytearray(4 * 257) for key in tracks["stems"]}
cursor = reader.read_loop_into(outputs, rate_hz=48000, start_frame=36126,
                               frame_count=8, loop_start=35871, loop_end=36128)
assert cursor == 35877
~~~

~~~text
host frame   36126 36127 | 35871 35872 35873 35874 35875 35876 → 35877
output index     0     1 |     2     3     4     5     6     7   next
~~~

[LoopTakes](../../../../../../examples/sdk/offline-singing/clap/receive_windows.py) · [check_loop_takes](../../../../../../examples/sdk/offline-singing/clap/check_window_placement.py)

~~~python
from receive_windows import LoopTakes

player = LoopTakes(tracks, revision=1, loop_start=35871, loop_end=35908)
outputs = {key: bytearray(4 * 257) for key in tracks["stems"]}
queued = player.queue(edited_tracks, revision=2)
cursor, active = player.read_into(outputs, rate_hz=48000, start_frame=35906,
                                  frame_count=8)
assert queued and (cursor, active) == (35877, 2)
~~~

~~~text
frame     35906 35907 | 35871 35872 35873 35874 35875 35876 → 35877
revision      1     1 |     2     2     2     2     2     2       2
~~~

[LoopTakes.begin](../../../../../../examples/sdk/offline-singing/clap/receive_windows.py) · [check_loop_dispatch](../../../../../../examples/sdk/offline-singing/clap/check_window_placement.py)

~~~python
from receive_windows import LoopTakes, receive_tracks

player = LoopTakes(tracks, revision=1, loop_start=35871, loop_end=35908)
finish_old = player.begin(revision=2)
finish_new = player.begin(revision=3)
prepared = receive_tracks(host_file, host_sha256, output_dir,
                          voice_ids=list(tracks["stems"]), rate_hz=tracks["rateHz"],
                          start_frame=tracks["startFrame"], frame_count=tracks["frameCount"])
queued = finish_new(prepared)
late = finish_old(tracks)
assert queued and not late
~~~

~~~text
active 1 → begin 2 → begin 3 → wrap: 1 → finish 3 → finish 2 ignored → wrap: 3
~~~

[LoopTakes.begin_delivery](../../../../../../examples/sdk/offline-singing/clap/receive_windows.py) · [check_loop_delivery](../../../../../../examples/sdk/offline-singing/clap/check_window_placement.py)

~~~python
finish = player.begin_delivery(revision=4, state_sha256=state_pin,
                               stored_project_sha256=approved_archive_pin)
# After writePublishedWindows, use the trusted host snapshot and its SHA-256
queued = finish(host_file, host_sha256, output_dir)
~~~

~~~text
host input pins → reservation → host snapshot → receipt → selected PCM → next wrap
~~~

[prepareRanges](../../../../../../examples/sdk/offline-singing/play_stored_cast.mjs) · [begin_delivery](../../../../../../examples/sdk/offline-singing/clap/receive_windows.py) · [Test](../../../../../../examples/sdk/offline-singing/check_cast_trio_recall.mjs)

~~~js
const job = destinationPlayer.prepareRanges(rateHz, wholeTrack);
const publicationId = job.publicationId;
// Register publicationId with the receiving host before calling start().
const pending = await job.start();
if (pending) pending.publishWithSources(exportVerifiedWindows);
~~~

~~~python
finish = player.begin_delivery(revision=5, state_sha256=state_pin,
                               stored_project_sha256=approved_archive_pin,
                               publication_id=reserved_id)
# After the matching export
queued = finish(host_file, host_sha256, output_dir)
~~~

~~~text
same inputs → job A → publication A → receiver B rejects
            → job B → publication B → receiver B accepts on a fresh reservation
~~~

[PlacementTarget.begin](../../../../../../examples/sdk/offline-singing/clap/receive_windows.py) · [check_placement_id](../../../../../../examples/sdk/offline-singing/clap/check_window_placement.py)

~~~python
apply = target.begin(voice_ids=["voice.lower"], publication_id=reserved_id,
                     join_adjacent=True, fade_frames=32)
# Start the corresponding prepareRanges job after registering reserved_id.
applied = apply(host_file, host_sha256, output_dir)
~~~

~~~text
job A → 17 + 128 + 112 | gap | 257 → ID A
job B → 17 + 128 + 112 | gap | 257 → ID B
target B + report A → reject before PCM read
~~~

[prepareRanges](../../../../../../examples/sdk/offline-singing/play_stored_cast.mjs) · [receive_tracks](../../../../../../examples/sdk/offline-singing/clap/receive_windows.py) · [check_request_bounds](../../../../../../examples/sdk/offline-singing/clap/check_window_placement.py)

~~~js
const job = destinationPlayer.prepareRanges(48000, [
  {startFrame: 35871, frameCount: 17}, {startFrame: 35888, frameCount: 128},
  {startFrame: 36016, frameCount: 112}, {startFrame: 36129, frameCount: 257}
]);
const reservation = JSON.stringify({
  publication_id: job.publicationId, requested_ranges: job.requestedRanges
});
// Send reservation to the host before job.start().
~~~

~~~python
import json
from receive_windows import receive_tracks

tracks = receive_tracks(host_file, host_sha256, output_dir,
                        voice_ids=["voice.lower", "voice.middle"],
                        rate_hz=48000, start_frame=35852, frame_count=571,
                        **json.loads(reservation))
~~~

~~~text
track     [35852,36423)
request   [35871,35888) [35888,36016) [36016,36128)  gap  [36129,36386)
~~~

[LoopTakes.begin_edit](../../../../../../examples/sdk/offline-singing/clap/receive_windows.py) · [check_sparse_loop](../../../../../../examples/sdk/offline-singing/clap/check_window_placement.py)

~~~python
import json
from receive_windows import LoopTakes

player = LoopTakes(tracks, revision=1, loop_start=35852, loop_end=36423)
finish = player.begin_edit(revision=2, base_revision=1, voice_ids=["voice.lower"],
                           state_sha256=state_pin, stored_project_sha256=approved_archive_pin,
                           fade_frames=32, join_adjacent=True, **json.loads(reservation))
# After the corresponding selective export
queued = finish(host_file, host_sha256, output_dir)
~~~

~~~text
48 kHz       [35852,35871) [35871,36128) [36128,36129) [36129,36386) [36386,36423)
voice.lower      keep          edit          keep          edit          keep
other voices     keep          keep          keep          keep          keep
~~~

[LoopTakes.begin_edits](../../../../../../examples/sdk/offline-singing/clap/receive_windows.py) · [check_grouped_loop](../../../../../../examples/sdk/offline-singing/clap/check_window_placement.py)

~~~python
# lower_request and middle_request are separate host reservation dictionaries
# with publication_id, requested_ranges, state_sha256 and stored_project_sha256.
lower_done, middle_done = player.begin_edits(
    revision=3, base_revision=2,
    edits=[dict(lower_request, voice_ids=["voice.lower"]),
           dict(middle_request, voice_ids=["voice.middle"],
                fade_frames=32, join_adjacent=True)])
middle_ok = middle_done(*middle_delivery)
lower_ok = lower_done(*lower_delivery)
~~~

~~~text
active 2 → middle ready → wrap 2 → lower ready → wrap 3 (middle + lower)
active 2 → lower ready  → middle fails         → wrap 2
~~~

[LoopTakes.begin_edits](../../../../../../examples/sdk/offline-singing/clap/receive_windows.py) · [check_same_voice](../../../../../../examples/sdk/offline-singing/clap/check_window_placement.py)

~~~python
first, second = player.begin_edits(
    revision=4, base_revision=3,
    edits=[dict(first_request, voice_ids=["voice.lower"]),
           dict(second_request, voice_ids=["voice.lower"])])
second_ok = second(*second_delivery)
first_ok = first(*first_delivery)
~~~

~~~text
48 kHz       [35871,36128) [36128,36129) [36129,36386) [36386,36423)
voice.lower    first          second        first          second
~~~

[LoopTakes.begin_edits](../../../../../../examples/sdk/offline-singing/clap/receive_windows.py) · [check_joined_jobs](../../../../../../examples/sdk/offline-singing/clap/check_window_placement.py)

~~~python
pair_done, lower_done = player.begin_edits(
    revision=5, base_revision=4, joined_fade_frames=32,
    edits=[dict(pair_request, voice_ids=["voice.middle", "voice.lower"]),
           dict(bridge_request, voice_ids=["voice.lower"])])
bridge_ok = lower_done(*bridge_delivery)
pair_ok = pair_done(*pair_delivery)
~~~

~~~text
48 kHz        [35871,36128)  [36128,36129)  [36129,36386)  [36386,36423)
voice.lower   |<------------- 552 frames, one fade pair ------------->|
voice.middle  |<---257---->|    original    |<---257---->|   original
~~~

[LoopTakes.seam_report](../../../../../../examples/sdk/offline-singing/clap/receive_windows.py) · [check_joined_jobs](../../../../../../examples/sdk/offline-singing/clap/check_window_placement.py)

~~~python
report = player.seam_report(revision=5, max_increase=0.0)
if report is not None:
    for row in report["seams"]:
        print(row["voiceId"], row["frame"], row["increase"], row["warning"])
~~~

~~~text
48 kHz       pair → bridge     bridge → pair     pair → bridge
voice.lower      36128             36129             36386
voice.middle       —                 —                 —

max(0, increase)     44100 Hz      48000 Hz      96000 Hz
32 frames            0.01268867    0.00540161    0.00009155
128 frames           0.01268867    0.00000000    0.00009155
~~~

[LoopTakes.resolve_review](../../../../../../examples/sdk/offline-singing/clap/receive_windows.py) · [check_review](../../../../../../examples/sdk/offline-singing/clap/check_window_placement.py)

~~~python
limit = 0.0
pair_done, lower_done = player.begin_edits(
    revision=6, base_revision=5, joined_fade_frames=32, review_limit=limit,
    edits=[dict(pair_request, voice_ids=["voice.middle", "voice.lower"]),
           dict(bridge_request, voice_ids=["voice.lower"])])
pair_ok = pair_done(*pair_delivery)
lower_ok = lower_done(*bridge_delivery)
report = player.seam_report(revision=6, max_increase=limit)
if report is not None and report["status"] == "held":
    accepted = player.resolve_review(revision=report["revision"], approve=host_decision)
~~~

~~~text
active 5 → held 6 → wrap 5 → approve 6 → pending 6 → wrap 6
active 5 → held 6 → reject 6 → wrap 5
~~~

[LoopTakes.review_pair](../../../../../../examples/sdk/offline-singing/clap/receive_windows.py) · [check_review](../../../../../../examples/sdk/offline-singing/clap/check_window_placement.py)

~~~python
pair = player.review_pair(revision=6, rate_hz=48000, start_frame=36416,
                          frame_count=1152, looped=True,
                          voice_ids=["voice.middle", "voice.lower"])
if pair is not None:
    for side in ("active", "held"):
        assert len(pair[side]["voice.lower"]) == 1152 * 4
    assert pair["nextFrame"] == 35855  # loop [35852, 36423)
~~~

~~~text
active   7 frames | 571 frames | 571 frames | 3 frames
held     7 frames | 571 frames | 571 frames | 3 frames
~~~

[LoopTakes.review_levels](../../../../../../examples/sdk/offline-singing/clap/receive_windows.py) · [check_levels](../../../../../../examples/sdk/offline-singing/clap/check_window_placement.py)

~~~python
levels = player.review_levels(revision=6, rate_hz=48000, start_frame=35852,
                              frame_count=571, voice_ids=["voice.lower"])
if levels is not None:
    row = levels["voices"]["voice.lower"]
    print(row["changedFrames"], row["peakPosition"], row["rmsDeltaDb"])
~~~

~~~text
voice.lower  571 frames   changedFrames   peakPosition.frame   rmsDeltaDb
44100 Hz                  421                33443        0.052122
48000 Hz                  421                36340        -0.060364
96000 Hz                  421                72370        -0.121022
~~~

[LoopTakes.review_matched](../../../../../../examples/sdk/offline-singing/clap/receive_windows.py) · [check_matched](../../../../../../examples/sdk/offline-singing/clap/check_window_placement.py)

~~~python
preview = player.review_matched(revision=6, rate_hz=48000, start_frame=35852,
                                frame_count=571, peak_limit=0.9)
if preview is not None:
    print(preview["status"], preview["activeGain"], preview["heldGain"])
    before, after = preview["active"], preview["held"]
~~~

~~~text
active stems ── × activeGain ──► active preview
held stems   ── × heldGain   ──► held preview
                 0 < gain ≤ 1
~~~

[LoopTakes.prepare_review_blocks](../../../../../../examples/sdk/offline-singing/clap/receive_windows.py) · [check_review_blocks](../../../../../../examples/sdk/offline-singing/clap/check_window_placement.py)

~~~python
read = player.prepare_review_blocks(revision=6, rate_hz=48000, start_frame=35852,
                                    frame_count=571, peak_limit=0.9)
if read is not None:
    for offset, count in [(0, 128), (128, 256), (384, 187), (64, 32)]:
        block = read(offset=offset, count=count)
        if block is None:
            break
        print(block["startFrame"], block["nextFrame"], block["activeGain"])
~~~

~~~text
offset      0         128                 384          571
            |---128---|--------256--------|-----187-----|
seek             |32|
                64  96
~~~

[LoopTakes.prepare_review_blocks · switches](../../../../../../examples/sdk/offline-singing/clap/receive_windows.py) · [check_switches](../../../../../../examples/sdk/offline-singing/clap/check_window_placement.py)

~~~python
read = player.prepare_review_blocks(revision=6, rate_hz=48000, start_frame=35852,
                                    frame_count=571, switches=[(5, 31), (130, 19)])
if read is not None:
    block = read(offset=128, count=64)
    if block is not None:
        for voice_id, pcm in block["preview"].items():
            print(voice_id, block["startFrame"], pcm.nbytes)
~~~

~~~text
offset         5       35               130     148
held weight 1          +----------------+
                      /                  \
            0  ------+                    +----------
~~~

[LoopTakes.prepare_score_review](../../../../../../examples/sdk/offline-singing/clap/receive_windows.py) · [check_score_review.py](../../../../../../examples/sdk/offline-singing/clap/check_score_review.py) · [variants.ostf](../../../../../../examples/sdk/offline-singing/variants.ostf)

~~~powershell
$env:PYTHONPATH = "sdk/python/src"
python -B examples/sdk/offline-singing/clap/check_score_review.py
~~~

~~~python
# variants.ostf, held revision 1, host supplies score bytes and the approved digest
cues = [
    dict(voiceId="voice.lead", kind="phoneme", id="s.lead", edge="start", occurrence=0, length=5),
    dict(voiceId="voice.lower", kind="note", id="lower.a", edge="start", occurrence=0, length=5),
    dict(voiceId="voice.lower", kind="note", id="lower.a", edge="end", occurrence=0, length=5),
]
plan = player.prepare_score_review(score=score, source_sha256=pin, revision=1,
                                   rate_hz=48000, start_frame=20983, frame_count=39081, cues=cues)
if plan is not None:
    offset, count = plan["switches"][0]
    read = plan["read"]
    block = read(offset=offset, count=count)
    if block is not None:
        print(block["startFrame"], list(block["preview"]))
~~~

~~~text
Hz      s.lead start    lower.a start    lower.a end
44100       19294           22050           55125
48000       21000           24000           60000
96000       42000           48000          120000
tick          840             960            1920
tempo                  120 BPM → 60 BPM @ 1440
~~~

[prepare_score_review · selectedPhoneme](../../../../../../examples/sdk/offline-singing/clap/receive_windows.py) · [ipa-choice/2](../../../../../../examples/sdk/offline-singing/timing.json) · [check_score_review.py](../../../../../../examples/sdk/offline-singing/clap/check_score_review.py)

~~~powershell
$env:PYTHONPATH = "sdk/python/src"
python -B examples/sdk/offline-singing/clap/check_score_review.py --preflight
~~~

~~~python
# variants.ostf + timing.json, held revision 1
# The host supplies the bytes and the two pins recorded for this revision.
plan = player.prepare_score_review(
    score=score, source_sha256=pin, ipa_choices=policy, ipa_choices_sha256=policy_pin,
    revision=1, rate_hz=48000, start_frame=20983, frame_count=39081,
    cues=[dict(voiceId="voice.lower", kind="phoneme", id="a.lower",
               edge="start", occurrence=0, length=5),
          dict(voiceId="voice.lower", kind="selectedPhoneme", id="lower.first.vowel",
               edge="start", occurrence=0, length=5)])
if plan is not None:
    print(plan["switches"])  # ((3017, 5), (6017, 5))
~~~

~~~text
48 kHz        24000         27000                      60000
phoneme       |                 a.lower                    |
selected      |lower.first.s|       lower.first.vowel      |
~~~

[prepare_score_review · selectedSymbol](../../../../../../examples/sdk/offline-singing/clap/receive_windows.py) · [melisma.ostf](../../../../../../examples/sdk/offline-singing/melisma.ostf) · [ipa-choice/3](../../../../../../examples/sdk/offline-singing/melisma.json) · [check_melisma](../../../../../../examples/sdk/offline-singing/clap/check_score_review.py)

~~~python
# melisma.ostf + melisma.json, host-pinned bytes for held revision 1
plan = player.prepare_score_review(
    score=score, source_sha256=pin, ipa_choices=policy, ipa_choices_sha256=policy_pin,
    revision=1, rate_hz=48000, start_frame=20989, frame_count=135019,
    voice_ids=["voice.lead"],
    cues=[dict(kind="selectedSymbol", voiceId="voice.lead", unitId="unit.sa",
               noteId="lead.1", symbolIndex=1, edge="start", occurrence=0, length=5)])
if plan is not None:
    row = plan["resolvedSymbols"][0]
    print(row["eventId"], row["startFrame"], row["endFrame"])  # held.1 60000 108000
~~~

~~~text
48 kHz        21000  24000           60000            108000           156000
unit.sa       | s[0] | a[1]          | a[1]           | a[1]           |
noteId        |      lead.0          | lead.1         | lead.2         |
eventId       |attack| held.0        | held.1         | held.2         |
~~~

[prepare_score_review · symbol_span](../../../../../../examples/sdk/offline-singing/clap/receive_windows.py) · [check_symbol_span](../../../../../../examples/sdk/offline-singing/clap/check_score_review.py)

~~~python
# melisma.ostf + melisma.json, host-pinned bytes for held revision 1
plan = player.prepare_score_review(
    score=score, source_sha256=pin, ipa_choices=policy, ipa_choices_sha256=policy_pin,
    revision=1, rate_hz=48000, start_frame=59997, frame_count=11,
    voice_ids=["voice.lead"],
    symbol_span=dict(voiceId="voice.lead", unitId="unit.sa", symbolIndex=1, occurrence=0))
if plan is not None:
    read_span = plan["readSpan"]
    for part in plan["span"]["visibleParts"]:
        block = read_span(offset=part["offset"], count=part["frameCount"])
        if block is None:
            break
        print(part["noteId"], block["startFrame"], block["frameCount"])
~~~

~~~text
48 kHz  a[1]    24000          60000          108000         156000
                | lead.0       | lead.1       | lead.2       |
visible                    59997  60008
                           | 3 | 8 |
~~~

[readSpan · include_pitch](../../../../../../examples/sdk/offline-singing/clap/receive_windows.py) · [check_pitch](../../../../../../examples/sdk/offline-singing/clap/check_score_review.py)

~~~python
# Use the 11-frame melisma.ostf window above.
if plan is not None:
    read_span = plan["readSpan"]
    block = read_span(offset=0, count=11, include_pitch=True)
    if block is not None:
        for part in block["pitch"]["voice.lead"]:
            print(part["noteId"], part["offset"], part["midi"], part["points"])
~~~

~~~text
48 kHz           59997    60000                60008
voice.lead       | lead.0 | lead.1             |
offset           0        3                    11
MIDI + cents     62 + 0   65 + 50
~~~

[prepare_score_review · read](../../../../../../examples/sdk/offline-singing/clap/receive_windows.py) · [check_loop_pitch](../../../../../../examples/sdk/offline-singing/clap/check_score_review.py)

~~~python
# Held melisma.ostf review at 48 kHz, host loop [59997, 60004).
plan = player.prepare_score_review(
    score=score, source_sha256=pin, revision=1, rate_hz=48000,
    start_frame=60002, frame_count=47, looped=True,
    cues=[dict(voiceId="voice.lead", kind="note", id="lead.1",
               edge="start", occurrence=0, length=2)])
if plan is not None:
    read = plan["read"]
    block = read(offset=0, count=47, include_pitch=True)
    if block is not None:
        for run in block["pitchRuns"]:
            for i in range(run["repeatCount"]):
                base = run["offset"] + i * run["frameCount"]
                for part in run["pitch"]["voice.lead"]:
                    print(base + part["offset"], part["noteId"])
~~~

~~~text
PCM offset     0      2                       44     47
               | 2 fr |    7 frames × 6       | 3 fr |
startFrame     60002  59997                   59997
~~~

[prepare_score_review · include_lyrics](../../../../../../examples/sdk/offline-singing/clap/receive_windows.py) · [check_lyrics](../../../../../../examples/sdk/offline-singing/clap/check_score_review.py)

~~~python
# variants.ostf + timing.json, 48 kHz, host-pinned bytes for held revision 1
plan = player.prepare_score_review(
    score=score, source_sha256=pin, ipa_choices=policy, ipa_choices_sha256=policy_pin,
    revision=1, rate_hz=48000, start_frame=20983, frame_count=39081,
    cues=[dict(voiceId="voice.lower", kind="selectedPhoneme", id="lower.first.vowel",
               edge="start", occurrence=0, length=5)])
if plan is not None:
    read = plan["read"]
    block = read(offset=6015, count=5, include_lyrics=True)
    if block is not None:
        for run in block["pitchRuns"]:
            voice = run["lyrics"]["voice.lower"]
            units = {u["id"]: u for u in voice["units"]}
            for event in voice["selectedPhonemes"]:
                unit = units[event["unitId"]]
                print(unit["text"], unit.get("pronunciation"), event["symbol"], event["offset"])
~~~

~~~text
frame                26998   27000     27003
voice.lower          | す / ス          |
phonemes             | ɯ                |
selectedPhonemes     | s     | ɯ        |
offset               0       2          5
~~~

[prepare_score_review · singerReview](../../../../../../examples/sdk/offline-singing/clap/receive_windows.py) · [check_singers](../../../../../../examples/sdk/offline-singing/clap/check_score_review.py) · [negotiate.py](../../../../../../examples/sdk/offline-singing/negotiate.py)

~~~python
# variants.ostf with the two-voice ipa-choice/5 policy from check_singers.
# caps contains trusted capability replies. pins contains the expected offline-singer/1 identities.
plan = player.prepare_score_review(
    score=score, source_sha256=pin, revision=1, rate_hz=48000,
    start_frame=20983, frame_count=39081, ipa_choices=policy, ipa_choices_sha256=policy_pin,
    singer_caps=caps, singer_bindings=pins,
    cues=[dict(voiceId="voice.lead", kind="note", id="lead.1",
               edge="start", occurrence=0, length=5)])
if plan is not None:
    for voice, report in plan["singerReview"].items():
        print(voice, report["blocked"], report["unresolvedUnits"], report["unsupported"])
~~~

~~~text
u.1     en      1 [ɑ]   2 [a]
extended        1 [ɑ]
compact-unrounded       2 [a]
~~~

[read / readSpan · include_issues](../../../../../../examples/sdk/offline-singing/clap/receive_windows.py) · [check_issues](../../../../../../examples/sdk/offline-singing/clap/check_score_review.py)

~~~python
# Use a plan prepared with singer_caps and singer_bindings.
if plan is not None:
    read = plan["read"]
    block = read(offset=0, count=28, include_issues=True)
    if block is not None:
        for run in block["pitchRuns"]:
            for voice, rows in run["issues"].items():
                for issue in rows:
                    for i in range(run["repeatCount"]):
                        pos = run["offset"] + i * run["frameCount"] + issue["offset"]
                        print(voice, issue["eventId"], pos, issue["frameCount"], issue["codes"])
~~~

~~~text
check_issues    variants.ostf   voice.lower   a.lower.3
PCM offset      6       13      20      27
frameCount      4        4       4       1
~~~

[include_issues · sourceOverlaps](../../../../../../examples/sdk/offline-singing/clap/receive_windows.py) · [check_origins](../../../../../../examples/sdk/offline-singing/clap/check_score_review.py)

~~~python
# For an issue in a pitchRuns entry or a readSpan block
print(issue["text"], issue["pronunciation"], issue["sourceEventId"])
for src in issue["sourceOverlaps"]:
    print(src["eventId"], src["noteId"], src["symbol"], src["offset"], src["frameCount"])
~~~

~~~text
48 kHz           21000       24000                       60000
authored         | s.lead    | a.lead                        |
selected         | alt.u                                     |
[24000,24002)      null / 0    0 / 2       offset / frameCount
~~~

[include_issues · offers](../../../../../../examples/sdk/offline-singing/clap/receive_windows.py) · [check_offers](../../../../../../examples/sdk/offline-singing/clap/check_score_review.py) · [offline-selection/1](selection.md)

~~~python
# run from read(..., include_issues=True) or a readSpan block with issues
for voice_id, units in run["offers"].items():
    for unit_id, offer in units.items():
        print(voice_id, unit_id, offer["alternatives"], offer["noAlternativeReason"])

def confirmed_selection(run, voice_id, unit_id, confirmed_symbols):
    offer = run["offers"][voice_id][unit_id]
    if not offer["selectionId"] or confirmed_symbols not in offer["alternatives"]:
        raise ValueError("unavailable pronunciation")
    row = dict(voiceId=voice_id, unitId=unit_id, selectionId=offer["selectionId"],
               symbols=list(confirmed_symbols))
    return dict(format="offline-selection/1", selections=[row])
~~~

~~~text
melisma.ostf    voice.lead     unit.sa
note            lead.0    lead.1    lead.2
selected        s ɑ       ɑ         ɑ
alternative     s a       a         a       ["s", "a"]
~~~

[prepareSelection](../../../../../../examples/sdk/offline-singing/clap/receive_windows.py) · [check_batch](../../../../../../examples/sdk/offline-singing/clap/check_score_review.py) · [offline-selection/1](selection.md)

~~~python
# check_batch fixture, two user-confirmed choices from the same review
def prepare_confirmed_batch(plan, run, confirmed):
    rows = []
    for voice, unit, symbols in confirmed:
        offer = run["offers"][voice][unit]
        rows.append(dict(voiceId=voice, unitId=unit, selectionId=offer["selectionId"],
                         symbols=list(symbols)))
    prepare = plan["prepareSelection"]
    return prepare(selections=rows)
~~~

~~~text
voice.lower   u.3   ["i"]  ─┐
                            ├─ offline-selection/1
voice.lead    u.3   ["a"]  ─┘
~~~

[inspect_saved_selection](../../../../../../examples/sdk/offline-singing/clap/receive_windows.py) · [check_saved_batch](../../../../../../examples/sdk/offline-singing/clap/check_score_review.py) · [offline-selection/1](selection.md)

~~~python
from receive_windows import inspect_saved_selection

report = inspect_saved_selection(
    score=score, source_sha256=score_pin, ipa_choices=policy, ipa_choices_sha256=policy_pin,
    payload=saved_bytes, payload_sha256=saved_pin, singer_caps=caps, singer_bindings=pins)
if report["status"] == "conflict":
    print(report["conflicts"], report["recovery"]["reusableSelections"])
else:
    print(report["blockedVoices"])
~~~

~~~text
variants.ostf     voice.lead         voice.lower
same cast         current            current
lead changed      no-current-issue   reusable
score changed     selection-changed  selection-changed
~~~

[recover_saved_selection](../../../../../../examples/sdk/offline-singing/clap/receive_windows.py) · [check_recovery](../../../../../../examples/sdk/offline-singing/clap/check_score_review.py) · [offline-selection/1](selection.md)

~~~python
from receive_windows import recover_saved_selection

# check_recovery fixture, host has confirmed the updated lead choice
replacement = dict(voiceId="voice.lead", unitId="u.3",
                   selectionId=current_offer["selectionId"], symbols=["i"])
result = recover_saved_selection(
    score=score, source_sha256=score_pin, ipa_choices=policy, ipa_choices_sha256=policy_pin,
    payload=saved_bytes, payload_sha256=saved_pin, singer_caps=caps, singer_bindings=pins,
    replacements=[replacement], retirements=[])
print(result["report"]["status"], result["report"]["blockedVoices"])
~~~

~~~text
voice.lower    u.3    ["i"]   →  ["i"]   reused
voice.lead     u.3    ["a"]   →  ["i"]   confirmed
~~~

[prepare_score_review · selection_payload](../../../../../../examples/sdk/offline-singing/clap/receive_windows.py) · [check_recovery and check_batch](../../../../../../examples/sdk/offline-singing/clap/check_score_review.py)

~~~python
# Host review_args contains the current pinned score, IPA policy, full cast and window.
if result["payload"] is not None:
    plan = player.prepare_score_review(**review_args, selection_payload=result["payload"],
                                       selection_sha256=result["report"]["payloadSha256"])
    if plan is not None:
        read = plan["read"]
        block = read(offset=0, count=1, include_lyrics=True, include_issues=True)
        if block is not None:
            print(block["selectionRendered"], block["pitchRuns"][0]["lyrics"])
~~~

~~~text
check_batch    u.3    phonemes    selectedPhonemes    PCM
voice.lower            y           i                   unchanged
voice.lead             y           a                   unchanged
~~~

[prepare_score_review · selectionImpact](../../../../../../examples/sdk/offline-singing/clap/receive_windows.py) · [check_batch](../../../../../../examples/sdk/offline-singing/clap/check_score_review.py) · [reuse](../../../../../../examples/sdk/offline-singing/reuse.py)

~~~python
# review_args includes the score, IPA policy, full cast and review window.
plan = player.prepare_score_review(
    **review_args, previous_render_dir=trusted_folder,
    previous_selection_payload=prior_bytes, previous_selection_sha256=prior_pin,
    selection_payload=confirmed_bytes, selection_sha256=confirmed_pin)
if plan is not None:
    for voice, item in plan["selectionImpact"].items():
        print(voice, item["blocked"], item["priorVerified"], item["mode"], item["render"], item["replace"])
~~~

~~~text
48 kHz    changed       [156000,204000)
          render        [108000,252000)
          window        [154560,204000)
          resume        [154560,252480)
~~~

~~~python
# On a worker. adapters maps voice IDs to trusted host callbacks.
def dispatch(voice, request):
    adapter = adapters[voice]
    return adapter(request)

stage = plan.get("renderSelection") if plan else None
if stage:
    candidate = stage(exchange=dispatch)
    if candidate is not None:
        for voice, stem in candidate["stems"].items():
            print(voice, stem["report"]["outputPcm"], len(stem["pcm"]))
~~~

[receiveSelection](../../../../../../examples/sdk/offline-singing/clap/receive_selection.mjs) · [Node fixture](../../../../../../examples/sdk/offline-singing/clap/check_selection.mjs) · [stem-patch/1](../phoneme-window/stem-patch.md)

~~~powershell
$env:PYTHONPATH = "sdk/python/src"
python -B examples/sdk/offline-singing/clap/check_score_review.py --preflight --node-selection
~~~

~~~python
# Optional alternative to the full call above. Include examples/sdk/phoneme-window on sys.path.
if stage:
    packet = stage(exchange=dispatch, patches=True)
~~~

~~~js
import { receiveSelection } from "./clap/receive_selection.mjs";
const expected = {revision, sourceSha256, selectionSha256, selectionImpact, afterSha256};
const next = receiveSelection(expected, held, packet);
~~~

~~~text
48 kHz     one frame at 156000     PCM payload
lower      [156000,156001)          2 B
lead       unchanged                0 B
~~~

[createSelectionSession](../../../../../../examples/sdk/offline-singing/clap/receive_selection.mjs) · [CLAP host](../../../../../../examples/sdk/offline-singing/clap/host.cpp) · [OSTFPCM1](clap/README.md)

~~~powershell
$env:PYTHONPATH = "sdk/python/src"
python -B examples/sdk/offline-singing/clap/check_score_review.py --preflight --node-selection --selection-clap build/singing-clap-207
~~~

~~~js
import { createSelectionSession } from "./clap/receive_selection.mjs";
// initial is a Map from voice ID to {origin, requestId, pcm} at 48000 Hz.
const session = createSelectionSession(0, initial);
const edit = session.reserve(expected);
const commit = edit.prepare(packet);
if (commit && commit()) {
  const block = session.read(44100, 143068, 769);
  console.log(block.revision, block.start, block.frames); // revision, 155720, 838
}
~~~

~~~text
host Hz     first      count    48 kHz source frames
44100       143068       769            838
48000       155743       769            769
96000       311743       769            386
~~~

[readThroughTail](../../../../../../examples/sdk/offline-singing/clap/receive_selection.mjs) · [undo](../../../../../../examples/sdk/offline-singing/clap/check_selection.mjs)

~~~js
// After commit, read across the shorter release at engine frame 252160.
const tail = session.readThroughTail(48000, 252159, 2);
for (const [id, bytes] of tail.packets)
  console.log(id, bytes.readInt16LE(24), bytes.readInt16LE(26));
~~~

~~~text
48 kHz        252159    252160     end (exclusive)
voice.lead        11         0     252160
voice.lower        0       -13     252480
~~~

[readBlock](../../../../../../examples/sdk/offline-singing/clap/receive_selection.mjs) · [checkEdge](../../../../../../examples/sdk/offline-singing/clap/check_selection.mjs)

~~~js
const block = session.readBlock(44100, 19037, 577);
console.log(block.leadingSilence, block.body?.first, block.body?.count, block.trailingSilence);
// 257 19294 320 0
~~~

~~~text
host Hz    first active    end exclusive     onset block         end block
44100         19294           231966         257 zero + 320      320 + 257 zero
48000         21000           252480         257 zero + 320      320 + 257 zero
96000         42000           504960         257 zero + 320      320 + 257 zero
~~~

[readVoiceBlocks](../../../../../../examples/sdk/offline-singing/clap/receive_selection.mjs) · [variants.ostf](../../../../../../examples/sdk/offline-singing/variants.ostf) · [marker test](../../../../../../examples/sdk/offline-singing/clap/check_selection.mjs)

~~~js
const group = session.readVoiceBlocks(44100, 21793, 577);
for (const [id, part] of group.voices) {
  const {leadingSilence, body, trailingSilence} = part;
  console.log(id, leadingSilence, body?.first, body?.count, trailingSilence);
}
~~~

~~~text
host Hz     lead /s/    lower vowel + note    lead alone (frames)
44100          19294                 22050                   2756
48000          21000                 24000                   3000
96000          42000                 48000                   6000
~~~

[readVoiceLoop](../../../../../../examples/sdk/offline-singing/clap/receive_selection.mjs) · [loop test](../../../../../../examples/sdk/offline-singing/clap/check_selection.mjs)

~~~js
const turn = session.readVoiceLoop(44100, 22353, 9270, 19293, 22370);
if (turn.isCurrent()) console.log(turn.wraps, turn.nextFrame); // 4 19315
~~~

~~~text
44100 Hz    [19293, 19294)    [19294, 22050)    [22050, 22370)
lead            silence             /s/              vowel
lower           silence            silence           vowel
~~~

[prepareLoop](../../../../../../examples/sdk/offline-singing/clap/receive_selection.mjs) · [paired edit](../../../../../../examples/sdk/offline-singing/clap/check_selection.mjs)

~~~js
// Offline example at 48 kHz, starting with an independently pinned edit.
const advance = session.reserve(expected).prepareLoop(packet);
if (advance) {
  const block = advance(48000, 155997, 36, 155997, 156004);
  if (block?.isCurrent()) console.log(block.switchOffset, block.wraps, block.nextFrame);
  // 7 5 155998
}
~~~

~~~text
output offset    [0,7)        [7,36)
lead             previous     adopted
lower            previous     adopted
~~~

[advance.seamReport](../../../../../../examples/sdk/offline-singing/clap/receive_selection.mjs) · [marker checks](../../../../../../examples/sdk/offline-singing/clap/check_selection.mjs)

~~~js
const edit = session.reserve(expected);
const advance = edit.prepareLoop(packet, {maxIncrease: 0});
if (advance) {
  const report = advance.seamReport(48000, 155996, 156001);
  if (report) console.table(report.seams);
}
~~~

~~~text
marker test, step × 32768     baseStep    switchStep    editedStep
lead                              2             2             17
lower                             1             1             19
increase = max(switchStep, editedStep) - baseStep
~~~

[suggestLoop](../../../../../../examples/sdk/offline-singing/clap/receive_selection.mjs) · [boundary tests](../../../../../../examples/sdk/offline-singing/clap/check_selection.mjs)

~~~js
const advance = session.reserve(expected).prepareLoop(packet, {maxIncrease: 0});
const preview = advance?.suggestLoop(48000, 156000, 156001, 155996, 156005);
if (preview?.isCurrent() && preview.candidate) {
  const {loopStart, loopEnd, peak} = preview.candidate;
  console.log(loopStart, loopEnd, peak); // 155999 156002 0
}
~~~

~~~text
host Hz    original             candidate            peak
44100      [143325,143326)      [143324,143327)        0
48000      [156000,156001)      [155999,156002)        0
96000      [312000,312001)      [311998,312003)        0
~~~

[protectLoop](../../../../../../examples/sdk/offline-singing/clap/receive_selection.mjs) · [loopEvents](../../../../../../examples/sdk/offline-singing/clap/receive_windows.py) · [variants.ostf](../../../../../../examples/sdk/offline-singing/variants.ostf)

~~~js
const protectLoop = {rateHz:48000,loopStart:156000,loopEnd:156001};
const advance = session.reserve(expected).prepareLoop(packet,{maxIncrease:0,protectLoop});
const review = advance?.suggestLoop(48000,156000,156001,155996,156005);
if (review) console.log(review.protection.earliest,review.examined,review.candidate);
// 156000 4 null
~~~

~~~text
48 kHz       [21000,24000)      [24000,60000)
voice.lead    s.lead             a.lead
unit.sa       lead.a             lead.a
~~~

## en

Optional protectLoop pins the original half-open loop in host frames. Keep complete trusted selectionImpact.loopEvents per voice. The search and advance may extend only up to the nearest previously excluded note or phoneme across all voices. Inspect protection.edges for voice, event and lyric unit IDs. Starting at the vowel excludes the lead consonant even within one lyric unit. Missing or invalid timing can prevent preparation. This protects score intervals only. Tails and interpolation can still contain neighboring sound.

Before the first guarded advance, call suggestLoop(rateHz, loopStart, loopEnd, earliestStart, latestEnd) in host frames. Allow at most 4096 boundary pairs including the original. Only blocked loops are considered. The search extends the loop without trimming it. No measured step may grow and the peak for each flagged voice must fall. Rank by lowest peak, then least extension, then least start movement. candidate is null if no change qualifies. Check isCurrent() and pass approved bounds explicitly to advance. The table uses two markers. The loop length changes and the host must protect neighboring lyrics and beat positions.

Before advancing, inspect the absolute difference between adjacent host float32 samples at the old, transition and subsequent edited wraps. Optional maxIncrease is a finite nonnegative linear amplitude, not a dB value. If any voice exceeds it, the first wrap consumes the reservation and returns the old cast with seamReport.blocked and null switchOffset. Equality passes. Omit options for the original behavior. The zero example is a test limit. This check neither smooths audio nor predicts audibility.

Use prepareLoop(packet) instead of immediate adoption for an offline switch. Call advance with the readVoiceLoop arguments. While switchOffset is null, continue from nextFrame with the same rate and loop limits. A discontinuity throws. At the first wrap both voices change together. switchOffset counts previousRevision frames and can equal count. Then use readVoiceLoop for further reads. A cancelled, superseded or consumed reservation returns null. Node compared marker samples. CLAP playback regression tests did not exercise live switching or fades.

On the control thread call readVoiceLoop(rateHz, first, count, loopStart, loopEnd) in host frames with first inside the half-open loop. pcmF32LE maps voice IDs to mono float32 LE buffers. Continue from nextFrame. Check isCurrent() before use because a new commit invalidates prior buffers. Limit each call to 2,880,000 frames and 11,520,000 samples across voices. The marker test checks timing in Node. CLAP compared 320 frames after the wrap from the note gate. No crossfade or live loop test.

For separate PCM origins use readVoiceBlocks(rateHz, first, count) on the control thread. Clear each output. For each non-null body process body.packet (OSTFPCM1) at absolute host frame body.first for body.count frames, writing at offset leadingSilence. The marker example keeps the lead consonant 62.5 ms ahead of the note. Node checked the complete interval, local CLAP the 320 frames from the note. Saved render receipts still require a common origin.

For aligned starts, readBlock(rateHz, first, count) splits a nonnegative host interval on the control thread. Clear the output. If body is null, skip processing. Otherwise use body.packets at the absolute body.first for body.count frames and write at offset leadingSilence. Both silence counts are host frames. Rounding both boundaries upward keeps the first marker out of the preceding frame. Node verified the complete block, CLAP the active part.

For stems sharing an origin, readThroughTail(rateHz, first, count) returns the same packet layout as read. It pads shorter voices with silence in transport copies only. The final host position must precede the longest end, though its right interpolation sample may be zero beyond that end. For undo, use a newer revision and the adopted requests and original-length PCM as the base. The table shows marker samples.

On the control thread reserve a strictly newer revision for every edit, including singer changes. A newer reservation invalidates earlier work even if its base is wrong. Stale prepare returns null. cancel or a newer edit makes commit return false. Only a successful commit swaps all stems. read returns independent OSTFPCM1 packets covering the common interval with interpolation neighbors. Keep the original host position. The local CLAP comparison uses marker PCM and blocks of 1, 257 and 512 frames. No live swap was tested.

With patches=True each stems entry contains header and payload. Decode payload to a Node Buffer. Pass held as a Map from voice IDs to prior PCM buffers. Pin the current review and each target PCM digest (afterSha256 by voice) independently of the received packet. The one-frame test above excludes headers and fixture encoding. receiveSelection returns a new Map or throws without changing held. Check the revision and singers again before swapping. Output remains at 48 kHz including the tail. The stdin test defines no transport protocol.

renderSelection is available only with verified prior stems and no blocked voice. It retains the checked inputs in memory. On a worker, exchange(voice, request) returns the engine reply including latency and tail. Even in solo, staging returns the complete cast keyed by voice with request, report and mono PCM16LE bytes at report.outputPcm. A closed review returns None. Validation and adapter exceptions propagate without returning partial results. Keep playback unchanged on failure. Before adoption recheck revision, sourceSha256, selectionSha256 and current singer bindings. The host controls publication.

Optional previous_render_dir points to a trusted local folder with numbered .request.json, .report.json and .wav files for every voice. On the control thread, match by voice ID and check the full prior request, PCM and applicable checkpoints. A mismatch aborts review. Without the folder priorVerified is false and ranges are estimates. With verified state, resume replaces through the tail after reuse.render checks the overlap. Keep the same snapshot until rendering. A local digest cannot authenticate a sender.

With either pinned offline-selection/1 pair, selectionImpact compares the full cast even in solo. An omitted side uses the base IPA policy. Read changedPhonemes in hostRateHz and render (context) and replace (PCM) in engineRateHz as startFrame plus frameCount. The synthetic window example above includes 1440 frames of lookahead. Check blocked first and stop that voice if true. Before using unchanged or window, verify the prior PCM and receipt against previousRequestId and the same score and policy. Otherwise use full including the release tail. Review produces no audio.

Pass offline-selection/1 bytes and their SHA-256 together. Supply capabilities and bindings for the full cast even for a solo read. Invalid or stale selections raise ValueError before any block is returned. appliedAlternatives covers the batch. Selected lyrics, symbol spans and diagnostics reflect it. prepareSelection appends new confirmations to the retained rows. Each block carries selectionSha256 and selectionRendered=False because this operation leaves PCM untouched. Omit both inputs if recovery retired every row.

Use the same inputs as inspect_saved_selection after a conflict. Supply only confirmed changes. replacements uses current selectionId and symbols. For no-current-issue only, retirements uses voiceId, unitId and the saved selectionId without symbols. Each conflict requires exactly one decision. Missing, stale, extra or duplicate decisions raise ValueError. The host receives reusedSelections, retiredSelections, a rechecked report and rebuilt payload bytes in the original row order. Retiring every row yields payload=None and status no-selection. Check blockedVoices separately. No file or audio is changed.

Recheck saved bytes without a held take or engine process. Supply independently pinned SHA-256 values for the current score, IPA policy and saved batch, trusted capability replies and expected bindings for all voices. language_policies is optional. Invalid inputs raise ValueError. current means the selections still match. Check blockedVoices and voices for remaining pronunciation issues. conflict returns recovery without applying any row. Reusable rows need a new batch. A score byte change can invalidate both voices. This checks neither installed assets nor audio quality.

Singer reviews provide prepareSelection(selections=rows). Submit a nonempty list of confirmed rows once per voiceId and unitId, using the selectionId shown at confirmation. Returns UTF-8 JSON bytes for the whole batch (up to 65536 bytes), or None if the review expired. Invalid input raises ValueError. For stale or unavailable choices the exception report lists conflicts and recovery.reusableSelections. Nothing is applied. Recheck the payload using negotiate.run with inspect_only=True and apply_ipa=payload against the current score, policy, bindings and engine capabilities before rendering.

include_issues=True adds offers keyed by voiceId and unitId for visible issues. Each alternative is a complete authored IPA sequence for the unit, even when the block covers only part of a vowel. No alternative means an empty list, null selectionId and a noAlternativeReason such as explicit-timing or language-inventory. Reading never applies a choice. After confirmation, recheck offline-selection/1 with the current score, policy and singer before rendering. The 48 kHz inspection rejected an old selection after a singer switch.

Issues include the original text and pronunciation plus the selected startTick and endTick. sourceEventId is the retained ID or null after repartitioning. sourceOverlaps lists original events whose half-open tick intervals intersect the selected event. This describes timing only. Each source keeps its note, notation, symbol and full host-frame range. offset and frameCount cover the intersection with the visible issue in this run. Outside that slice they are null and 0. Use timingChanges for the complete partition.

include_issues=True requires singer review and adds issues by voice to each pitch run or directly to readSpan. The default is False. Non-boolean flags and missing singer review raise ValueError. Each selected event has one row combining codes for incompatible phonemes, language restrictions or no-compatible-candidate. checkedSymbol is the symbol checked during preflight, even if no candidate was selected. startFrame and exclusive endFrame cover the whole event at the host rate. offset and frameCount cover only the overlap within one run. An empty list applies only to that run. Consult singerReview for the whole voice.

For singer review put sdk/python/src and examples/sdk/offline-singing on PYTHONPATH. Supply pinned IPA choices, trusted singer_caps replies and independent singer_bindings for exactly the selected voices. Optional language_policies use singerBinding and ipaByLanguage per voice. Identity mismatches raise ValueError. No engine runs during review. candidateRank starts at 1 and applies to the entire unit. Without capabilities pendingSinger remains true for ranked choices. With no matching sequence, pendingSinger=false and both symbol and candidateRank are null. singerReview.blocked per voice covers all units, including unsupported events outside the window. Check diagnosticRateHz for diagnostic positions. Comparison PCM remains readable. This does not verify how the PCM was produced.

include_lyrics=True also requests pitch. read adds lyrics to each pitchRuns entry and readSpan puts lyrics on the block. Each voice has copies of overlapping units, authored phonemes and selectedPhonemes before engine substitutions. unitId links text, pronunciation and phonetics. noteId can identify a future note during its consonant. Absolute startFrame and exclusive endFrame retain full event timing. offset and frameCount describe only the overlap within one pass. language is null without an explicit choice. Ranked choices awaiting singer capabilities have pendingSinger=true and symbol=null. The default is False. Non-boolean flags raise ValueError.

read(include_pitch=True) adds pitchRuns for the block. Up to three runs describe an initial fragment, full cycles and a final fragment. Each run starts at absolute startFrame and contains one pass of pitch per voice, using the readSpan pitch format with offsets relative to the run. repeatCount includes the first pass. For cycle i from zero, add run.offset + i × frameCount to each part offset to locate the note in the returned PCM. Only score data repeats here. PCM already includes every pass and any fades. Omit the flag for the original block.

readSpan(include_pitch=True) adds pitch by selected voice. Only overlapping note gates appear. Each part gives noteId, midi, block-relative offset, absolute [startFrame, endFrame), curveId, interpolation and points (absolute frame, cents relative to midi). Step and linear curves retain interior points and sampled endpoints through endFrame−1. Outer values hold. No curve means a null ID and zero cents. The score describes targets before engine gestures. Actual audio pitch was not measured. The flag defaults to False and requires a boolean.

symbol_span selects one explicit symbolIndex across notes. Omit cues for active and held only. span.startFrame, endFrame and parts cover the full symbol. visibleStartFrame and visibleEndFrame delimit its intersection with one playback pass, with exclusive ends. occurrence counts nonempty visits from zero, including a partial first pass. A wrap starts a new visit. span.offset and returned block offsets refer to the parent window. visibleParts and readSpan use offsets from the visible start. readSpan keeps the parent gains and all selected stems. Missing visits and out-of-range reads raise ValueError. Expired reads return None.

For a vowel held across notes, selectedSymbol replaces id with unitId, noteId and a zero-based symbolIndex into selectedSymbols. The voice and explicit ipa-choice/3 assignment distinguish repeated vowels and the early consonant. resolvedSymbols lists only these cues with their zero-based cueIndex, voiceId, unitId, noteId, symbolIndex, symbol, eventId and absolute [startFrame, endFrame) before loop repetition. Missing or ambiguous assignments raise ValueError. Tested with constant PCM at three rates and a 48 kHz engine preflight.

Supply both ipa_choices (bytes, up to 65536) and ipa_choices_sha256 for selectedPhoneme. phoneme always addresses original IDs. A removed ID never aliases its replacement. The host binds the score, policy and PCM to one revision. With a policy the result adds ipaChoicesSha256 and timingChanges for selected voices across the score. sourceEventIds and sourceFrames describe the original partition, eventIds and frames the selected one at rateHz. A stale pin, invalid timing or missing ID raises ValueError. Tested ipa-choice/2 with DC markers at three rates and a 48 kHz reference engine preflight. Later engine substitutions are outside this lookup.

prepare_score_review replaces switches with cues, original score bytes and a SHA-256 pin supplied by the host for this revision. The host binds PCM to that score. Uses the Python SDK internal offline projection subset with authored IDs only. Each selected voice’s note or phoneme start or exclusive end triggers a fade across all selected stems. occurrence counts visits from the window start, starting at zero. length counts output frames. The clock rounds once at the host rate. Returns sourceSha256, revision, rateHz, switches and read, or None after expiry. Stale pins, unknown edges, unreachable or overlapping fades raise ValueError. Table measured with DC markers and stub delivery.

Omit switches or pass None to keep the original pair only. A list or tuple of 1–256 ordered, non-overlapping (offset, length) pairs adds preview, one read-only f32le view per selected voice. Each fade alternates active and held, starting from active. Offsets count output frames from zero across loop wraps. Length includes both endpoints (at least two frames). At local frame i the destination weight is i/(length−1). All voices use the same weights after RMS matching. Adjacent fades are allowed. Invalid plans or fades outside the window raise ValueError. Preparing this extra buffer costs one more window per voice and does not approve the edit.

For variable offline blocks, prepare_review_blocks accepts the review_matched arguments. It holds the entire matched pair in memory and returns a reader. Call read(offset=…, count=…) with a zero-based output offset and a positive frame count within that window (ValueError otherwise). offset and nextOffset identify repeated passes even when absolute startFrame and nextFrame wrap. Gains and input RMS cover the whole window. active and held supply read-only f32le memoryviews per voice. Preparation and reads return None for expired reviews. Drop old views after a decision. Reads allocate objects and lock briefly.

For offline A/B comparison, review_matched takes the review_pair arguments plus peak_limit (default 1.0). It returns the same layout with scaled copies. activeRms and heldRms pool all selected samples before scaling. Each take shares one gain across stems to match the quieter RMS (matched). If silent-active, silent-held or silent-both, skip matching. Both takes then share any extra attenuation needed for peakLimit, the per-stem sample ceiling rounded down to f32. Use one window for the whole comparison. Separate windows can change gain. This does not limit the sum or measure perceived loudness. Invalid limits outside (0,1], below f32 range or nonfinite samples raise ValueError. Expired review returns None.

review_levels takes the same arguments as review_pair and returns the same clock and revisions with voices replacing the two PCM maps. changedFrames counts unequal sample values, including repeats. firstChange, lastChange and peakPosition give zero-based output offset and absolute host frame, or null if unchanged. peakDifference is the maximum absolute sample difference, with ties going to the earliest output. activeRms and heldRms use linear amplitude over the entire window. rmsDeltaDb is 20 log10(heldRms / activeRms), null if either is silent. Nonfinite samples raise ValueError. An expired review returns None. These are signal measurements only.

Before deciding, call review_pair for a held revision. It returns baseRevision, revision, rateHz, startFrame, frameCount, nextFrame, looped, format and two ordered maps of unscaled mono f32le bytes (active and held). Omit voice_ids for all voices. Use the prepared rate and 1 frame to 60 seconds. By default the read is linear with silence outside the track. looped=True follows the playback loop. A bad rate, range or selection raises ValueError. A stale or resolved hold returns None, including during copying. The snapshot does not change playback or approve the take. Offline only.

Optional review_limit uses the same linear PCM units as max_increase. Zero here is a test setting. A step increase strictly above the limit or a nonfinite seam sample holds the entire group. Equality passes. Only touching jobs on one voice are checked. Without a limit the normal switch remains automatic. A held group waits indefinitely while the active take repeats. Changing the display threshold leaves reviewLimit and the hold unchanged. resolve_review takes a boolean host decision. True schedules the next wrap and False discards the group. The method returns False for stale or repeated decisions. Offline only.

For begin_edits, query an active or pending revision. None means unavailable. An empty seams list means no touching jobs on the same voice. frame is the first absolute host frame of the right job. leftPublicationId and rightPublicationId identify both jobs. baseStep and editedStep are absolute sample differences across this frame before and after editing in linear float PCM units. increase = editedStep − baseStep. A strict excess over the finite nonnegative max_increase yields step-increase. A nonfinite sample yields nonfinite-sample and null for unavailable measurements. Invalid thresholds raise ValueError. This snapshot neither changes playback nor predicts audibility.

Set joined_fade_frames=N on begin_edits to join all touching intervals per voice across jobs. The first and last N host frames of each resulting run blend with the base take. A one-frame gap keeps the original sample and separates the fades. Each run needs at least 2N+1 frames. Use a nonnegative integer and omit per-job fade_frames or set it to zero. Invalid lengths raise ValueError before replacing a reservation. Internal seams use the delivered PCM directly. No phase matching or loop-wrap fade.

Reserve two or three edits together before dispatch. Each dictionary uses the begin_edit arguments except revision and base_revision, which are shared. Use unique publication IDs. Ranges on the same voice may touch or fill gaps between other ranges. Even a one-frame overlap on that voice raises ValueError before replacing a reservation. Different voices can overlap in time. By default, fades and join_adjacent apply within each job. Each callback takes the host file, digest and output directory. True accepts that part only. Duplicate or obsolete callbacks return False. Until every part passes, the active take repeats. All changes switch together on the next wrap. A validation exception, cancel or a newer reservation discards the group. No automatic timeout. Offline reference only.

To change selected voices at the next loop wrap, pass the currently playing revision as base_revision and a higher revision for the edit. Reserve before dispatch with the exact publication ID, ranges, voice IDs and state and archive hashes. A stale base raises ValueError without cancelling a valid reservation. The one-use callback returns True when queued, False if superseded or cancelled. Read or validation failures raise and keep playback unchanged. Only the requested intervals are replaced. Fade lengths refer to edit edges. Loop wrap itself remains a direct switch. A new reservation supersedes an unplayed edit. Offline only.

Keep the frozen requestedRanges and publicationId from prepareRanges with the host before dispatch. Pass them as requested_ranges and publication_id to receive_selected, receive_tracks, receive_placed or PlacementTarget.begin. These checks are optional for existing callers. Each of 1–64 ordered, nonoverlapping ranges uses integer rateHz, startFrame and frameCount. The rate, order and exact boundaries must match before PCM reads, even with join_adjacent. Extra track margins are allowed. A mismatch raises ValueError. PlacementTarget copies the request when reserving.

For partial edits pass the publicationId reserved by prepareRanges to PlacementTarget.begin before starting the job. Direct receive_placed also accepts publication_id. Keep the ID separately from the result. A mismatch raises ValueError before reading PCM and consumes the callback. Cancelling during a read prevents application and returns False when verification succeeds. Omitting the ID keeps the earlier receipt checks without distinguishing repeated jobs. Voice selection is separate from job identity.

For repeated renders call prepareRanges on the player returned by replace. It copies the ranges and reserves the existing publicationId (lowercase UUID v4). Before start, send this ID separately to the trusted receiver as publication_id. A mismatched report raises ValueError and consumes the callback. Omitting the ID keeps the original input-only identity check. A cancelled, superseded or reused reservation returns null from start. Preparing alone does not interrupt an active render. Use one full range for loop delivery. Keep each reservation with its own job.

For a complete replacement from files, call begin_delivery before dispatch with the state and approved OSTFP hashes held by the host (64 lowercase hex digits each). None for the archive requires a null storedProjectSha256. Keep the host snapshot digest separate from the output folder. The one-use callback checks both input identities, a single range matching the entire prepared track, the receipt and requested PCM outside the playback lock. A mismatch raises ValueError and leaves playback unchanged. Superseded results return False. True schedules the next wrap. Identical input hashes do not distinguish separate runs. Keep the correct snapshot with each job.

Call begin(revision=…) before dispatch. It invalidates earlier queued and outstanding work. Keep its one-use callback with that job and pass the complete prepared take from that job only. True queues it for the next wrap. A late, cancelled or duplicate completion returns False. A non-increasing revision or incompatible take raises ValueError. A failed completion consumes the callback. While waiting, the active take repeats. cancel invalidates current work without stopping the worker. Reads and completion use a lock. Prepare PCM outside it. Offline only.

Use LoopTakes in an offline host with two prepared receive_tracks results. Assign increasing nonnegative integer revisions up to 2⁵³−1 before dispatch. queue accepts a newer take with the same rate, start, length and voice IDs in any order. Incompatible takes raise ValueError. Old or duplicate revisions return False. cancel removes a queued take and retains its revision limit. For asynchronous jobs use begin before dispatch. At the next wrap all voices switch together. read_into returns the next frame and its active revision even if the block ended exactly at the wrap. No crossfade.

Use read_loop_into with the same buffers and rate as read_into. It returns the next absolute host frame. Pass it as start_frame for the next call. The loop is [loop_start, loop_end) in nonnegative frames. A lead-in plays once. Starting at the end wraps immediately. Multiple wraps per block are allowed. Frames outside the prepared track stay silent. Empty or reversed loops and starts past the end raise ValueError before writing. This is a direct wrap without a crossfade. Offline Python only.

Build TrackBlocks from receive_tracks. Each read_into uses an absolute nonnegative host frame and the prepared rate. Pass a distinct bytearray per voice ID with at least 4 × frame_count bytes. The first frame_count samples are filled with mono f32le, including zeros outside the track. The tail stays unchanged. Return value counts frames overlapping the track, including internal silence. Seek freely. Invalid rates, sizes or buffer sets raise ValueError before writes. Offline Python only, no file reads during playback, temporary allocations remain.

For new host tracks use receive_tracks with the same voice and receipt rules as receive_selected. The result is one dictionary with rateHz, startFrame, frameCount, format and stems in requested ID order. Place each mono f32le buffer at startFrame. Gaps and margins contain zero samples. Use a nonnegative absolute start and 1 frame to 60 seconds at the delivery rate. A rate mismatch or a range extending outside the destination raises ValueError. The host creates the actual tracks.

For a new track without a base take, receive_selected returns an ordered list of host ranges. Each range carries absolute startFrame, frameCount, rateHz, format and stems in cast order (mono f32le bytes per ID). Preserve gaps. Supply a nonempty list or tuple of unique cast IDs and a host snapshot with receiptSha256. Selective exports require the exact set. Full exports allow a subset and skip unrequested PCM. Only the requested audio is verified. Missing files raise OSError and invalid selections or PCM raise ValueError. No partial list is returned.

The optional fifth argument of writePublishedWindows selects PCM files for transfer. Use a nonempty array of distinct cast IDs. The host snapshot and receipt both carry deliveredVoiceIds in cast order. File indices keep their original positions. Pass the same set to PlacementTarget.begin or receive_placed via voice_ids. A mismatch fails before publication. Plain receive requires a full export. Omitting the fifth argument preserves full delivery. All voices still render and their metadata stays visible. Only selected PCM is read for a selective export. Counts exclude JSON.

Pass voice_ids to PlacementTarget.begin or receive_placed to choose which stems to apply. None selects all. A nonempty list or tuple of unique known IDs is copied at dispatch. The receiver still verifies all delivered voices. For independent local PCM edits use replace_voices with a nonempty dict of existing IDs and full immutable PCM buffers of unchanged length. It preserves disjoint edits even during verification. Editing any selected voice invalidates the whole pending job, including on undo. Invalid selections or edits raise ValueError. Use replace for shared timing, score or routing changes.

When a host splits one edit into several parts, set join_adjacent=True on PlacementTarget.begin or receive_placed. Within one verified delivery, touching parts then share a single fade pair and the 2N+1 minimum applies to their combined length. Even one unselected host frame starts a separate edit. The default False keeps per-part fades. The flag must be boolean. Original receipt parts remain separate in receive.

For each range, fade_frames=N sets both edges in host frames. Zero preserves direct replacement. For N>0 the incoming weight at distance d from the nearest endpoint is sin²(πd/2N) until d=N, then 1. Base weight is the complement. Noninteger or negative N, fewer than 2N+1 frames, or nonfinite base samples in a fade raise ValueError. Both rates passed with N=32 and 128. No phase alignment or listening assessment.

Use one PlacementTarget per take. Serialize begin() with job creation. Call replace(rate_hz=…, start_frame=…, stems=…) for shared edits and undo, or cancel() to invalidate pending work. A newer begin() supersedes the prior job. The one-use callback returns True only after applying all selected voices, False for stale or duplicate results. Validation errors raise and consume the callback. Read the current revision and stems via snapshot(). Offline only.

The host chooses the base take. Supply equal-length immutable bytes per voice (mono float32 little endian, up to 60 seconds) and the absolute start in host frames. receive_placed requires a pinned receipt, checks the whole batch, and returns a new dict in the input voice order. Commit only if the base is still current. The selected frames come from the incoming take. Gaps and edges stay byte-identical. The default is a direct replacement. On Windows x64, two three-voice takes with matching tickets at both rates passed with reversed target order. Wrong folder, rate, position, voice set and length were rejected. Earlier snapshots remain readable via receive.

writePublishedWindows requires the original in-process batch from renderPublishedWindows and an existing parent directory. It checks the native receipt saved at render time, creates a new directory and writes receipt.json last. Keep expected (UTF-8 host JSON bytes) and its sha256 separately. The host snapshot now includes receiptSha256, binding the exact receipt and its per-voice PCM hashes. Python still accepts earlier host snapshots without this additional check. Both directions of a folder swap were rejected, as was replacing the lower stem and its hash together. The host owns successful exports. For trusted offline processes only.

publishWithSources adds publicationId to the report and each group, plus requestIds by voice to the report. Retain the expected report and host ranges separately. One range per group, including for noncontiguous selections. renderPublishedWindows validates the whole delivery before launching CLAP and returns outputs and a JSON receipt. receivePublishedWindows returns the ordered outputs or throws on mismatch. Python receive returns ordered voice maps and independently checks both clocks. File indices start at zero. Repeated 44.1 kHz results matched for three voices, 5512 frames each, and two isolated frames. IDs and hashes detect mix-ups within a trusted offline workflow. They do not authenticate a sender or enforce single consumption across processes.

report.intervals lists final accepted fragments in delivery order. Each entry has a connection-local ticket and separate transport and pcm objects with rateHz, startFrame and frameCount. Preserve gaps and interpolation neighbors. Whole retries replace discarded fragments. Both source changes appear in changes in voice order. Swapping the missing bank both ways during a split request produced identical CLAP output for three voices. A denied lower voice left delivery history intact.

publishWithSources(consume) shares the one-use gate with publish. The synchronous consumer receives the result and a report with stateSha256, storedProjectSha256 (null for all-local), voices (voiceId, route, source) and changes (voiceId, route, from, to). Local includes reused synthesis. Changes compare with the last successful delivery. Throwing consumes the attempt without advancing history. After recovery, a newly stored voice requires retryOnBankLoss and must pass storedVoiceIds. Missing opt-in reports bank-loss-opt-in-required with voiceId and route. Windows x64 CLAP 44.1 kHz output matched across stored and restored playback for all three stems.

cancel() suppresses pending delivery and lets in-flight replies drain. A transport loss reported during that drain still permits recovery. Cancelling an unfinished recovery allows another explicit recover with a separate connection. A newer seek may use the replacement immediately, but the original bank loss policy still applies until the first successful publication. Retired players cannot cancel delivery on the current connection. The host closes unused workers.

After a transport loss, recover(worker) reissues the last synchronously delivered request on a host-provided connection. It returns a promise for the usual one-use publication, or null if superseded. The score, approvals, voice permissions and original clock anchor stay fixed. A newly stored source requires retryOnBankLoss. A wrong archive, a denied voice or no delivered request rejects. A failed recovery can be retried explicitly with a valid connection. A sparse delivery restores only its ranges. No automatic spawning or audio-thread recovery.

Use a separate host-spawned child with three pipes for each concurrent connection. openWindowWorker(child, timeoutMs = 180000, startupSignal) resolves to hello, nextTicket(), exchange(request) and close(). The timeout covers greeting and each request separately. The signal covers startup only. A failed exchange closes that connection. Await close() even after replacement. Closing during an exchange cancels it. A stalled Python worker was terminated during the replacement request and after acceptance before publication in separate tests. No automatic retry or audio thread guarantee.

One destination per playback target. replace checks the handle, state and project pins, score and greeting before retiring the previous session. A rejected replacement preserves the current session. Give each concurrent binding a separate serial connection. The host owns process shutdown. render, renderRanges and reclock return promises for a one-use publication or null when superseded. publish(consume) calls a synchronous consumer once and returns true. Reuse, a newer request, cancel, replacement or close returns false without delivery. Already delivered audio remains under host control. Windows x64 reference host only.

On first load the Node reader checks size and reads from the same open file. Each warm request verifies the entire OSTFP once for the group using a 64 KiB Python buffer. The 4,000,000 byte limit includes an additional EOF check at the boundary. Replacing the final byte during a sparse batch rejected the batch before further synthesis and evicted the archive cache. Restoring the approved file reproduced the original packets. Counts cover application reads only, without disk or latency measurements.

The serial hybrid worker keeps decoded immutable PCM and compact metadata for one approved archive. Each hit checks the project digest, cache identity, metadata, ordered stem lengths and bytes, and requested bounds. A bank digest mismatch evicts its assigned local stems. The reported payload excludes Python objects, digests, live PCM and checkpoints. No latency or total memory measurement.

The isolated hybrid worker validates each stem and skips the unused mix. It reuses the decoded stored stem within the request. The lower voice used the archive. The lead and middle retained 925,920 PCM bytes combined across all four requests, excluding metadata, checkpoints and archive data. Counters measure work, not elapsed time or total memory. Mixed output still uses the mixer.

renderRanges(rateHz, ranges) requests selected intervals directly, including before the first render. Supply 1–64 ordered, non-overlapping absolute host intervals within the approved archive. Positive lengths only. Total source limit 2,880,000 frames including interpolation neighbors and 11,520,000 voice frames. Each range gets a separate ticket. The promise returns ordered groups with transport or null on cancellation or supersession. Invalid input fails before dispatch. An unauthorized stored voice or a change between local and stored sources rejects the batch without a whole-span retry. The reclock anchor remains unchanged. Measured request spans and native outputs only. Engines may still compute or cache whole phrases.

Use renderReclock options for the complete approved group. Supply 1–64 ordered, non-overlapping ranges in absolute host frames, with positive integer lengths. Each part uses only its required source samples from the verified worker packets, including interpolation neighbors. The returned array contains one renderReclock result per range in order. Gaps are skipped. Invalid input or a native failure throws without returning a partial batch. Five joined parts and two isolated frames per rate matched whole output for three voices. Offline, one host invocation per part and voice. This saves output processing only, not synthesis.

The optional Windows x64 bridge takes a trusted directory containing host.exe and voice.clap. Supply expected coordinates and approvals independently. It rejoins receipts, compares all source bytes with the approved archive, checks voice permissions, then isolates each voice on the native bus. Returns rateHz, startFrame, frameCount, format and stems (Map by voice ID). Errors throw before any set is returned. Two or three voices, 1–512 frames per block (default 257). Measured three voices with one stored lower part and 70,515 matching float samples. Linear interpolation, one process per voice, offline only. No antialias quality or listening evaluation.

After an accepted render, reclock(rateHz, maxFrames) requests the same time span at 44100, 48000 or 96000 Hz. Both boundaries round up from the last accepted explicit render using integer ratios. A rejected seek leaves that span intact. The promise resolves to the usual group plus transport (rateHz, startFrame, frameCount), or null if superseded. A missing span, empty mapping or more than 64 fragments rejects. maxFrames is a positive host frame limit per initial fragment. A permitted whole retry can exceed it. PCM stays at 48 kHz. The host example does not resample.

Persistent sessions snapshot storedVoiceIds at creation. Pass the same option on host for renderWindows and renderWindowsWithReceipts. Availability can change after startup, so each verified reply controls acceptance. A denied fragment ends the group before another request or retry. A denied seek leaves the previous accepted source history intact. The same connection can continue after restoration. Direct archive reads remain independent.

The host can restrict reviewed OSTFP playback per voice with storedVoiceIds. Omit for existing behavior or pass [] to require fresh sources for every voice. The list is copied at entry. Use unique, nonblank cast IDs. Unknown IDs fail at cast inspection. A disallowed missing bank stops dispatch. Late changes can incur work, but a disallowed stored receipt rejects the whole group with diagnostics (stored-voice-denied, voiceId, route). Archive validation and retryOnBankLoss still apply. Windows x64 Node and CPython, two pitch edits across a tempo change. 96 kHz addresses the timeline only.

On reconnect, retryOnBankLoss defaults to false. Enable it only when the host authorizes newly missing voices to use the approved archive. Changes in startup registration appear in recovery.bankChanges when present, with voiceId, route, from and to. Check windows[].receipt.voices for the actual source. A wrong bank pin or project digest still rejects the group. The /4 test matched both 18000-frame packets after loss and return.

For a dedicated offline group, launch() synchronously starts a new trusted child with three pipes. The helper owns it. timeoutMs applies separately to startup and each exchange (default 180000, close limit 5000 ms). reconnect defaults to false. When enabled, transport loss permits one new worker and restarts the full interval. The approved score, plan and archive stay pinned. recovery reports reason, phase and lastTicket or null. retried describes the separate source-change retry. AbortSignal cancellation, wrong tickets and content refusals reject without reconnecting.

Use one serial connection per session. render(rateHz, firstFrame, counts) returns the grouped result or null when cancelled or superseded. cancel() drops pending output. The worker may finish its current request. Only the latest queued seek starts after that reply drains. A second source change rejects the group. A transport error or wrong reply ticket closes the session. The host owns the exchange timeout and worker shutdown. close() cancels pending output and prevents new requests.

The Node archive handle accepts 1–64 adjacent windows on the control thread. renderWindowsWithReceipts returns a promise for joined 48 kHz packets, accepted windows (packets and receipt) and retried. A source change may trigger one whole-range retry. Only its final window survives. A rejected fragment or retry rejects the promise without partial output. The /5 test matched 6000 source frames per voice at a 96 kHz transport rate and also used the original renderWindows at 44.1 kHz. No device resampling was measured.

Read error.diagnostics after a refused seek. The stored-project- prefix marks a project-wide failure without a voiceId. Suffixes missing, unavailable, too-large, digest-mismatch and rejected mean absent file, read failure, over 4,000,000 bytes, different digest and reader refusal despite matching bytes. Request 14 reported the bank first. After removing that file, request 15 rejected the changed OSTFP. Keep the original approval, restore its bytes and retry with a fresh ticket. Request 17 checked replacement at the same path and size after a cache hit. No refused request returned PCM or advanced source history.

With two separate bank files the first seven requests went from five render calls to three. All three voices matched the original [34000,40000) window at 48 kHz across the tempo change. The reviewed hybrid cache retains at most one local stem per voice, including absent banks. While a file is missing only the verified OSTFP supplies that voice. Reuse requires its return with the pinned identity, same command and exact job. Request 11 returned no PCM. The worker discarded the middle stem and decoded archive. After removing the wrong file, request 12 verified the archive again and needed zero renders instead of two. Restoring the pinned file required only the middle stem.

Use one createSeekSession(score, hello) per connection. prepare(ticket, rateHz, firstFrame, frameCount) requires increasing tickets and supersedes a pending seek. cancel() discards its reply without stopping the worker. accept(reply) consumes the request once. Only verified windows advance source history. The first sets a baseline. Later changes contain voiceId, route, from and to. Cache hits remain local. Each accepted 48 kHz window matched the approved 18000 frames per voice. With --reuse-hybrid the reviewed take now needs three render calls across these six requests, down from five. A live stem can cross a route change only for the same approved archive, score, cast, edits, review, engine command and exact voice job. The worker still verifies the archive and compares local PCM before mixing sources.

The Node archive handle now offers seek.acceptWithReceipt(reply) alongside seek.accept(reply). It returns packets and a receipt together after checking all stems. A false stored source or a PCM mismatch throws. The table measures the /4 batch with a missing guest bank and hybrid reuse enabled. The last row checks source samples and the 96 kHz transport interval only. Device playback and resampling were not tested.

The Node host example bakeReviewedTake(python, {request, reply, held}, voiceOrder, options) returns score bytes plus state and project, each with bytes and sha256. Supply held packets for references. Run off the audio thread with local engine files and the built TypeScript SDK. It renders the full score and independently verifies the reviewed interval before returning. Missing inputs or mismatches throw. A verified archive permits explicit playback without a worker. Automatic fallback requires confirmed registered bank loss. Recheck resources separately before resynthesis.

The Node host example retryCastSingers(candidate, report, hello, ticket, changes) returns one preflight request for a nonempty list of distinct refused voices. Each entry uses the same input revision and the retryCastSinger fields. A bad entry rejects the entire list. When changing one voice at a time use the latest candidate and report. Render only after all voices pass. Two fresh workers returned identical 48 kHz PCM for both paths in [90000,108000).

The Node example retryCastSinger(candidate, report, hello, ticket, change) returns a new preflight request after a language or phoneme refusal. Supply a pinned profile, a newer ticket, the current selection and a registered replacement with its language policy. Stale input, an unrelated voice or an unchanged selection throws. Resolve notation or ambiguous language separately. Keep the active take until the new render passes. The comparison checks PCM equality, not cache reuse.

The Node 24 host example retryCastNotation(candidate, report, ticket, edit) returns a fresh preflight request. Only unmapped-token and unsupported-notation qualify. Supply one explicit IPA token and a newer ticket. A stale score digest, unrelated event or empty token throws. Only the selected event loses its namespace. JSON is reserialized and the original remains available for undo. Repeat for outstanding errors. The worker checks singer support again before rendering.

[Run the Python check](../../../../../../examples/sdk/offline-singing/check_cast_preflight.py) to pass all 45 local X-SAMPA tokens to the Node receiver. This checks conversion only. Unknown tokens and namespaced notation stop before timing resolution. Each offending event needs one diagnostic with matching trackId, clipId and performanceId. Other voices remain unchecked.

[Node preflight](../../../../../../examples/sdk/offline-singing/cast_receiver.mjs) checks reported IPA against timed events, including the local X-SAMPA table. It requires each unsupported language or token once per event when a policy is supplied and notation resolves. [Manual edit](../../../../../../examples/sdk/offline-singing/check_cast_preflight.mjs) keeps “ah” and its reading, adds an English IPA candidate and changes lead A to i. Review the new score and inventory before rendering. The lower packet stays identical across frames [90000,108000).

The Node host reports error.pronunciationIssues in saved voice order. Use voiceId and eventId together. text and pronunciation come from the pinned lyric unit and are null if unavailable. Language and phoneme errors include the resolved note and a half-open interval in 48 kHz score frames. Notation errors may lack timing. Tickets 25–30 restore inventory declarations only. The unchanged take matches the cold render and export.

Preflight errors use the candidate routes. A pronunciation-blocked row links to error.checks[voiceId].diagnostics for event, lyric unit, note and frame interval. keepOnPronunciationBlock allows a verified language or phoneme rejection to leave the worker open. Both options default to false. The rejected attempt retains the active take. Correct the policy or restore pinned bytes and use two new tickets. The example measures a manually restricted Japanese IPA inventory.

keepOnBankMismatch: true keeps the connection only for a complete bank-digest-mismatch rejection verified during preflight or rendering. The run still rejects and the last accepted take stays active. Restore the original bytes before explicitly retrying. A different registration needs a new worker. The /4 and /5 tests changed bytes without changing size. On restoration two affected voices rendered again and the third reused its prior PCM.

Use one serial worker per editor and registration set. openRecoveryWorker(session, child, timeoutMs = 180000, startupSignal) owns the child. run(ticket, {change, renderTicket, timeoutMs}) returns Promise<boolean>. The worker deadline caps each exchange. Overlap, retry and onMissingBank options are rejected. By default, after an in-flight cancellation, rejection or registry change, open a new connection. Always await close(). The fixture counts synthesis requests separately from capability checks. The same PCM and saved JSON were verified against a fresh process. This is an offline test, not a latency measurement.

With --state-reuse, the worker advertises stateReuse = ostfpcm1-sha256/1. Only the render request can include knownStates for unchanged voices. In the tests above the worker returned stateSha256 for middle and lead and full state for lower. Both saved JSON files matched the full-transfer path byte for byte. Each omitted packet was 12024 bytes before Base64. A new worker still rendered all voices. A wrong reference rejects the group.

When a reviewed /4 or /5 state has languagePolicies set to null, supply change.languagePolicies for every voice after reassignment. Missing or stale bindings reject before launch. An unsupported phone in any voice stops rendering at preflight. With existing policies only change.policy for the selected voice is accepted. The exported replacement contains the new review. Reopening it uses the new routes for loss and recovery. The fixture supplies manual IPA tables for ja, en, es, zh and fr.

A missing-bank or bank-digest-mismatch report must cover every voice using that registration. An incomplete report rejects before retry and preserves playback. omitted lists unreported voices in saved order. diagnostics retains the worker report. Separate registrations remain independent even for identical bank bytes.

Two independent bank registrations, /4 and /5. If the spare reports different resource issues at greeting or after rendering, both voices keep the previous playback source. The error carries confirmation.reported and confirmation.observed, each with phase, ticket, active and voices in saved order. Each affected voice has voiceId, route, status and optional fields. The original error is available as cause. A conflict never authorizes playback from the archive.

The pinned local worker rechecks selected file banks before publishing a completed region. With onMissingBank set to stored and one unused retry, a missing-bank error alone can request a fresh greeting. Only the same missing voices with matching registered digests authorize the stored group. An available replacement worker must render and pass normal checks. No spare, changed digest or inconsistent confirmation leaves the prior source active and rejects. A static retry greeting cannot confirm loss. The test removes the file after PCM calculation, before cache commit. No continuous monitoring.

Call refresh with a new ticket after each bank change. The host launcher must retain the registered route and expected digest even when the file is absent. With onMissingBank set to stored, recover and run return {mode:"stored",ticket,missing} for a matching registered absence at greeting, {mode:"local",ticket} after verified synthesis, or {mode:"superseded"} if cancelled. Stored selects the entire verified group before score dispatch. Unknown routes, changed pins and transport errors reject. No file watcher. Do not combine with a temporary recast. Omitting the option preserves the boolean contract. Seek tests compare 48 kHz source packets, not device output.

After a successful /2, /4 or /5 replacement, exportRecast() returns a copy of the state bytes and their SHA-256. It rejects pending requests and sessions without an active replacement. Keep both new digests independently. Baking needs matching local resources and settings. For /2 the serialized cast must match its saved digest. A failed bake can leave the separate JSON file. Stored playback requires neither Python nor a bank. Cold synthesis uses the original score and the replacement resources. Windows x64 tests compared both voices for 231480 frames on /2 and 5000 on /4 and /5.

For /4 and /5 with saved language policies, supply the replacement’s own IPA inventory by language. Reserve ascending preflight and render tickets per attempt. timeoutMs applies separately to each phase. A spare repeats preflight. Unsupported pronunciation returns error.checks before rendering. Exact saved timing and unchanged voices are required. The /2 example above has no review step. /3 is excluded. For a null policy map use moveVoice with the complete cast.

The first example auditions one voice temporarily in /2. Pass the exact saved current selection and an explicitly chosen registered replacement to recover or runner.run. Both routes must be available after the change. The host keeps its cursor. Each attempt checks the profile and bindings. The entire unchanged stem and its request ID must match before switching. A superseded operation returns false. Failure preserves the previous source. activeChange() returns a copy or null. Reset with useStored() or successful original recovery before another change. No archive rewrite, automatic substitution or transfer of edited /3–5 approvals.

On resource rejection, error.recovery identifies the attempt and the retained source (local or stored). The hello phase reports missing, unregistered or changed selections before sending the score. The response phase maps only missing-bank and bank-digest-mismatch diagnostics for distinct known bank voices to saved routes. Other errors keep their original details. No automatic substitution or retry on mismatch. Test 80 changes file bytes at the same path after greeting.

`runner.run()` keeps `OSTF_RECOVERY_STARTUP_TIMEOUT` and adds `startupStage` to the final timeout error (`queue` before launch, `hello` after launch while awaiting the greeting). While a child exits, only one launch may wait. A newer request or useStored() cancels the waiter (false) without waiting for that exit. A queued timeout uses the startup deadline and may trigger one spare attempt. In the IPC test both attempts expired and 32 requests were cancelled. None launched. Request 74 started after exit and matched both stored voices.

Offline Node example. Keep one runner per session. Only the host selects trusted commands and fresh tickets. Startup includes queue time. Response includes shutdown (separate close limit in ms). A replacement waits for the previous direct child to close. A failed exit rejects the reply and leaves stored playback available. Windows x64 verified 9 closes, peak 1. No descendant management or real-time DAW test.

Pass an existing greeting or a function hello(signal) that opens the connection and returns its greeting asynchronously. For a function, set startupTimeoutMs (integer 1–2147483647). retry.startupTimeoutMs inherits it unless overridden. Startup timeout raises OSTF_RECOVERY_STARTUP_TIMEOUT before score dispatch. Either startup or response timeout can activate the single spare. The host owns process cleanup. With a controlled 25 ms limit the test host terminated an unresponsive Python child and then started a spare. Only the spare received the score. The 30 s and 90 s example limits are illustrative.

Set retry.timeoutMs independently or omit it to inherit timeoutMs. Each timer begins at dispatch after the worker greeting. In checkDualRecovery, two Python processes ran the same engine and independently rendered both voices. The test withheld the primary reply (ticket 21, 15 ms limit). During retry (ticket 22, 90000 ms limit) the host read 257 stored frames, then 257 local frames after adoption. Both full 48 kHz packet groups matched the approved take. Releasing the first reply after useStored() did not change the source. These limits are test inputs. Startup time and different engine implementations were not tested.

The optional timeoutMs is an integer from 1 to 2147483647 per asynchronous exchange. Omit both options to wait without a deadline. By default only timeouts trigger retry. Supply a separate transport with its own greeting and a larger unused ticket. Registration and audio checks still apply. An exhausted timeout rejects with TimeoutError, code OSTF_RECOVERY_TIMEOUT, ticket and timeoutMs. The current mix survives. A newer request or useStored() settles the old wait with false. Forward AbortSignal to the transport for cleanup. It cannot interrupt synchronous code or force the worker to stop. Controlled 15 ms stalls tested retry, double timeout and late replies, without measuring device latency.

Use the verified handle from assessCastRecall and keep the cursor in the host. read(rateHz, first, count) returns mode, start, frames and 48 kHz OSTFPCM1 packets for the requested transport interval inside the saved audition. recover(hello, ticket, exchange) requires increasing tickets. It switches the group only after all packet hashes and bindings match. It resolves true on adoption, false on supersession and rejects an active failure without replacing audio. useStored() invalidates pending results and returns to the archive. This is control-thread work. In a two-voice test a stored read while awaiting Python and the next local read joined exactly. Source packets matched at 44.1, 48 and 96 kHz transport rates. Late completion tests used delayed replies. No device deadline or listening test.

Call on the control thread with independently retained approvals. A state or score mismatch throws. Pass null for an absent worker or omit both archive arguments. resources.voices lists route issues. resources.ready covers declared material availability only. playback.ready means the approved stems and saved packet digests were verified. Explicit playback uses handle.saved(). Automatic fallback also requires a registered bank with its expected digest missing locally and all other routes compatible. Eleven cases and two identity rejections passed. The test covered two voices and 48 kHz PCM, without a commercial DAW or listening test.

The separate --recall-rate probe passes prepared bank-loss and recovery results to GroupHandoff during simulated CLAP playback. The control thread publishes both players while the audio thread runs 257-frame blocks. At each rate above, on-time publication used a 480-source-frame fade. Late publication retained both previous players even after seeking back. The alternate lower singer makes a missed switch observable. Synthesis and archive checks precede the probe. No device deadline was measured.

By default, losing a bank between windows rejects the group. With host.retryOnBankLoss set to true, prepareTransportCast and prepareCast can retry the whole interval once when a pinned bank disappears and approved OSTFP audio is available. The retry must retain the archive, missing bank set, stored voices and render IDs. Unregistered routes, a second transition or a stale generation fail. Keep the previous group on failure. The transport test removed the lower bank after 257 frames at each rate above. Playback was stopped during replacement.

On the control thread, use contiguous host windows as for joinTransportCast. When the lower bank returned after the first 257 host frames, the receiver discarded the mixed sequence and requested the full two-voice interval once, including interpolation support. Publish only the requested host frames. A stale generation, incorrect archive approval or gap rejects the group. The CLAP probe matched full playback at all three rates.

Use prepareCast for automatic recovery on a control worker. Stable windows require no extra request. A single transition from approved recall to all local voices triggers one request for the entire span with a fresh ticket. The host reserves monotonically increasing tickets and checks the snapshot before and after the exchange and again at commit. A second fallback, a changed render ID, a stale edit or a damaged reply rejects the promise. Keep the previous group on any failure. The replaceGroup example swaps while processing is stopped.

For adjacent regions from one worker, pass the independently approved OSTFP SHA-256 as the fifth argument. Each reply using stored audio must match it. The archive, missing routes, missing banks and the source of each voice must stay fixed. Local cache reuse is allowed. On recovery, keep the previous group and request the entire interval again. The receiver trusts the local worker to verify the archive and its stems.

The table compares one run before and one after caching the verified reader response under --reuse-hybrid. The command measures the current implementation. The local Python host timed request serialization through validation of both decoded packets against reference PCM. This includes capability checks and archive I/O, excluding worker startup, fixture creation and plug-in playback. The lead used a local engine and the lower voice was stored. The first request started at frame 21000. The remaining columns give absolute start frames. Each seek still hashes the entire project and checks the cached bytes, score, cast, edits and interval. A changed file with identical size, corrupt cache and out-of-range slices were rejected. Results depend on machine load. Even the improved median exceeds the 200 ms slice duration.

For repeated seeks add --reuse-hybrid to --fallback and --hybrid. Update the receiver first so it accepts reuse.mode = reused for an available voice. Keep one serial worker per session. Each request still verifies the approved OSTFP, cast, clock, local capabilities and render identities. Only matching whole local stems can be reused. Missing voices always read stored packets. A successful all-stored or all-local request clears this separate cache. A failed verification returns no audio. The first render still covers the full stem. Only synthesis calls were counted, excluding capability queries and archive reads. No real-time latency claim.

The reusable Node receiver checks the host's outstanding request against a response before any plug-in state change. Pass a private copy of the latest request, a unique voice order and the independently approved digest when storage is used. The result is a new Map in host order. On error retain all active voices. Consume the ticket once in the host. The helper is stateless and expects a trusted local worker. It validates routing and packet shape, without authenticating PCM contents. Call it outside the audio callback.

The Windows x64 C++17 host used two CLAP example players at 48 kHz. It checked 983,520 output samples across the five passes below. A truncated lower packet during recovery kept the previous slice playable on both instances. This offline fixture hands off complete validated groups through temporary files. It does not test a commercial DAW or a running transport swap.

Use --hybrid together with --fallback to synthesize available voices and read only missing voices from the approved package. Without --hybrid the entire group still comes from storage on any absence. No new request fields are required. In the mixed path reuse.mode is full for a freshly rendered stem and stored for a saved stem. Verify storedProjectSha256 and the per-voice modes before adopting the group. Both paths require an identical score and cast. The worker checks capabilities, request IDs and sample timing for the complete group before rendering. If validation or synthesis fails, discard the result. With no local voices it reads all stems. By default a mixed request renders the full available voices before returning the slice and does not update the live cache. It cannot re-synthesize an edited score against stale stored audio.

The Node host checked the full 231480-frame lead and stored lower voice and a 9600-frame seek. It rejected an invalid approval and range in hybrid mode. The worker test independently traced the reverse selection and the absence of both engines. The first table covers the original default behavior.

A DAW can play an approved ensemble when another machine lacks a registered voice. Keep the project path and approval digest outside the score. The optional --fallback flag enables this behavior only for missing routes or files. Never take approval from an untrusted archive. A digest identifies bytes, not authorship. No automatic substitution on mismatched pins, errors or unsupported phones.

Use deliver(..., include_stems=True) with default edit settings. Keep the exact score and offline-cast/1 bytes. Alongside cast send optional castBytes (base64 of the original cast JSON). Both representations must agree. Without castBytes the worker uses its existing JSON serialization, so differing whitespace can prevent recall. This example requires an offline-cast OSTFP 2.0.0 project, ≤4,000,000 bytes compressed and expanded, isolated stems with request IDs, no extra edit settings, and an interval within the approved mix. A mix alone cannot supply isolated voices.

The worker uses the independent Node reader to verify the file, score, cast, edit settings, clock, stem hashes and reconstructed mix. By default it returns the whole stored group, including otherwise available voices. Check storedProjectSha256 against the approved value, unregistered and missingBanks for unavailable voice IDs, and reuse.mode = stored on each stem. Check the usual ticket, selection, source and PCM coordinates before adoption. Recheck registered files on subsequent requests. On a new machine omit unknown routes or pass the original --bank alias, local path and known bank digest. A missing file is omitted from the startup routes list. Use the saved cast for recall. Without --fallback existing behavior is unchanged.

Windows x64, Node 24.19.0, CPython 3.12.14 and locally built TypeScript SDK. Two 231480-frame stems and a 9600-frame slice starting at 35000 matched live PCM. Nine refusals cover incorrect bank contents or pin, outside interval, cast disagreement, changed cast, changed score, no fallback, incorrect approval and mix-only project. No commercial DAW, cross-machine deployment or listening test.

## ja

任意の protectLoop に、元のループの開始位置と終了位置（終了は含まない）をホストのフレーム単位で指定します。ホストは全声部の確認済み selectionImpact.loopEvents を保持してください。候補探索と advance では、元の区間外にある最も近いノートや音素の境界までしか広げられません。protection.edges で制約となった声部、イベント、音素に対応する歌詞単位の ID を確認できます。表の母音から始める場合、同じ歌詞の先行子音も区間外に保ちます。時刻の欠落や不整合は準備に失敗する原因になります。保護対象はスコア上の区間です。余韻や補間で隣の音が混ざる可能性は残ります。

maxIncrease を設定した advance を初めて実行する前に、suggestLoop(rateHz, loopStart, loopEnd, earliestStart, latestEnd) をホストのフレーム単位で呼びます。元の範囲を含め最大4,096組です。上限を超えたループだけを対象に、元の区間を削らず前後に広げます。各声部の測定値が増えず、警告の出た各声部で最大段差が下がる候補から、最大段差、追加フレーム数、開始位置の移動量の順に小さいものを選びます。該当なしなら candidate は null です。isCurrent() を確認し、採用する範囲を明示して advance を呼びます。表は2声部のマーカー試験です。ループ長が変わるため、隣の歌詞や拍位置を守れる探索範囲をホストが指定してください。

advance を実行する前に、旧版の折り返し、旧版から新版への切り替え、新版の次の折り返しで隣接するホストの float32 サンプルの差の絶対値を確認できます。任意の maxIncrease には0以上の有限な線形振幅を指定します。1声部でも増加量が上限を超えると、最初の折り返しで予約を終了し、全声部の旧版を返します。seamReport.blocked は真、switchOffset は null です。上限と同値なら通過します。オプションを省略すると従来通りです。例の0は試験値です。波形の補正や聴感の判定は行いません。

オフラインで折り返し時に採用する場合は prepareLoop(packet) を使い、返された advance に readVoiceLoop と同じ引数を渡します。switchOffset が null の間はレートとループ範囲を固定し、nextFrame から続けます。位置が飛ぶと例外になります。最初の折り返しで全声部を切り替え、以後は readVoiceLoop で読みます。switchOffset は旧版 previousRevision を使うフレーム数です。count と同じなら次のブロックから新版です。予約の取消・失効・採用後は advance が null を返します。切り替えは Node のマーカー試験で確認しました。CLAP の実時間切り替えとフェードは未検証です。

制御スレッドで readVoiceLoop(rateHz, first, count, loopStart, loopEnd) を呼びます。位置と長さはホストのフレーム単位で、開始位置 first は loopStart 以上、loopEnd 未満です。pcmF32LE は声部 ID 別のモノラル float32 LE バッファです。続きは nextFrame から読みます。新版の採用で以前の結果は失効するため、使用直前に isCurrent() を確認します。1回の上限は288万フレーム、全声部合計は1,152万サンプルです。表はマーカーで検証した発音時刻です。ループ全体を Node、折り返し後の音符開始から320フレームを CLAP で比較しました。クロスフェードと実時間のループ再生は未検証です。

声部ごとに PCM の開始位置が違う場合は、制御スレッドで readVoiceBlocks(rateHz, first, count) を呼びます。各出力をゼロで初期化し、body がある声部だけ body.packet（OSTFPCM1）をホストの絶対位置 body.first から body.count フレーム処理します。書き込み先は各出力の先頭から leadingSilence フレーム後です。表は音符の62.5ミリ秒前に上声の子音が始まる例です。テスト用 PCM で全区間を Node、音符開始から320フレームをローカル CLAP で検証しました。保存済み合成記録の照合には共通の開始位置が必要です。

開始位置が同じ声部では、制御スレッドで readBlock(rateHz, first, count) に0以上のホスト開始フレームと長さを渡します。出力をゼロで初期化し、body が null なら全区間を無音にします。それ以外は body.packets を絶対位置 body.first から body.count フレーム処理し、出力の leadingSilence フレーム目から書き込みます。前後の無音長はホスト単位です。開始と終了をともに切り上げることで最初のサンプルが直前のフレームに混ざるのを防ぎます。表はテスト用 PCM の結果で、全体を Node、処理区間を CLAP で確認しました。

開始位置が同じ声部では readThroughTail(rateHz, first, count) で長い余韻まで読み出せます。戻り値の形式は read と同じで、短い声部は再生用コピーだけに無音を補います。最後のホストフレームは最長声部の終了前に置き、補間に必要な右隣のサンプルが範囲外ならゼロを使います。取り消しは新しい版番号で、採用済みの要求と無音を補う前の PCM を基準にします。表はテスト用サンプルの値です。

歌手の変更を含め、編集ごとに制御スレッドで前回より大きい版番号を予約します。新しい版の基準音声が違っていても、古い予約は失効します。失効後の prepare は null、cancel や次の予約の後の commit は false を返します。採用に成功したときだけ全声部を切り替えます。read は全声部に共通する範囲から補間用の隣接サンプルも含めて OSTFPCM1 を声部別にコピーします。再生位置には元のホスト時刻を使います。ローカルの CLAP 比較ではテスト用 PCM を1・257・512フレーム単位で処理しました。再生中の切り替えは未検証です。

patches=True では stems の各声部に header と payload が入ります。受信側では payload を Node の Buffer に戻し、held に声部 ID から前回の PCM バッファを引く Map を渡します。現在の確認内容と声部別の復元後 PCM ハッシュ afterSha256 は、受信パケットとは別にホストが保持します。図の転送量は1フレーム変更時の音声部分のみで、ヘッダーと試験用の符号化を除きます。receiveSelection は新しい Map を返し、失敗時は held を維持して例外を返します。切り替え直前に編集の版と歌手を再確認してください。出力は余韻を含む48 kHzです。標準入力は試験用です。

全声部の前回データを照合でき、処理を妨げる問題がない場合にだけ renderSelection を利用できます。確認済みの入力はメモリに保持します。ワーカー上で呼ぶ exchange(voice, request) は遅延分と余韻を含むエンジン応答を返します。ソロ確認中でも全声部の request、report、モノラル PCM16LE のバイト列をまとめて返します。配置は report.outputPcm に従います。確認終了時は None、照合失敗や接続先の例外時は例外が呼び出し元に伝わります。失敗時は再生中の音声を維持してください。採用前にホストが revision、sourceSha256、selectionSha256、現在の歌手と音源の指定を再確認します。自動では切り替わりません。

任意の previous_render_dir には全声部の連番ファイル（.request.json、.report.json、.wav）を保存した信頼できるローカルフォルダーを指定します。制御スレッドで声部 ID ごとに前回の要求全体、PCM、必要な再開状態を照合し、不一致なら確認処理を中止します。省略時は priorVerified が偽となり、区間は見積もりです。再開状態を使う resume では reuse.render が重複区間の一致を確認してから余韻の末尾まで差し替えます。処理終了まで同じ保存内容を維持してください。ハッシュだけでは送信元を認証できません。

offline-selection/1 の前回分か今回分を SHA-256 と一緒に渡すと、ソロでも selectionImpact に全声部の比較結果が入ります。省略した側は基本の IPA 設定を使います。changedPhonemes はホストの hostRateHz、再計算する render と PCM を差し替える replace はエンジンの engineRateHz で読みます。後者の各区間は startFrame と frameCount で表し、上の模擬例では差し替え開始を先読み分の 1440 フレーム早めます。blocked が真の声部は処理を止めます。unchanged や window で再利用する前に、前回の PCM と処理記録を previousRequestId、スコア、発音設定と照合してください。確認できなければ余韻を含めた full を使います。この確認処理では音声は生成しません。

offline-selection/1 のバイト列と SHA-256 を一緒に渡します。ソロで読み出す場合も能力情報と歌手識別情報は全声部分を指定してください。古い選択や不正な指定は読み出し前に ValueError になります。appliedAlternatives は全件を示し、選択後の音素、母音区間、診断に反映されます。prepareSelection は保持した行に新しい確認結果を追加します。PCM は更新しないため、各ブロックに selectionSha256 と selectionRendered=False が付きます。復旧時に全件を外した場合は両引数を省略します。

競合時は inspect_saved_selection と同じ入力に、利用者が確定した変更だけを加えます。replacements には声部・歌詞単位と現在の selectionId、symbols を指定します。no-current-issue の場合だけ、retirements に voiceId、unitId、保存時の selectionId を指定し、symbols は省きます。競合ごとに1件の判断が必要です。未指定、古い指定、余分な指定、重複は ValueError です。戻り値は再利用した行 reusedSelections、外した行 retiredSelections、再検証結果 report、元の順に組み直したバイト列 payload です。全件を外すと payload は None、判定は no-selection です。合成を妨げる問題は blockedVoices で別途確認してください。ファイルや音声は変更しません。

保留中のテイクやエンジン起動がなくても再検証できます。現在のスコア、発音設定、保存した選択の各バイト列と別途保持した SHA-256、全声部の信頼できる能力情報と想定する歌手識別情報を渡します。language_policies は任意です。不正な入力は ValueError です。current は選択が有効であることを示します。ほかの発音に問題が残る場合は blockedVoices と voices を確認してください。conflict の場合は全件未適用のまま recovery を返します。再利用可能な行は新しい選択に含めます。スコアのバイト列が変わると両声部とも無効になる場合があります。音源の導入状況や音質は確認しません。

歌手を確認したプランの prepareSelection(selections=rows) に、利用者が確定した行を空でないリストで渡します。声部と歌詞単位の組ごとに1行とし、確定時の selectionId を使います。全件が有効なら UTF-8 JSON のバイト列（最大65,536バイト）、比較終了時は None を返します。不正な入力は ValueError です。古い選択や候補外の指定がある場合は例外の report に conflicts と recovery.reusableSelections が入ります。一部だけの適用は行いません。合成前に現在のスコア、発音設定、歌手識別情報、エンジンの対応状況を使い、negotiate.run に inspect_only=True と apply_ipa=payload を渡して再確認します。

include_issues=True では区間内の診断に対応する offers を voiceId と unitId で参照できます。母音の途中だけを読み出した場合も、候補はスコアに登録された歌詞単位全体の IPA 列です。候補がなければ alternatives は空、selectionId は null で、noAlternativeReason に explicit-timing（明示的な分割・結合）や language-inventory（言語別の制限）などが入ります。読み出しだけでは変更されません。利用者の選択後、現在のスコア・発音設定・歌手で offline-selection/1 を再確認してから合成します。48 kHz の事前確認で、歌手変更後の古い選択が拒否されることを確認しました。

診断には元の表示歌詞 text と読み pronunciation、選択後の startTick と endTick が入ります。sourceEventId は元の ID が維持された場合に限り設定し、分割・結合などで区切りを再指定した場合は null です。sourceOverlaps には、選択後の音素とスコア上の時間が重なる元の音素を順に収めます。終端は含みません。時間の重なりから発音の同一性は判断できません。各要素は元のノート、表記方式、記号、ホスト上の全フレーム範囲を保持します。offset と frameCount は今回の区間で診断対象と重なる部分を示し、区間外なら null と0です。区切り全体の対応は timingChanges で確認できます。

歌手別の確認を済ませて include_issues=True を指定すると、各 pitchRuns 区間に声部別の issues が加わります。readSpan ではブロックに直接付きます。既定値は False、真偽値以外や歌手未確認の場合は ValueError です。未対応音素、言語制限、候補なし（no-compatible-candidate）の理由を選択後のイベントごとに codes にまとめます。checkedSymbol は事前確認に使った記号で、候補が確定しなくても表示されます。startFrame と endFrame はホストのレートでの音素全体の絶対位置（終端を含まず）、offset と frameCount は各区間に入った部分の位置と長さです。空の一覧が示すのはその区間の状態だけです。声部全体の判定には singerReview を参照してください。

歌手別の確認には sdk/python/src と examples/sdk/offline-singing を PYTHONPATH に追加します。ハッシュで確認した発音選択に加え、選択声部ごとに信頼できる応答 singer_caps と、ホストが別途保持する識別情報 singer_bindings を渡します。任意の language_policies には各声部の singerBinding と ipaByLanguage を指定します。識別不一致は ValueError です。比較時にエンジンを起動しません。candidateRank は1始まりで歌詞単位全体に適用します。順位付き候補は能力情報がなければ pendingSinger=true、照合後に該当なしなら pendingSinger=false で symbol と candidateRank は null です。各声部の blocked は比較区間外の未対応音素も含む判定です。診断時刻のレートは diagnosticRateHz で確認します。比較用 PCM は引き続き読み出せます。PCM の生成元はホストが管理します。

include_lyrics=True でピッチも取得します。read は pitchRuns の各区間に、readSpan はブロックに lyrics を追加します。声部ごとに、対象の歌詞単位のコピー units、元の phonemes、エンジン固有の置換前の selectedPhonemes を返します。unitId で表示歌詞 text、読み pronunciation、発音候補 phonetics を参照します。先行子音の noteId は後から始まるノートを指すことがあります。startFrame と endFrame は音素全体の絶対位置（終了位置を含まず）、offset と frameCount は1周内で読み出す部分の位置と長さです。発音選択がなければ language は null、シンガーの対応状況で決まる候補は pendingSinger=true、symbol=null です。既定値は False、真偽値以外は ValueError です。

read で include_pitch=True を指定すると pitchRuns が加わります。冒頭の端数、完全な周回、末尾の端数の最大3区間です。各区間の startFrame は絶対位置で、pitch には readSpan と同じ形式で声部ごとの1回分を収めます。ノートの offset は区間先頭が基準です。repeatCount は初回を含みます。0始まりの周回番号 i を使い、区間の offset ＋ i × frameCount ＋ ノートの offset で返却PCM内の位置を求めます。PCM には全周回とフェードが反映済みなので、音声を再度繰り返す必要はありません。省略時の返り値は従来どおりです。

readSpan に include_pitch=True を渡すと、選択した声部ごとに区間と重なるノートの pitch を返します。各要素は noteId、midi、ブロック先頭からの offset、絶対位置 [startFrame, endFrame)、curveId、interpolation、points（絶対位置 frame と midi に対する差 cents）を含みます。step と linear は区間内の制御点と、先頭および最終サンプル endFrame−1 の値を保持します。制御点の範囲外は端の値を保ち、カーブがなければ ID は null、差は0セントです。エンジンによる表情付け前のスコア上の目標値です。音声の実測音程は未検証です。引数は真偽値で既定は False です。

symbol_span は明示された symbolIndex をノートをまたいでまとめて選びます。cues を省略すると active と held のみを比較します。span の startFrame、endFrame、parts は音素全体、visibleStartFrame と visibleEndFrame は1回の再生で比較区間に入る部分を示します。終了位置は含みません。occurrence は途中から始まる場合も含め、音素が現れる周回だけを0から数えます。ループで戻ると別の周回です。span.offset と返却ブロックの offset は親区間の先頭基準、visibleParts と readSpan の offset は切り出した部分の先頭基準です。親区間のゲインと選択声部を維持します。該当区間がない場合や範囲外の読み出しは ValueError、保留解除後は None です。

複数のノートにまたがる母音は、selectedSymbol で id の代わりに unitId、noteId、selectedSymbols 内の位置 symbolIndex（0始まり）を指定します。声部と ipa-choice/3 に明記された割り当てから、先行子音や各ノートの母音を区別します。resolvedSymbols はこの指定だけを抽出し、元の指定順 cueIndex（0始まり）、voiceId、unitId、noteId、symbolIndex、symbol、eventId とループ展開前の絶対位置 [startFrame, endFrame) を返します。割り当てが見つからない場合や曖昧な場合は ValueError です。3レートの固定値 PCM と48 kHzのエンジン事前確認で検証しました。

selectedPhoneme には ipa_choices（最大65,536バイトの原本）と ipa_choices_sha256 を両方渡します。phoneme は常に元の ID を指し、分割・結合で消えた ID を別の音素に読み替えません。スコア、発音選択、PCM と版の対応はホストが管理します。指定時は ipaChoicesSha256 と、選択声部のスコア全体の timingChanges が加わります。sourceEventIds と sourceFrames が元の区切り、eventIds と frames が選択後の区切りです。どちらも rateHz の絶対フレームです。ハッシュ不一致、不正な時刻、存在しない ID は ValueError です。ipa-choice/2 を3レートの固定値 PCM と48 kHzの参照エンジンの事前確認で検証しました。エンジン内部で後から置換される音素は対象外です。

prepare_score_review は switches の代わりに cues、スコアの原本バイト列、ホストが対象版に対して保持する SHA-256 を受け取ります。PCM とスコアの対応はホストが管理します。Python SDK 内部のオフライン処理で扱える範囲に限定し、スコアに記録された ID を使います。選択声部のノートまたは音素の開始・終了境界（終了位置は区間外）を指定すると、選択した全声部が切り替わります。occurrence は比較区間に入ってからその位置を通る回数を0始まりで指定し、length は出力フレーム数です。ホストのレートで一度だけ丸めます。戻り値は sourceSha256、revision、rateHz、switches、read を含む辞書で、保留解除後は None です。ハッシュ不一致、不明な境界、到達不能や重複は ValueError です。表は固定値の PCM と模擬受け渡しで確認した位置です。

switches を省略するか None を渡すと従来の2テイクだけを返します。開始順で重複しない (位置, 長さ) をリストまたはタプルで1～256組渡すと、選択声部ごとに読み取り専用の f32le ビュー preview が加わります。最初は active で、指定のたびに held と active を交互に切り替えます。位置はループをまたいでも比較区間の先頭から0始まりで数えます。長さは両端を含む2フレーム以上です。フェード内の位置 i で切り替え先の比率は i/(長さ−1) です。RMS補正後の全声部に同じ比率を適用します。隣接するフェードも指定できます。区間外や不正な指定は ValueError です。準備時に声部ごとに比較区間1本分のメモリを追加で使います。編集の承認状態は変わりません。

オフラインの可変長ブロックには、review_matched と同じ引数で prepare_review_blocks を使います。補正済みの両テイクをメモリに保持して読み出し関数を返します。read(offset=…, count=…) には区間先頭からの位置（0始まり）と正のフレーム数を指定します。範囲外は ValueError です。絶対位置 startFrame と nextFrame がループで戻っても、offset と nextOffset で何周目かを区別できます。ゲインと補正前RMSは区間全体の値です。active と held は声部ごとに読み取り専用の f32le の memoryview を返します。保留解除後は準備・読み出しとも None を返します。取得済みのビューは判断後に破棄してください。読み出しにはオブジェクト生成と短いロックを伴います。

オフライン比較用の review_matched は review_pair と同じ引数に peak_limit（既定値 1.0）を追加し、同じ形式で補正済みのコピーを返します。activeRms と heldRms は補正前の選択声部の全サンプルから求めます。テイクごとに全声部を同じ比率で減衰させ、小さい方のRMSに合わせます（matched）。silent-active、silent-held、silent-both の場合は音量合わせを省きます。いずれの場合も各声部のサンプルが peakLimit（指定値以下の最大の f32）に収まるよう、必要に応じて両テイクを同率で減衰します。区間ごとにゲインが変わり得るので、比較区間全体を一度に指定してください。合算後のピークや聴感上の音量は保証しません。上限が (0,1] の範囲外、f32 の最小正値未満、またはサンプルが非有限なら ValueError、保留解除時は None です。

review_levels の引数と時刻・版情報は review_pair と共通で、PCMの代わりに voices を返します。changedFrames はサンプル値が異なるフレーム数で、繰り返し分も数えます。firstChange、lastChange、peakPosition は出力先頭からの位置 offset（0始まり）とホストの絶対位置 frame を示し、変更がなければ null です。peakDifference はサンプル差の絶対値の最大で、同値なら最初の位置を返します。activeRms と heldRms は全区間の線形振幅の実効値です。rmsDeltaDb は 20 log10(heldRms / activeRms) で、どちらかが無音なら null です。非有限値は ValueError、保留が解除された場合は None です。聴感上の音量や自然さの評価は含みません。

判断前に保留中の版を指定して review_pair を呼びます。戻り値は baseRevision、revision、rateHz、startFrame、frameCount、nextFrame、looped、format と、音量を変えずに取り出した声部別のモノラル f32le の bytes（active と held）です。voice_ids を省略すると全声部です。準備時と同じレートで1フレームから60秒まで指定できます。通常はトラック外を無音にし、looped=True では再生時のループに従います。レート、範囲、声部の指定が不正なら ValueError です。コピー中を含め、保留の解除や版の変更を検出すると None を返します。比較によって再生位置や承認状態は変わりません。オフライン専用です。

任意の review_limit は max_increase と同じ線形PCM振幅で指定します。例の0は試験値です。同じ声部で別の依頼が接する位置だけを調べ、差の増加が指定値を超えるか、非有限のサンプルがあれば全声部を保留（held）します。指定値と等しい場合や指定を省略した場合は自動で切り替えます。保留中は期限を設けず現在のテイクを繰り返します。診断表示のしきい値を変えても reviewLimit と保留状態は変わりません。resolve_review の approve にホストの判断を真偽値で渡します。True で次の折り返しに予約し、False で破棄します。古い版や二重の判断にはメソッドが False を返します。オフライン専用です。

begin_edits の再生中（active）または予約済み（pending）の版を指定します。取得できない版は None、同じ声部で別の依頼が接していない場合は seams が空です。frame は右側の依頼の先頭を示すホストの絶対フレームです。左右の依頼は leftPublicationId と rightPublicationId で識別します。baseStep と editedStep はそれぞれ編集前後の、そのフレームと直前のサンプルの差の絶対値です。単位は浮動小数点PCMの線形振幅です。increase は editedStep から baseStep を引いた値で、有限かつ0以上の max_increase を超えると step-increase を返します。非有限のサンプルは nonfinite-sample とし、算出できない値を null にします。不正なしきい値は ValueError です。診断は再生に影響せず、耳で聞こえるかどうかの判定には使えません。

begin_edits に joined_fade_frames=N を指定すると、依頼をまたいで声部ごとに連続区間をまとめます。まとまった区間の両端各Nフレームで元のテイクと混ぜます。1フレームでも空けば元のサンプルを残し、フェードを分けます。各連続区間には2N+1フレーム以上が必要です。Nは0以上の整数で、個別の fade_frames は省略するか0にします。長さが不正な場合は予約を更新する前に ValueError になります。内部のつなぎ目には受信したPCMをそのまま使います。位相補正やループ折り返しのフェードは行いません。

依頼前に2〜3件の編集をまとめて予約します。各辞書には共通の revision と base_revision を除く begin_edit の引数を指定します。依頼ごとに異なる publication_id を使います。同じ声部では隣接区間や別の編集の隙間を指定できます。1フレームでも重なると予約の更新前に ValueError になります。別の声部なら同じ時間帯も指定できます。既定ではフェードと join_adjacent は依頼ごとに適用します。各コールバックにはホストの照合用ファイル、ハッシュ、出力フォルダーを渡します。True はその1件の受理を示し、重複や旧版は False です。全件がそろうまで現在のテイクを繰り返し、そろった次の折り返しで一斉に反映します。検証例外、cancel、新しい予約でグループ全体を破棄します。自動タイムアウトはありません。オフライン参照例です。

ループの折り返しで指定声部だけを更新するには、現在の再生版を base_revision、新しい版を revision に指定します。依頼前にID、区間、声部ID、状態とアーカイブの照合値を固定します。古い編集元は ValueError となり、有効な予約を取り消しません。一度限りのコールバックは予約成功時に True、後続要求や取消で無効になったときは False を返します。読み込みや照合の失敗は例外となり、再生は変わりません。指定区間だけを差し替えます。フェードは編集区間の端に適用し、ループの折り返し自体は直接切り替えます。新しい予約は未反映の予約に優先します。オフライン専用です。

prepareRanges が固定した requestedRanges と publicationId を実行前にホスト側で保管します。receive_selected、receive_tracks、receive_placed、PlacementTarget.begin に requested_ranges と publication_id として渡せます。従来どおり省略も可能です。区間は1〜64件で、整数の rateHz、startFrame、frameCount を指定し、時間順で重複を避けます。join_adjacent を使う場合もPCMを読む前にレート、順番、分割位置まで照合します。配置先トラックには前後の余白を取れます。不一致は ValueError です。PlacementTarget は予約時に指定区間をコピーします。

部分編集では prepareRanges が予約した publicationId を実行前に PlacementTarget.begin の publication_id に渡します。receive_placed にも直接指定できます。IDは受信結果と別に保管してください。不一致はPCM読み込み前に ValueError となり、コールバックは再使用できません。読み込み中のキャンセルは反映を止め、検証に成功しても False を返します。IDを省略すると従来の受領記録の照合のみで、同じ入力の再実行は区別しません。声部の選択は依頼IDとは別に指定します。

同じ入力を再合成するときは replace が返すプレーヤーで prepareRanges を呼びます。区間をコピーし、既存の publicationId（小文字の UUID v4）を予約します。start の前にこのIDを信頼する受信側へ別経路で渡し、publication_id に指定します。報告のIDが異なると ValueError になり、そのコールバックは再利用できません。IDを省略すると従来どおり入力の照合だけになります。取消済み、後続要求で無効になった予約、使用済みの予約は start が null を返します。予約だけでは実行中の処理を中断しません。ループ用にはトラック全体を単一区間で指定し、予約とジョブを一対一で管理してください。

ファイルからテイク全体を差し替える場合は、依頼前にホストが保管した状態と承認済みOSTFPのSHA-256（各64桁の小文字16進数）を begin_delivery に渡します。アーカイブに None を指定すると storedProjectSha256 が null の場合だけ受け付けます。ホストの照合用データのハッシュは出力フォルダーと別に保管します。一度限りのコールバックは、入力の一致、準備済みトラック全体と一致する単一区間、受領記録、指定声部のPCMを再生ロックの外で確認します。不一致なら ValueError となり再生は変わりません。旧版は False、次の折り返しに予約できれば True です。同じ入力の再実行は入力ハッシュだけでは区別できないので、ホストの照合用データをジョブごとに管理してください。

合成依頼の前に begin(revision=…) を呼ぶと、それまでの予約と未完了の要求が無効になります。返された一度限りのコールバックには、同じジョブで準備したテイク全体を渡してください。True なら次の折り返しに予約され、旧版・取消済み・重複の結果は False になります。版番号が増えていない場合やテイクの条件が異なる場合は ValueError です。失敗したコールバックは再使用できません。待機中は現在のテイクを繰り返します。cancel は現在の要求を無効にし、ワーカーは停止しません。PCMの準備はロックの外で行い、読み出しと完了処理はロックで順序を決めます。オフライン専用です。

LoopTakes はオフラインホストの例です。receive_tracks で準備したテイクを使い、合成の依頼前に0〜2⁵³−1の整数で版番号を増やして割り振ります。queue はレート、開始、長さ、声部ID集合が同じ新しい版を予約します。声部の順序は自由です。条件不一致は ValueError、古い版や重複は False です。cancel は予約を取り消し、同じ版の再予約も防ぎます。非同期ジョブは依頼前に begin を呼びます。次の折り返しで全声部を一斉に切り替えます。read_into はブロック末尾が折り返しと一致した場合も、次のフレームとその時点で有効な版を返します。クロスフェードはありません。

read_loop_into は read_into と同じバッファとレートを使い、次に読む絶対フレームを返します。次回の start_frame に渡してください。ループは0以上のフレームで指定し、loop_start を含み loop_end を含みません。開始前の部分は一度だけ読みます。終端からの開始は即座に先頭へ戻り、1ブロック内で何度でも折り返せます。トラック外は無音です。長さが0以下のループや終端を過ぎた開始位置は書き込み前に ValueError になります。折り返しにクロスフェードはかかりません。オフライン用のPython例です。

receive_tracks の結果から TrackBlocks を作ります。read_into には0以上の絶対開始フレームと準備時のレートを指定します。声部IDごとに別の bytearray を用意し、各容量を frame_count × 4 バイト以上にしてください。先頭から指定フレーム分にモノラル f32le を書き込み、トラック外は無音にします。残りは変更しません。戻り値は区間内の無音を含むトラックとの重複フレーム数です。巻き戻しも可能です。レート、長さ、バッファ構成が不正なら書き込み前に ValueError になります。読み出し時にファイル操作はありませんが一時メモリを使うため、オフライン用のPython例です。

新規トラックには receive_tracks を使います。声部の指定と受領記録の条件は receive_selected と同じです。戻り値は rateHz、startFrame、frameCount、format、指定したID順の stems を持つ一つの辞書です。ホストで各トラックを作成し、モノラル f32le のバッファを startFrame に配置します。前後の余白と区間の隙間は無音です。開始位置は0以上の絶対フレーム、長さは受信レートで1フレームから60秒までです。レートの不一致や配置範囲からのはみ出しは ValueError になります。

元のテイクがない新規トラックには receive_selected を使います。戻り値は区間順のリストです。各区間はホストの絶対開始フレーム startFrame、長さ frameCount、サンプルレート rateHz、形式 format、配役順の stems（IDごとのモノラル f32le の bytes）を持ちます。区間の隙間は詰めずに配置してください。重複のない声部IDを一つ以上リストかタプルで渡し、receiptSha256 を含むホストの照合用データを使います。選択出力はID集合の一致が必要です。全声部出力からも一部を選べます。読み込みと音声検証は指定声部のみです。ファイル欠落は OSError、不正な指定やPCMは ValueError となり、途中の結果は返しません。

writePublishedWindows の第5引数に、転送する声部IDを重複なく一つ以上配列で指定できます。ホストの照合用データと受領記録の両方に deliveredVoiceIds を配役順で保存し、ファイル番号は元のままです。PlacementTarget.begin または receive_placed の voice_ids に同じ集合を指定してください。不一致なら反映しません。通常の receive には第5引数を省略した全声部出力を使います。選択転送でも全声部をレンダーし、全声部の情報が記録に残ります。受信側が読むPCMは指定声部だけです。表の容量はJSONを除きます。

PlacementTarget.begin または receive_placed の voice_ids で反映する声部を選びます。None は全声部です。登録済みのIDを重複なく一つ以上含むリストかタプルを指定し、要求時に固定します。受信時は全声部を検証します。独立したローカル編集は replace_voices に声部IDと元と同じ長さの全区間の bytes を辞書で渡します。受信中でも対象外の編集を維持します。対象の一つでも編集や取り消しがあれば要求全体を無効にします。空の辞書や不正な選択・編集は ValueError になります。共通のタイミング、スコア、経路の変更には replace を使います。

ホストが一つの編集を分割して送る場合は PlacementTarget.begin または receive_placed に join_adjacent=True を指定します。同じ受信結果の中で隙間なく続く区間を検証後にまとめ、その両端だけにフェードをかけます。必要な長さ 2N+1 はまとめた区間に適用します。ホストの時間軸で1フレームでも空けば別の区間です。既定の False は分割ごとに処理します。指定できるのは真偽値のみです。receive では元の分割を維持します。

fade_frames=N で各選択区間の両端に同じ長さをホストのフレーム数で指定します。0 は直接差し替えです。正のときは近い端からの距離 d が N に達するまで新しい音声の比率を sin²(πd/2N) とし、以降は100%にします。残りが元の音声です。N が整数以外や負の場合、区間が 2N+1 フレーム未満の場合、フェード元に非有限値がある場合は ValueError になります。両レートで N=32 と128を確認しました。位相補正と聴感評価は行っていません。

テイクごとに PlacementTarget を用意し、ジョブ作成と begin() の間に編集が入らないようにします。共通の編集やその取り消しは replace(rate_hz=…, start_frame=…, stems=…) で更新するか、cancel() で待機中の結果を無効にします。次の begin() も前の要求を無効にします。コールバックは選択した全声部の反映時に True、古い結果や重複時に False を返します。検証エラーは例外になり、再利用できません。snapshot() で現在の版と声部を取得します。オフライン専用です。

差し替え元のテイクはホストが選びます。stems には声部IDごとに同じ長さの bytes（モノラル、リトルエンディアンの32ビット浮動小数点、最長60秒）を指定し、開始位置はホストの絶対フレーム数で渡します。receive_placed は receiptSha256 を必須とし、全区間を照合してから入力の声部順で新しい辞書を返します。元のテイクが現在も有効な場合だけ反映してください。選択区間だけ新しいテイクに置き換え、前後と間の音声はバイト単位で維持します。既定ではクロスフェードしません。Windows x64 で要求番号が重なる3声の2テイクを声部順を逆にして両レートで検証しました。フォルダー、レート、位置、声部構成、長さの不一致を拒否しました。旧形式は receive で読み取れます。

writePublishedWindows には、同じプロセスで renderPublishedWindows が返した元の batch と既存の親フォルダーを渡します。レンダー時の照合値を確認し、新規フォルダーに音声を書き出して最後に receipt.json を保存します。ホストは expected（UTF-8のJSONバイト列）とその sha256 を出力とは別に保持します。expected に追加した receiptSha256 で受領情報の全バイトと各声部のPCMハッシュを照合します。Python は旧形式も従来の照合範囲で読み取れます。新旧フォルダーの取り違えは双方向で拒否し、下声部とそのハッシュの同時差し替えも拒否しました。成功後のファイル管理はホストが担当します。信頼済みプロセス間のオフライン用途です。

publishWithSources は報告と各グループに publicationId、報告に声部別の requestIds を追加します。ホストは報告と要求区間を出力とは別に保持します。離れた選択区間も含め、グループごとに1区間を指定します。renderPublishedWindows は全区間を照合してからCLAPを起動し、outputs とJSON化できる receipt を返します。receivePublishedWindows は順序どおりの出力を返し、不一致なら例外になります。Python の receive は両方の時計を独立に照合し、区間ごとに声部IDと音声の辞書を返します。ファイル番号は0始まりです。44.1 kHzの3声各5,512フレームと離れた2フレームで一致しました。信頼済みのオフライン処理で取り違えを検出する仕組みです。送信者認証やプロセス間の二重受け取り防止は含みません。

report.intervals は最終的に受理した区間を引き渡し順に並べます。各要素に接続内の要求番号 ticket があり、transport と pcm はそれぞれ rateHz、startFrame、frameCount を持ちます。離れた区間の間隔や補間用の隣接サンプルを保持します。全体を再試行した場合は再試行分だけを載せます。2声部が同時に切り替わると changes に声部順で両方を記録します。分割要求の途中で不足する音源を双方向に入れ替えてもCLAP出力は3声とも一致しました。下声部の保存音声を拒否した場合も引き渡し履歴は維持されました。

publishWithSources(consume) と publish はどちらか一方を一度だけ使えます。同期関数は結果と報告を受け取ります。報告には stateSha256、storedProjectSha256（全声部ローカルなら null）、voices（voiceId、route、source）、changes（voiceId、route、from、to）が入ります。local は合成済みPCMの再利用も含みます。変更点は前回の引き渡し成功時と比較します。例外時は同じ結果を再送できず、履歴は進みません。復旧時に新しく保存音声を使うには retryOnBankLoss が必要で、storedVoiceIds の制限も適用されます。前者の許可がなければ bank-loss-opt-in-required と声部ID、経路を返します。Windows x64 のCLAPで保存音声使用時と音源復旧後の44.1 kHz出力が3声とも一致しました。

cancel() は引き渡しを取り消し、送信済みの応答は読み終えるまで待って破棄します。その間に通信断が判明した場合も復旧できます。復旧を取り消した後は別の接続を指定して recover を再実行できます。新しいシークで復旧要求を置き換えても、最初の引き渡しが成功するまで元の音源消失時の許可設定を適用します。旧プレイヤーの取消操作は新しい接続に影響しません。使わなくなったワーカーはホストが閉じます。

通信断の後、recover(worker) は最後に同期関数へ引き渡せた要求をホスト指定の接続で再実行します。Promise は通常と同じ一度だけ引き渡せる結果を返し、置き換えられた場合は null になります。スコア、承認値、声部別の許可、レート変換前の基準位置を維持します。新たに保存音声を使う場合は retryOnBankLoss が必要です。別のアーカイブ、許可外の声部、引き渡し履歴なしの場合は拒否します。失敗時は正しい接続で明示的に再試行できます。離れた区間の復旧ではその区間だけを再要求します。ワーカーの自動起動やオーディオスレッドでの復旧は行いません。

同時に使う接続ごとにホストが標準入出力と標準エラーをパイプにした子プロセスを用意します。openWindowWorker(child, timeoutMs = 180000, startupSignal) の Promise は hello、nextTicket()、exchange(request)、close() を持つ接続を返します。初期応答と各要求に個別の制限時間を適用します。シグナルは起動時のみ有効です。送受信に失敗した接続は閉じます。切り替え後も旧接続の close() の完了を待ちます。処理中の close() は進行中の通信を取り消します。新接続の要求中と受理後の引き渡し前に、それぞれ応答を止めた旧Pythonプロセスを強制終了して検証しました。自動再試行や実時間動作の保証はありません。

再生先ごとに1つ作ります。replace はハンドル、保存状態とOSTFPの承認値、スコア、ワーカーの初期応答を照合してから旧セッションを終了します。照合失敗時は現在の接続を維持します。同時に使う接続は別々に用意し、プロセス終了はホストが管理します。render・renderRanges・reclock の Promise は一度だけ引き渡せる結果を返し、処理中に置き換わると null になります。publish(consume) は同期関数を一度呼んで true を返します。再使用、新しい要求、cancel、接続切り替え、close の後は渡さず false を返します。引き渡し済みの音声はホスト側で管理します。Windows x64 の参照ホストで検証しました。

初回は Node が同じファイルハンドルでサイズ確認と読み込みを行います。再利用時は3声まとめて要求ごとに1回、Python が64 KiBのバッファでOSTFP全体を照合します。上限の400万バイトに達した場合も次の1バイトの有無を確認します。離れた区間の処理中に末尾1バイトを変更すると、追加合成前に一連の要求を拒否し、保存音声のキャッシュを破棄しました。承認済みファイルを戻すと元のPCMパケットと一致しました。表はアプリケーションが読み出した量です。物理ディスクの読み込み量と所要時間は未測定です。

保存音声とローカル音源を併用する逐次処理で、承認済みの1件分のPCMを復号し、変更できないバイト列としてメタデータとともに保持します。再利用時もOSTFPのハッシュ、キャッシュの識別情報、メタデータ、声部順と各PCMの長さ・内容、要求範囲を確認します。音源のハッシュ不一致時は、その音源に割り当てたローカル声部のキャッシュを破棄します。表のバイト数はアーカイブ由来の音声とメタデータのみです。Pythonオブジェクト、ハッシュ、ローカルPCM、再開用の状態は含みません。総メモリと所要時間は未測定です。

保存音声とローカル音源を併用して声部別に返す場合、各声部の検証後に不要なミックスを省き、復号済みの保存音声を同じ要求内で再利用します。下声部は保存音声で、主声部と中声部が保持するPCMは4要求とも合計925,920バイトでした。メタデータ、再開用の状態、アーカイブは含みません。測定対象は処理回数とPCM量です。経過時間と総メモリは未測定です。ミックス出力時は従来どおり合成済みの声部を加算します。

renderRanges(rateHz, ranges) は初回の render 前でも選択区間だけを直接要求できます。確認済みアーカイブ内で、ホストの絶対位置と正の長さを持つ重ならない1～64区間を時刻順に渡します。補間用の隣接サンプル込みで元音声は合計288万フレーム、全声部合計は1,152万フレームまでです。区間ごとに別の要求番号を使い、Promise は transport 付きの結果を指定順に返します。取消・後続要求による置換時は null です。入力不正は送信前に拒否し、許可外の保存音声や区間間で保存音声とローカル音源の切替があれば全体を拒否します。全区間の再試行はせず、reclock の基準も維持します。実測したのは要求範囲とネイティブ出力です。エンジン内部ではフレーズ全体を計算・保持する場合があります。

options は確認済み区間全体に対する renderReclock と同じ指定です。ホストの絶対フレーム位置と正の整数の長さで、重ならない1～64区間を時刻順に渡します。検証済みの受信PCMから補間に必要な隣接サンプルを含めて切り出し、renderReclock と同じ形式の結果を指定順に配列で返します。指定のない区間は飛ばします。入力不正や実行失敗時は例外となり、部分結果は返しません。各レートとも5区間の結合と離れた2フレームの個別出力が3声すべてで一括出力と一致しました。区間・声部ごとにホストを起動するオフライン例です。省略できるのは出力処理で、歌声合成自体は対象外です。

Windows x64 用の任意の接続例です。host.exe と voice.clap のある信頼済みディレクトリ、ホストが別途保持した位置・長さと承認情報を渡します。受信区間を結合し、元PCM全体を確認済みアーカイブの該当区間と照合し、声部別の許可を確認してからネイティブのバスで各声部を取り出します。戻り値は rateHz、startFrame、frameCount、format と、声部IDをキーにした Map の stems です。失敗時は例外を返し、部分結果を公開しません。2～3声用でブロック長は1～512、既定は257です。下声部だけ保存音声を使う3声で計70,515サンプルが独立計算と一致しました。線形補間で声部ごとにプロセスを起動するオフライン例です。折り返し雑音の抑制や聴感は未評価です。

render の受理後、reclock(rateHz, maxFrames) で同じ時間範囲を 44100・48000・96000 Hz の位置で再要求できます。最後に受理した render の開始と終了を整数比でそれぞれ切り上げます。拒否されたシークでは基準を変えません。戻り値は通常の結果に transport（rateHz、startFrame、frameCount）を加えた Promise で、後続要求に置き換わると null になります。基準なし、変換後が空、65分割以上は拒否します。maxFrames は初回の各区間の上限をホストのフレーム数で指定する正の整数です。許可された全区間再試行では上限を超える場合があります。PCM は48 kHzのままで、リサンプリングは行いません。

接続を維持する場合はセッション作成時に storedVoiceIds を固定します。renderWindows と renderWindowsWithReceipts では host に指定します。起動後の音源復旧もあるため、検証済みの応答ごとに判定します。許可外の保存音声があれば次の区間や再試行を送らず、直前に受理した声部の履歴を維持します。復旧後は同じ接続で再開できます。保存音声を直接読み出す操作には適用しません。

ホストは storedVoiceIds で確認済みOSTFP音声を使える声部を絞れます。省略時は従来どおり、[] は全声部で保存音声を禁止します。呼び出し時に一覧をコピーし、空白・重複を拒否します。声部照合時に未知のIDや許可外の音源欠落があれば送信を止めます。送信後に欠落した場合は処理が走ることがありますが、許可外の保存音声を検出すると全区間を返さず diagnostics に stored-voice-denied、voiceId、route を記録します。アーカイブ検証と retryOnBankLoss の条件は維持します。Windows x64のNodeとCPythonでピッチ編集2件とテンポ変更を含めて確認しました。96 kHzは位置指定用です。

再接続時に新たに音源が不足した声部で確認済みOSTFPの使用を許可する場合は、ホストが retryOnBankLoss を true にします。既定は false です。起動時の登録状態が変わると recovery.bankChanges に voiceId、route、from、to が入ります。実際に使用した音声は windows[].receipt.voices で確認します。音源またはOSTFPのハッシュが登録と異なる場合は許可時も拒否します。/4 の消失・復旧試験では両声部の18000フレームが一致しました。

オフラインの区間取得専用です。launch() は入出力と標準エラーをパイプにした新しい子プロセスを同期的に起動して返し、以後の終了処理はヘルパーが担当します。timeoutMs は起動と各応答に個別に適用します（既定180000ミリ秒、終了待ち5000ミリ秒）。reconnect は既定で無効です。有効時は通信断や応答待ちのタイムアウトで1回だけ再接続し、確認済みスコア・編集内容・OSTFPを維持して全区間を取り直します。recovery は再接続理由 reason、段階 phase、直前の要求番号 lastTicket を返し、再接続がなければ null です。retried は音源変更による再取得を示します。AbortSignal による取消、応答番号の不一致、内容の検証失敗では再接続しません。

接続ごとにセッションを1つ作ります。render(rateHz, firstFrame, counts) は全区間の結果を返し、cancel() または後続のシークで取り消した要求は null を返します。送信済みの処理は継続し、応答を読み終えてから待機中の最新要求だけを送ります。音源が再び変わると区間全体を拒否します。通信失敗や応答番号の不一致でセッションは閉じます。タイムアウトとワーカー終了はホストが管理します。close() は未完了の結果を破棄して以後の要求を拒否します。

Nodeの保存音声ハンドルでは、制御スレッドから連続する1～64区間を指定します。renderWindowsWithReceipts は、結合した48 kHzの packets、採用区間ごとの packets と receipt を含む windows、再取得の有無 retried を Promise で返します。音源切替時の全区間再取得は最大1回で、成功時は再取得分だけを残します。断片または再取得が失敗すると要求全体を拒否し、部分結果は返しません。/5 の96 kHz要求と従来の renderWindows の44.1 kHz要求で、各声部の元の6000フレームが一致しました。機器向けの再サンプリングは未測定です。

シーク拒否時は error.diagnostics を確認します。stored-project- で始まる診断はプロジェクト全体が対象で voiceId はありません。末尾の missing はファイルなし、unavailable は読取不能、too-large は400万バイト超、digest-mismatch はハッシュ不一致、rejected はハッシュ一致後の読取処理による拒否です。要求14では音源の不一致が先に報告され、その音源を外した要求15でOSTFPの差し替えを検出しました。承認済みハッシュを保持して元のファイルを戻し、新しいチケットで再試行します。要求17ではキャッシュ使用時も同じパス・サイズの差し替えを拒否しました。拒否時はPCMを返さず、声部の切替履歴も更新しません。

独立した音源ファイル2個を使った上表の最初の7要求で、合成呼び出しは計5回から3回に減りました。テンポ変更を含む48 kHzの34000以上40000未満で、3声部とも元のPCMと一致しました。確認済みの配役では、一時的に音源がない声部も含め、併用時のキャッシュに各声部最大1件のローカル合成結果を保持します。音源がない間は該当声部に確認済みOSTFPの音声だけを使います。復旧後は音源の識別情報、実行先、合成要求の一致を確認して再利用します。要求11では中声部の音源がハッシュ不一致となり、PCMを返さず中声部のキャッシュと読み込み済み保存音声を破棄しました。誤ったファイルを外した要求12ではOSTFPを再確認し、合成呼び出しが従来の2回から0回に減りました。要求13では正しい音源が戻った中声部だけを再合成しました。

接続ごとに createSeekSession(score, hello) を作ります。prepare(ticket, rateHz, firstFrame, frameCount) は前回より大きい番号を使い、未完了の要求を置き換えます。cancel() は応答を破棄し、ワーカーは継続します。accept(reply) は1回だけ使えます。最初に照合できた区間を基準とし、その後は切り替わった声部の voiceId、route、from、to を changes に返します。キャッシュ再利用は local のままです。成功した全区間で48 kHz・各声部18000フレームが保存音声と一致しました。--reuse-hybrid 使用時、この6要求での合成呼び出しは計5回から3回に減りました。切替時に再利用するのは、確認済みOSTFP・スコア・配役・編集内容・事前確認結果・実行コマンド・声部の合成要求がすべて一致するローカル音声だけです。保存音声との併用時は引き続きOSTFPを検証し、ローカルPCMを保存音声と照合します。

Nodeの保存音声ハンドルでは従来の seek.accept(reply) に加え、seek.acceptWithReceipt(reply) で全声部の照合後に packets と receipt をまとめて取得できます。保存音声の使用を偽った応答やPCMの不一致はエラーです。表は配役変更後の /4 で guest 音源がなく、声部キャッシュを有効にした場合の実測です。最終行は96 kHzの要求区間と対応する48 kHzの元サンプルを確認しました。リサンプリングと機器再生は未検証です。

Node例の bakeReviewedTake(python, {request, reply, held}, voiceOrder, options) はスコアのバイト列 score と、bytes・sha256 を持つ state と project を返します。参照転送時は held に元のパケットが必要です。保存時はローカル音源とビルド済みTypeScript SDKを使い、音声処理スレッド外で全区間を再合成します。別の読取処理で試聴区間を照合し、素材不足や不一致ならエラーを返します。ワーカーがなくても確認済みOSTFPを明示的に再生できます。自動切り替えには登録済み音源の不足確認が必要です。再合成の可否は別に判定します。

Nodeホスト例の retryCastSingers(candidate, report, hello, ticket, changes) は、複数の声部の変更を1件の事前確認要求にまとめます。各要素は retryCastSinger と同じ形式で、同じスコアの版と現在の配役を指定します。空の配列、声部の重複、対象外の声部や不正な変更があれば全件を拒否します。1声ずつ直す場合は毎回最新の要求と応答を使い、全声部が確認できてから合成します。表の一括・逐次の両経路を別々のワーカーで実行し、48 kHzの90000以上108000未満で両声部のPCMが一致しました。

Node例の retryCastSinger(candidate, report, hello, ticket, change) は言語・音素に未対応の声部について新しい事前確認要求を返します。固定した合成プロファイル、新しいチケット、現在の配役、登録済みの変更先と言語別の対応表が必要です。古い入力、対象外の声部、変更のない配役はエラーです。表記の誤りや言語の曖昧さは別途修正します。新しい合成結果を確認するまで現在の音声を保持してください。下声部はPCMの一致を検証し、キャッシュの再利用は測定していません。

Node 24 のホスト例 retryCastNotation(candidate, report, ticket, edit) は新しい事前確認要求を返します。対象は unmapped-token と unsupported-notation です。IPAを1音素明示し、新しいチケットを指定します。古いスコアのハッシュ、対象外イベント、空の音素はエラーです。選択したイベントだけ名前空間を外し、別のJSONに書き出します。元のスコアは取り消し用に保持できます。残るエラーも修正し、歌手の対応を再確認してから合成します。図は修正した子音と母音の位置、PCMを比較した区間です。

[Python試験](../../../../../../examples/sdk/offline-singing/check_cast_preflight.py)からNode受信例にX-SAMPAの対応表45件を渡し、表記変換を照合します。45音すべての合成可否は未検証です。未知の記号や独自の名前空間を持つ表記があると、時刻を決める前に停止します。対象イベントごとに trackId、clipId、performanceId が一致する診断を1件返し、ほかの声部は未確認のままにします。

[Node受信例](../../../../../../examples/sdk/offline-singing/cast_receiver.mjs)は時刻付き音素からIPAを照合します。X-SAMPAは例の対応表に限定します。表記を解決でき、言語別の対応表がある場合、未対応の言語・音素の報告は対象イベントごとに1件必要です。[手動編集例](../../../../../../examples/sdk/offline-singing/check_cast_preflight.mjs)では表示と読みを「ah」に保ち、英語のIPA候補を追加して主声部のX-SAMPAだけを A から i に変更します。変更後のスコアと対応表で再確認し、48 kHzの90000以上108000未満の区間で下声部のPCMが一致しました。

Nodeホストの error.pronunciationIssues は保存時の声部順です。voiceId と eventId の組で選択します。text と pronunciation は保存スコアの歌詞単位から取得し、取得できない値は null です。言語・音素の未対応時は音符IDとスコア先頭基準の48 kHzフレーム区間（終端を除く）を返します。表記エラーでは時刻がない場合があります。25～30では対応設定だけを復元し、キャッシュから得たPCMと書き出しが初回の全合成と一致しました。

発音確認のエラーには変更後の音源の登録名が入ります。pronunciation-blocked の声部は error.checks[voiceId].diagnostics で音素イベント、歌詞単位、ノートとフレーム区間を確認できます。keepOnPronunciationBlock を有効にすると、照合済みの言語・音素の非対応で拒否された後も接続を維持できます。両オプションの初期値は false です。拒否時は直前の再生元を維持します。対応表を修正するか元の音源を復元し、新しい要求番号を2つ使って再試行します。試験では日本語のIPA対応表を手動で制限しました。

keepOnBankMismatch: true を指定すると、発音確認または合成の応答で bank-digest-mismatch だけが返り、受信側が対象声部をすべて確認できた場合に限って、拒否後も接続を維持します。要求はエラーとなり、最後に採用した音声が残ります。元のファイルを復元してから明示的に再要求します。登録の変更には再接続が必要です。/4・/5 では同じサイズで内容を変更し、復元後は影響した2声だけを再合成して残り1声を再利用しました。

編集画面ごとに登録音源を固定し、1つのワーカーへ順に要求します。openRecoveryWorker(session, child, timeoutMs = 180000, startupSignal) が子プロセスを管理します。run(ticket, {change, renderTicket, timeoutMs}) は Promise<boolean> を返します。各通信にワーカーの期限が適用されます。並行実行、retry、onMissingBank は使えません。標準では送信後の取消・拒否や音源登録の変更時は接続を開き直し、終了時は close() の完了を待ちます。計測は能力照会を除く合成要求の件数です。新規プロセスでの合成とPCM・保存JSONが一致しました。実時間の遅延は測定していません。

--state-reuse を付けるとワーカーは stateReuse = ostfpcm1-sha256/1 を通知します。変更しない声部の knownStates は合成要求だけに含めます。上の試験では中声と上声が stateSha256、下声が全データの state でした。/4・/5 とも全声部を転送した場合と保存JSONがバイト単位で一致しました。省略したパケットはBase64変換前で1声あたり12,024バイトです。ワーカーを毎回起動する場合は全声部を合成します。誤った参照があれば全体を拒否します。

確認済みの /4・/5 で languagePolicies が null のときは、変更後の全声部について change.languagePolicies を指定します。声部の不足や歌手情報の不一致は起動前に拒否します。変更しない声部でも未対応の音素があれば、発音確認で止めます。すでに言語別指定がある場合は対象声部の change.policy だけを受け付けます。変更後の保存状態には新しい確認結果が入り、再読込後は新しい配役で音源不足と復旧を判定します。試験には ja・en・es・zh・fr の手入力IPA一覧を使いました。

missing-bank または bank-digest-mismatch の報告には、その登録名を使う全声部が必要です。報告に抜けがあれば再試行前に拒否し、再生元を維持します。omitted に報告のない声部が保存順で入り、diagnostics にワーカーの元の報告が残ります。ファイルの内容が同じでも、別の登録名は個別に扱います。

/4・/5 で2つの外部音源を別々に登録した例です。予備接続の初期応答または合成後に音源の問題が最初の報告と異なる場合、両声部とも直前の再生元を維持します。エラーの confirmation.reported と confirmation.observed には、それぞれ phase、ticket、active、保存順の voices が入ります。該当する声部ごとに voiceId、route、status と必要に応じて fields を返します。元のエラーは cause から取得できます。結果が矛盾した場合は保存音声への切り替えを許可しません。

合成設定を固定したローカルワーカーは、区間の計算後、結果の確定前に使用した外部音源を再照合します。onMissingBank が stored で再試行枠が残っている場合、missing-bank のみの応答を受けると予備接続で初期応答を取り直します。同じ声部の不足と登録ハッシュの一致を確認してから全声部を保存音声に切り替えます。音源が揃っていれば再合成と通常の照合が必要です。予備接続なし、ハッシュ違い、確認結果の矛盾では元の再生元を維持してエラーを返します。保存した初期応答は再確認には使えません。試験ではPCM計算後、キャッシュ確定前にファイルを外しました。常時監視は行いません。

音源の状態が変わったら、ホストは新しい要求番号で refresh を呼びます。ファイルがなくても登録経路と期待するハッシュを起動時に渡します。onMissingBank を stored にした場合、recover と run は初期応答で登録済み音源の不足だけを確認したときに {mode:"stored",ticket,missing}、再合成の検証後に {mode:"local",ticket}、取消時に {mode:"superseded"} を返します。保存再生はスコア送信前に確認済みの全声部を選びます。未登録、ハッシュ違い、通信エラーでは拒否します。ファイルの自動監視は行いません。一時的な配役変更との併用は不可です。省略時は従来の真偽値を返します。シーク試験は48 kHzの元PCMを比較したもので、機器出力は未検証です。

/2・/4・/5 の配役変更が確定すると、exportRecast() から保存状態のバイト列のコピーと SHA-256 を取得できます。処理中や変更が有効でないときは拒否します。新しい2つのハッシュ値はファイルとは別に保管します。OSTFPの作成には一致する音源と設定が必要です。/2 は再構成した配役のバイト列も照合します。作成に失敗した場合は先に保存したJSONが残ることがあります。保存音声の再生にはPythonも音源も不要です。再合成には元のスコアと変更後の音源を使います。Windows x64で2声とも /2 は231,480フレーム、/4・/5 は各5,000フレームを照合しました。

言語別指定を保存した /4・/5 では、新しい歌手の言語別IPA一覧を渡します。発音確認と合成の要求番号を試行ごとに昇順で確保します。timeoutMs は段階ごとに適用し、予備接続でも発音を再確認します。未対応の発音は合成前に error.checks で返します。保存した編集時刻と変更対象外の声部の一致が必要です。上の /2 例は発音確認なしの経路です。/3 は対象外です。言語別指定が null の場合はmoveVoice の全声部指定を使います。

未編集の /2 で1声部だけを一時的に試聴します。recover または runner.run に保存時の指定 current とホストが明示的に選んだ登録済みの selection を渡します。変更後は両声部の音源が必要です。再生位置はホストで保持します。各試行で合成設定と音源を照合し、変更しない声部は全区間のPCMと要求IDが一致してから切り替えます。後続の要求で取り消された場合は false を返し、失敗時は再生元を維持します。activeChange() は変更内容のコピーまたは null を返します。再変更前に useStored() または元の配役での復旧成功で戻します。OSTFPの書き換え、自動代替、編集済み /3〜5 の承認の流用は行いません。

音源の照合に失敗すると error.recovery に要求番号と維持した再生元（local または stored）が入ります。hello はスコア送信前の音源不足・未登録・指定不一致です。response では登録済みの声部に対する missing-bank と bank-digest-mismatch だけを保存済みの経路に対応付けます。声部の重複や未知の診断では元のエラーを返します。不一致で別の歌手への置換や再試行は行いません。試験80は初期応答後に同じパスの音源ファイルの内容を変更した例です。

`runner.run()` は起動期限切れのエラーコード `OSTF_RECOVERY_STARTUP_TIMEOUT` を維持し、最終エラーの `startupStage` で起動前の待機（`queue`）と起動後の初期応答待ち（`hello`）を区別します。終了待ちの間に起動を予約できるのは1件です。新しい要求または useStored() で待機を取り消すと、前のプロセスの終了を待たずに false を返します。待機中に起動期限が切れた場合も予備接続へ1回移れます。IPC試験では主・予備の期限切れと32件の取消で起動は0件でした。終了後に要求74が起動し、2声とも保存音声と一致しました。

オフラインのNode例です。セッションごとにrunnerを1つ保持し、ホスト側で信頼できる起動コマンドと未使用の要求番号を指定します。起動期限には順番待ち、応答期限には終了待ちを含みます。終了待ちには別途ミリ秒単位の上限もあります。前の子プロセスが閉じてから次を起動します。異常終了時は応答を採用せず、保存音声を引き続き利用できます。Windows x64で9件すべての終了と同時最大1件を確認しました。孫プロセスの管理と実DAWでのリアルタイム検証は対象外です。

接続済みなら従来の hello を渡せます。必要時に起動する場合は、接続情報を非同期で返す関数 hello(signal) と startupTimeoutMs（1～2147483647の整数）を指定します。retry.startupTimeoutMs の省略時は主接続と同じ値を使います。起動時の期限切れはスコア送信前に OSTF_RECOVERY_STARTUP_TIMEOUT で通知します。起動・応答のどちらで期限切れになっても予備側への切替は合計1回です。プロセスの後処理はホスト側が担当します。試験では25ミリ秒の設定で無応答のPython子プロセスを終了させ、予備側を起動しました。スコアを送信したのは予備側だけです。コード中の30秒・90秒は設定例です。

予備接続の待ち時間は retry.timeoutMs で個別に指定できます。省略すると timeoutMs を引き継ぎます。計時は接続情報の受信後、各要求の送信時に始まります。checkDualRecovery では同じエンジンを別々のPythonプロセスで起動し、両方で2声を再合成しました。試験側で主接続の応答（番号21、制限15ミリ秒）を保留し、予備接続（番号22、制限90000ミリ秒）の応答待ちに保存音声257フレーム、採用後にローカル音声257フレームを読み出しました。両接続の48 kHz全パケットが承認済みの音声と一致しました。useStored() 後に主接続の応答を返しても再生元は変化しませんでした。制限値は試験の設定です。起動時間と異なるエンジン間の切替は未検証です。

任意の timeoutMs は非同期の応答待ち1回あたり1～2147483647ミリ秒の整数です。両オプションを省くと期限はありません。標準では期限切れ時だけ1回再試行できます。別の接続の hello と、より大きい未使用の ticket を指定します。登録情報と音声は再度照合します。最終期限を過ぎると TimeoutError（code は OSTF_RECOVERY_TIMEOUT、ticket と timeoutMs を含む）を返し、現在の音声を維持します。新しい要求か useStored() で以前の待機は false で終了します。通信側に AbortSignal を渡して後処理してください。同期処理の中断やプロセスの強制停止は行いません。15ミリ秒の設定で応答停止、再試行、連続期限切れ、遅延応答を試験しました。実機の遅延測定値ではありません。

通常は assessCastRecall の検証済み handle を渡し、再生位置はホストで保持します。read(rateHz, first, count) は保存時の試聴区間内で指定した再生範囲に対応する mode・start・frames と48 kHzのOSTFPCM1パケットを返します。recover(hello, ticket, exchange) の番号は単調に増やします。全声部の識別情報とパケットのハッシュが一致した場合のみ一括で切り替えて true、後続要求などで無効になれば false を返します。現在の要求が失敗した場合は音声を維持し、例外を返します。useStored() は保留中の結果を無効にして保存音声に戻します。制御スレッド専用です。2声でPython応答待ちの保存区間と次の再合成区間が連結後も一致し、44.1・48・96 kHzの再生位置で元のパケットを照合しました。遅延試験は応答順を制御しています。実機の処理期限と聴感は未検証です。

制御スレッドで、別途保持した承認済みのハッシュを渡します。保存状態またはスコアが一致しなければ例外になります。エンジンがない場合は hello に null を渡し、保存音声を調べない場合は末尾2引数を省きます。resources.voices は声部別の診断、resources.ready は申告された再合成素材の一致を示します。playback.ready は承認済み声部音声と保存時のパケットのハッシュを照合できた場合に限り true です。明示再生は handle.saved() を使います。自動切替には、登録済みハッシュと一致する音源の欠落と、ほかの経路の整合も必要です。2声・48 kHzで11条件と識別不一致2件を確認しました。市販DAWと聴感は未検証です。

別の検証経路--recall-rateでは、音源消失時と復旧時に準備した2声をCLAPの模擬再生中にGroupHandoffへ渡します。音声スレッドが257フレームずつ処理する間に制御スレッドで2声を準備します。上表の各レートで、間に合えば元音声の480フレームを使って切り替え、遅れた場合は巻き戻しても両声部とも元のままです。下声だけ別の歌手にした比較で切り替え漏れを検出します。合成とOSTFPの確認は模擬再生前に済ませており、実機の処理期限は未検証です。

区間の途中で音源が消失した場合、既定では全体を拒否します。host.retryOnBankLossをtrueにすると、prepareTransportCastとprepareCastは指定済みの音源ファイルが失われ、確認済みOSTFPの保存音声を使える場合に限り、対象区間をまとめて1回再要求できます。再要求でもアーカイブ、欠落音源、保存再生する声部、レンダーIDの一致が必要です。未登録の指定、再度の切り替わり、編集世代の変更は拒否し、直前のグループを維持します。上表の各レートで257フレーム後に下声の音源を外し、再生停止中に切り替える例を検証しました。

制御スレッドでjoinTransportCastと同じ連続区間を渡します。最初の257ホストフレームの後で下声の音源が復旧した場合、途中までの結果を破棄し、補間用サンプルを含む対象区間を2声まとめて1回だけ再要求します。再生は指定したホスト区間に限ります。編集世代の変更、OSTFPの確認値の不一致、区間の欠落があれば全体を拒否します。CLAP検証ホストでは3レートとも全体再生と一致しました。

制御側で音源の復旧を自動処理するには prepareCast を使います。取得元が一定なら追加要求はありません。確認済み保存音声の利用から全声部のローカル合成に一度だけ切り替わった場合、全区間を新しいticketで1回再要求します。ホストはticketを単調増加させ、送受信の前後と反映直前に編集世代を照合します。再び保存音声に戻った場合、合成IDの変化、編集中の世代交代、応答破損は失敗として扱い、前の声部群を維持してください。replaceGroupの例では処理停止中に一括交換します。

同じワーカーから受けた連続区間を結合する際は、ホストが別途確認したOSTFPのSHA-256を第5引数に渡します。保存音声を含む応答ごとに照合し、アーカイブ、未登録の経路、欠けた音源、声部ごとの取得元が一定であることを確認します。再合成側のキャッシュは利用できます。音源が途中で復旧したら、前の声部群を維持して全区間を再要求してください。アーカイブ本体と声部音声の検証は信頼済みのローカルワーカーが担います。

表は検証済みの読み込み結果を --reuse-hybrid で再利用する変更の前後を各1回測ったものです。上のコマンドは現在の実装を測ります。主声がローカル音源、下声が保存音声です。Pythonホストの要求の直列化から、両声部のデコード後のPCM照合までを測りました。音源への問い合わせとファイル読み込みを含み、ワーカー起動、試験素材作成、プラグイン再生は含みません。初回は21,000フレームから開始し、残りの列は各区間の開始フレームです。毎回ファイル全体のSHA-256、保持データ、スコア、配役、編集条件、範囲を確認します。同じサイズで内容だけ変えたファイル、破損したキャッシュ、範囲外の要求を拒否しました。負荷で変動し、改善後も中央値は区間の長さ200ミリ秒を超えています。

繰り返しシークする場合は --fallback と --hybrid に --reuse-hybrid を追加します。受信側は先に更新し、音源のある声部で reuse.mode が reused の場合も受け取れるようにします。同じワーカーに順番に要求を送ります。毎回、承認済みOSTFP、配役、時刻、音源の対応範囲と合成要求を照合します。初回は声部全体を合成し、一致する声部だけを次回から再利用します。音源がない声部は毎回保存版を読みます。全声部が保存版または全声部がローカル音源に戻ると、成功時に併用専用のキャッシュを消去します。照合失敗時は音声を返しません。表の回数は合成呼び出しのみで、音源への問い合わせとアーカイブ読み込みを含みません。実時間性能は未検証です。

Node の受信例には、ホストが保持する最新の要求、応答、声部 ID の順序、保存音声を使う場合は別途確認した SHA-256 を渡します。受信後は全声部を照合してホスト指定順の Map を返します。失敗時は全声部を維持します。チケットの使い回し防止はホスト側の責任です。信頼済みローカルワーカーを前提に、配役と音声形式を検証します。PCM 内容の真正性を保証する機能はありません。音声コールバックの外で実行してください。

Windows x64 の独立した C++17 ホストで CLAP 参照プレーヤーを2つ使用し、48 kHz の5回の出力計983,520サンプルを照合しました。音源復帰時に下声のデータを1バイト削ると、両声とも切り替え前の区間を維持しました。検証済みの音声を一時ファイルで渡すオフライン試験です。市販DAWや再生中の切り替えは対象外です。

音源がある声部だけを再合成する場合は --fallback と一緒に --hybrid を指定します。省略時は従来どおり、不足があれば全声部を保存版から読みます。要求形式は共通です。併用時の reuse.mode は再合成が full、保存音声が stored です。採用前に storedProjectSha256 と各声部のモードを確認してください。全声部のスコア・配役・要求 ID・時刻を照合し、不一致や合成失敗時はグループを採用しません。音源が一つもない場合は全声部を保存版から読みます。既定では併用時に途中区間の要求でも対象声部の全体を合成し、通常の合成キャッシュを更新しません。編集後のスコアに変更前の保存音声を流用することはできません。

独立した Node ホストで主声を再合成し、下声を保存版から読み、全231,480フレームと途中9,600フレームを照合しました。承認値・範囲の誤りも拒否しました。主声と下声を逆にした場合と両方の音源がない場合はワーカー試験で合成呼び出しを確認しました。

別の環境で必要な音源がないとき、ホストが事前に確認した OSTFP を --fallback で指定すると、両声部を同じ保存版から再生できます。パスと承認済み SHA-256 はホスト側で別途管理します。音源の内容や識別情報が異なる場合は停止します。自動で別の歌手に置き換えることはありません。

配布時は既定の編集条件で include_stems=True を指定し、元スコアと配役 JSON のバイト列を保持します。通常の cast に加えて元の配役を base64 化した castBytes を渡すと、空白やキー順の違いによる照合失敗を避けられます。両者の内容は一致が必要です。対象は声部別音声と要求 ID を含む参照例の OSTFP 2.0.0 で、展開前後とも上限 4,000,000 バイトです。ミックスのみの収録や追加編集設定は対象外です。

受信時は storedProjectSha256、unregistered、missingBanks、各声部の reuse.mode を確認します。起動時にファイルがない場合も登録時のハッシュを保持し、次の要求で再確認します。Windows x64 の独立ホストで各231,480フレームと途中9,600フレームが再合成時と一致しました。誤った承認情報など9件を拒否しました。実際の別PC・市販DAW・聴感品質は未検証です。

## es

La opción protectLoop fija el intervalo original en fotogramas del anfitrión con fin exclusivo. Conserve los datos verificados y completos de selectionImpact.loopEvents por voz. La búsqueda y advance solo pueden extender el bucle hasta la nota o el fonema externo más cercano de cualquier voz. Consulte los identificadores de voz, evento y unidad de letra en protection.edges. Al empezar en la vocal se excluye la consonante anterior incluso dentro de la misma unidad. Los tiempos ausentes o inválidos pueden impedir la preparación. Las colas y la interpolación aún pueden incluir sonidos vecinos.

Antes del primer avance con maxIncrease llame a suggestLoop(rateHz, loopStart, loopEnd, earliestStart, latestEnd) en fotogramas del anfitrión. Se admiten hasta 4096 pares de límites incluido el original. Solo se amplían bucles bloqueados. Ningún salto medido puede crecer y el máximo de cada voz marcada debe bajar. Se minimizan el pico, la extensión y el desplazamiento inicial, en ese orden. Si no hay opción, candidate es null. Compruebe isCurrent() y pase los límites aprobados a advance. La tabla usa dos marcadores. La duración cambia y el anfitrión debe proteger la letra y los pulsos vecinos.

Antes de avanzar, compare la diferencia absoluta entre muestras float32 contiguas del anfitrión en el bucle anterior, la transición y el bucle editado. maxIncrease es una amplitud lineal finita no negativa. Si una voz supera el límite, en el primer salto se consume la reserva y se conservan todas las voces anteriores con seamReport.blocked y switchOffset nulo. Se admite la igualdad. Omitir las opciones conserva el comportamiento anterior. El cero es un valor de prueba. No se suaviza el audio ni se evalúa la percepción.

Para adoptar al volver al inicio del bucle sin conexión, use prepareLoop(packet) y llame a advance con los argumentos de readVoiceLoop. Mientras switchOffset sea null, continúe en nextFrame sin cambiar frecuencia ni límites. Una discontinuidad genera una excepción. Al primer salto cambian todas las voces. switchOffset cuenta los fotogramas de previousRevision y puede ser igual a count. Continúe con readVoiceLoop. Tras cancelar, sustituir o consumir la reserva, advance devuelve null. Se usaron marcadores en Node. No se probaron cambios en vivo ni fundidos en CLAP.

En el hilo de control llame a readVoiceLoop(rateHz, first, count, loopStart, loopEnd) en fotogramas del anfitrión. first debe estar dentro del bucle con fin exclusivo. pcmF32LE contiene búferes mono float32 LE por voz. Continúe desde nextFrame y compruebe isCurrent() antes del uso porque una nueva revisión invalida los resultados anteriores. Máximo de 2 880 000 fotogramas y 11 520 000 muestras en total. Node verificó el bucle con marcadores y CLAP comparó 320 fotogramas desde la nota tras el salto. Sin prueba de fundido ni de bucle en vivo.

Para orígenes PCM distintos, use readVoiceBlocks(rateHz, first, count) en el hilo de control. Inicialice cada salida a cero. Si body no es nulo, procese body.packet (OSTFPCM1) desde la posición absoluta body.first durante body.count fotogramas y escriba con desplazamiento leadingSilence. La consonante se adelanta 62,5 ms a la nota. Con marcadores, Node verificó todo el intervalo y CLAP local los 320 fotogramas desde la nota. Los comprobantes guardados aún requieren un origen común.

Con inicios alineados, use readBlock(rateHz, first, count) en el hilo de control con inicio no negativo. Inicialice la salida a cero. Si body es null, omita el procesamiento. En otro caso, procese body.packets desde la posición absoluta body.first durante body.count fotogramas y escriba a partir de leadingSilence. Ambos silencios se miden en fotogramas del anfitrión. Redondear ambos límites hacia arriba evita adelantar la primera muestra. Node verificó el bloque completo y CLAP la parte activa.

Para voces con el mismo origen, readThroughTail(rateHz, first, count) devuelve el mismo formato que read. Solo añade silencio a las copias de transporte de las voces cortas. La última posición debe preceder al final más largo, aunque la muestra derecha de interpolación puede ser cero fuera del intervalo. Para deshacer, use una revisión nueva con las solicitudes adoptadas y el PCM sin relleno. La tabla muestra marcadores de prueba.

Reserve una revisión estrictamente superior en el hilo de control para cada edición o cambio de cantante. La reserva nueva invalida la anterior aunque la base sea incorrecta. prepare caducado devuelve null. Tras cancel u otra reserva, commit devuelve false. Solo al aceptar se sustituyen todas las voces. read copia paquetes OSTFPCM1 del intervalo común con las muestras vecinas para interpolación. Conserve la posición original del anfitrión. Se comparó PCM de prueba en CLAP local con bloques de 1, 257 y 512 fotogramas. No se probó el cambio en vivo.

Con patches=True cada voz de stems contiene header y payload. Decodifique payload como Buffer de Node y pase held como Map de ID a PCM anterior. Conserve la revisión y los hashes finales afterSha256 por voz independientemente del paquete recibido. El ejemplo de un fotograma excluye cabeceras y codificación de prueba. receiveSelection devuelve un Map nuevo o lanza una excepción sin cambiar held. Compruebe la revisión y las voces antes del cambio. La salida conserva 48 kHz y la cola. La entrada estándar solo sirve para la prueba.

renderSelection solo está disponible si se verificaron todas las pistas anteriores y ninguna voz está bloqueada. Conserva las entradas en memoria. En un hilo de trabajo, exchange(voice, request) devuelve la respuesta del motor con latencia y cola. Incluso en solo se devuelve el conjunto completo con request, report y bytes PCM16LE mono por voz según report.outputPcm. Si se cierra la revisión devuelve None. Los errores de validación o del adaptador se propagan sin resultados parciales. Mantenga la reproducción anterior y compruebe revision, sourceSha256, selectionSha256 y las voces asignadas antes de adoptar el resultado en el anfitrión.

previous_render_dir es opcional y apunta a una carpeta local de confianza con archivos numerados .request.json, .report.json y .wav de todas las voces. El hilo de control coteja por ID la solicitud anterior completa, el PCM y los estados aplicables. Una discrepancia detiene la revisión. Sin carpeta, priorVerified es falso y los intervalos son estimaciones. En resume, reuse.render verifica el solapamiento antes de sustituir hasta el final de la cola. Mantenga la misma copia durante el proceso. El hash no autentica al remitente.

Al indicar uno o ambos pares offline-selection/1 con SHA-256, selectionImpact compara todas las voces incluso en solo. El lado omitido usa la política IPA base. Lea changedPhonemes a hostRateHz y los intervalos render (contexto) y replace (PCM) a engineRateHz con startFrame y frameCount. El ejemplo simulado incluye 1440 fotogramas de anticipación. Detenga cada voz con blocked activo. Antes de usar unchanged o window, compruebe el PCM y el recibo anterior con previousRequestId, la partitura y la política. Si no puede verificarlos, use full con la cola. La revisión no genera audio.

Pase los bytes offline-selection/1 y su SHA-256 juntos. Indique capacidades e identidades de todas las voces incluso en solo. Las selecciones obsoletas o inválidas producen ValueError antes de leer. appliedAlternatives abarca el lote y se refleja en fonemas seleccionados, intervalos y diagnósticos. prepareSelection añade las nuevas confirmaciones a las filas conservadas. Cada bloque incluye selectionSha256 y selectionRendered=False porque el PCM sigue intacto. Omita ambos argumentos si retiró todas las filas.

Tras un conflicto use las entradas de inspect_saved_selection y solo los cambios confirmados. replacements contiene la voz, unidad, selectionId actual y symbols. Solo para no-current-issue, retirements usa voiceId, unitId y el selectionId guardado sin symbols. Se exige una decisión por conflicto. Las decisiones ausentes, obsoletas, sobrantes o duplicadas producen ValueError. Se devuelven reusedSelections, retiredSelections, report y los bytes de payload en el orden original. Al retirar todas las filas se obtiene payload=None y estado no-selection. Revise blockedVoices por separado. No se cambian archivos ni audio.

La revisión no requiere una toma pendiente ni iniciar el motor. Indique los bytes y SHA-256 guardados por separado de la partitura actual, política IPA y lote, junto con capacidades de confianza e identidades previstas para todas las voces. language_policies es opcional. Los datos inválidos producen ValueError. current confirma las selecciones. Consulte blockedVoices y voices para problemas de pronunciación pendientes. conflict devuelve recovery sin aplicar filas. Las filas reutilizables requieren un nuevo lote. Cambiar los bytes de la partitura puede invalidar ambas voces. No comprueba la instalación ni la calidad sonora.

La revisión del cantante ofrece prepareSelection(selections=rows). Envíe una lista no vacía con una fila confirmada por par voiceId y unitId, usando el selectionId mostrado al confirmar. Devuelve bytes JSON UTF-8 del lote completo (máximo 65536 bytes) o None si caducó la revisión. Los datos inválidos producen ValueError. Para opciones obsoletas o no disponibles, report incluye conflicts y recovery.reusableSelections. No se aplica ningún cambio. Antes de sintetizar, vuelva a verificar con negotiate.run, inspect_only=True y apply_ipa=payload usando la partitura, configuración, identidades y capacidades actuales.

include_issues=True añade offers por voiceId y unitId para los avisos visibles. Cada alternativa es una secuencia IPA completa de la unidad registrada en la partitura, aunque solo se lea parte de la vocal. Sin opciones, alternatives queda vacío, selectionId es nulo y noAlternativeReason indica el motivo, por ejemplo explicit-timing o language-inventory. La lectura no aplica cambios. Tras la confirmación, vuelva a comprobar offline-selection/1 con la partitura, las opciones y la voz actuales antes de sintetizar. A 48 kHz se rechazó la selección anterior al cambiar de voz.

Cada aviso incluye text y pronunciation originales y los límites seleccionados startTick y endTick. sourceEventId conserva el ID original o vale null tras cambiar la partición. sourceOverlaps enumera los eventos originales con intersección temporal en ticks, sin incluir el final. El solapamiento no implica equivalencia fonética. Cada entrada conserva la nota, notación, símbolo e intervalo completo en cuadros del anfitrión. offset y frameCount indican la intersección con el aviso visible en esta pasada. Fuera del tramo valen null y 0. Consulte timingChanges para la partición completa.

include_issues=True requiere la revisión del cantante y añade issues por voz a cada tramo de pitchRuns o al bloque de readSpan. El valor predeterminado es False. Sin revisión o con valores no booleanos se produce ValueError. codes agrupa por evento los fonemas incompatibles, las restricciones de idioma y la falta de candidato (no-compatible-candidate). checkedSymbol indica el símbolo evaluado incluso si no hubo selección. startFrame y endFrame delimitan el evento completo a la frecuencia del anfitrión, sin incluir el final. offset y frameCount indican solo la parte visible en el tramo. Una lista vacía solo se aplica a ese tramo. Consulte singerReview para la voz completa.

Incluya sdk/python/src y examples/sdk/offline-singing en PYTHONPATH. Con las opciones IPA verificadas, pase singer_caps de confianza y singer_bindings independientes para las voces seleccionadas. language_policies permite singerBinding e ipaByLanguage por voz. Una identidad incorrecta produce ValueError. La revisión no inicia motores. candidateRank empieza en 1 y abarca toda la unidad. Sin capacidades, pendingSinger=true para candidatos ordenados. Sin coincidencia, pendingSinger=false y symbol y candidateRank son nulos. blocked incluye eventos incompatibles fuera de la ventana. Consulte diagnosticRateHz para las posiciones de diagnóstico. El PCM sigue disponible y el anfitrión controla su procedencia.

include_lyrics=True incluye también el tono. read añade lyrics a cada tramo de pitchRuns y readSpan lo añade al bloque. Cada voz contiene copias de las unidades presentes (units), phonemes originales y selectedPhonemes antes de sustituciones del motor. unitId enlaza text, pronunciation y phonetics. Una consonante anticipada puede apuntar a una nota futura mediante noteId. startFrame y endFrame delimitan el evento completo con fin exclusivo. offset y frameCount describen la parte visible de una pasada. Sin elección explícita, language es null. Si falta resolver candidatos según la voz, pendingSinger=true y symbol=null. El valor predeterminado es False. Un valor no booleano produce ValueError.

read(include_pitch=True) añade pitchRuns con hasta tres tramos, el fragmento inicial, ciclos completos y el fragmento final. startFrame es absoluto. pitch contiene una pasada por voz con el formato de readSpan y posiciones relativas al tramo. repeatCount incluye la primera pasada. Para la vuelta i desde cero, sume run.offset + i × frameCount al desplazamiento de la nota. El PCM ya incluye todas las vueltas y los fundidos. Al omitir la opción se conserva el bloque original.

readSpan(include_pitch=True) añade pitch por voz para las notas que coinciden con el bloque. Cada tramo incluye noteId, midi, offset desde el inicio del bloque, intervalo absoluto [startFrame, endFrame), curveId, interpolation y points (frame absoluto y cents respecto a midi). step y linear conservan los puntos interiores y los extremos hasta endFrame−1. Fuera de la curva se mantiene el valor extremo. Sin curva, ID nulo y cero cents. Son objetivos previos a la expresión del motor. No se midió la frecuencia del audio. El argumento es booleano y vale False por defecto.

symbol_span reúne las notas del mismo symbolIndex explícito. Omita cues para comparar solo active y held. startFrame, endFrame y parts de span abarcan el símbolo completo. visibleStartFrame y visibleEndFrame delimitan la parte visible en una pasada, sin incluir el final. occurrence cuenta desde cero las pasadas con intersección, incluida la primera parcial. Cada vuelta inicia otra pasada. span.offset y el bloque devuelto usan la ventana original. visibleParts y readSpan cuentan desde el inicio visible. Se conservan las ganancias y voces de la ventana. Una visita inexistente o lectura fuera de rango produce ValueError. Al caducar devuelve None.

Para una vocal sostenida en varias notas, selectedSymbol sustituye id por unitId, noteId y symbolIndex, posición desde cero en selectedSymbols. La voz y la asignación explícita de ipa-choice/3 distinguen cada nota y la consonante anticipada. resolvedSymbols incluye solo estas entradas con su posición original cueIndex desde cero, voiceId, unitId, noteId, symbolIndex, symbol, eventId y el intervalo absoluto [startFrame, endFrame) antes de repetir el bucle. Las asignaciones ausentes o ambiguas producen ValueError. Se probaron tres frecuencias con PCM constante y una comprobación previa del motor a 48 kHz.

Para selectedPhoneme indique ipa_choices (hasta 65536 bytes) e ipa_choices_sha256. phoneme conserva los ID originales sin reasignar los eliminados. El anfitrión vincula la partitura, la selección y el PCM a una revisión. Se añaden ipaChoicesSha256 y timingChanges de las voces seleccionadas en toda la partitura. sourceEventIds y sourceFrames describen la división original, eventIds y frames la elegida, ambas a rateHz. Un resumen incorrecto, tiempos inválidos o ID ausentes producen ValueError. Se verificó ipa-choice/2 con valores constantes a tres frecuencias y una comprobación previa del motor a 48 kHz. Se excluyen sustituciones posteriores del motor.

prepare_score_review sustituye switches por cues, los bytes originales y el SHA-256 que el anfitrión conserva para esa revisión. El anfitrión vincula el PCM con la partitura. Usa los ID originales admitidos por la proyección interna sin conexión del SDK Python. El inicio o fin exclusivo de una nota o fonema de una voz seleccionada cambia todas las voces seleccionadas. occurrence cuenta visitas desde cero dentro de la ventana y length indica cuadros de salida. Se redondea una vez a la frecuencia de destino. Devuelve sourceSha256, revision, rateHz, switches y read, o None al caducar. Un resumen incorrecto, límites desconocidos o fundidos inaccesibles o solapados producen ValueError. Tabla medida con valores constantes y entrega simulada.

Omita switches o pase None para conservar solo las dos tomas. Una lista o tupla de 1 a 256 pares (posición, longitud) ordenados y sin solapamiento añade preview con vistas f32le de solo lectura por voz. Se empieza en active y se alterna con held. Las posiciones cuentan desde cero sin reiniciarse al repetir el bucle. La longitud incluye ambos extremos (mínimo dos cuadros). En el cuadro local i el peso de destino es i/(longitud−1) para todas las voces tras igualar el RMS. Se permiten fundidos contiguos. Planes incorrectos o fuera de la ventana causan ValueError. La preparación ocupa una ventana adicional por voz y no aprueba la edición.

Para bloques variables sin conexión, prepare_review_blocks acepta los argumentos de review_matched, conserva ambas tomas ajustadas en memoria y devuelve un lector. read(offset=…, count=…) requiere una posición desde cero y una cantidad positiva de cuadros dentro de la ventana (ValueError en caso contrario). offset y nextOffset distinguen las vueltas aunque startFrame y nextFrame se repitan. La ganancia y el RMS inicial corresponden a toda la ventana. active y held ofrecen vistas memoryview f32le de solo lectura por voz. Al caducar la revisión, la preparación y la lectura devuelven None. Descarte las vistas anteriores. La lectura crea objetos y usa un bloqueo breve.

Para comparar sin conexión, review_matched añade peak_limit (por defecto 1.0) a review_pair y devuelve copias ajustadas con la misma estructura. activeRms y heldRms incluyen todas las muestras seleccionadas antes del ajuste. Una ganancia por toma conserva el equilibrio entre voces e iguala el RMS al menor (matched). Con silent-active, silent-held o silent-both se omite la igualación. Ambas tomas reciben la misma atenuación adicional si hace falta para respetar peakLimit por voz, redondeado hacia abajo a f32. Use una ventana completa para evitar cambios de ganancia. No controla la suma ni mide sonoridad percibida. Límites fuera de (0,1], inferiores al mínimo positivo f32 o muestras no finitas causan ValueError. Si caduca la revisión devuelve None.

review_levels acepta los argumentos de review_pair y devuelve el mismo reloj y revisiones con voices en lugar de PCM. changedFrames cuenta muestras distintas, incluidas las repeticiones. firstChange, lastChange y peakPosition dan offset desde cero y frame absoluto, o null sin cambios. peakDifference es la máxima diferencia absoluta y se usa la primera posición en caso de empate. activeRms y heldRms son valores eficaces lineales de toda la ventana. rmsDeltaDb es 20 log10(heldRms / activeRms), o null si hay silencio en alguna toma. Una muestra no finita produce ValueError. Una revisión caducada devuelve None. No mide percepción auditiva.

Antes de decidir, llame a review_pair para la revisión retenida. Devuelve baseRevision, revision, rateHz, startFrame, frameCount, nextFrame, looped, format y dos mapas ordenados de bytes mono f32le sin ajustar el nivel (active y held). Omita voice_ids para todas las voces. Use la frecuencia preparada y entre un cuadro y 60 segundos. La lectura lineal rellena con silencio fuera de la pista. looped=True sigue el bucle. Una frecuencia, intervalo o selección inválidos producen ValueError. Si la retención caduca o se resuelve incluso durante la copia, devuelve None. No cambia la reproducción ni la aprobación. Solo sin conexión.

review_limit es opcional y usa amplitud PCM lineal como max_increase. El cero del ejemplo es de prueba. Solo se evalúan tareas contiguas en una misma voz. Un aumento superior al límite o una muestra no finita retiene todo el grupo (held). Con igualdad o sin límite se cambia automáticamente. La toma activa se repite sin plazo. Cambiar el umbral de consulta no modifica reviewLimit ni libera el grupo. En resolve_review pase la decisión del host en approve. True programa el próximo ciclo y False descarta el grupo. El método devuelve False para decisiones obsoletas o repetidas. Solo sin conexión.

Para begin_edits consulte una revisión activa o pendiente. None indica que no está disponible. Una lista seams vacía indica que no hay tareas contiguas en la misma voz. frame es el primer cuadro absoluto de la tarea derecha. leftPublicationId y rightPublicationId identifican las tareas. baseStep y editedStep miden la diferencia absoluta con la muestra anterior en amplitud PCM lineal antes y después de editar. increase = editedStep − baseStep. Si supera max_increase, finito y no negativo, se indica step-increase. Una muestra no finita produce nonfinite-sample y null donde no sea posible medir. Un umbral inválido produce ValueError. No cambia la reproducción ni determina la audibilidad.

Con joined_fade_frames=N en begin_edits, los intervalos contiguos de cada voz se unen entre tareas. Se mezclan los N cuadros de cada extremo con la toma base. Un hueco de un cuadro conserva la muestra y separa los fundidos. Cada tramo necesita al menos 2N+1 cuadros. Use un entero no negativo y omita fade_frames por tarea o déjelo en cero. Una longitud inválida produce ValueError antes de cambiar la reserva. Las uniones internas usan el PCM recibido sin ajuste de fase. No hay fundido al volver al inicio del bucle.

Reserve dos o tres ediciones antes del envío. Cada diccionario usa los argumentos de begin_edit salvo revision y base_revision, comunes al grupo. Use ID de publicación únicos. En la misma voz se permiten intervalos contiguos o en los huecos de otra edición. Un solo cuadro solapado produce ValueError antes de cambiar la reserva. Otras voces pueden coincidir en el tiempo. Por defecto, los fundidos y join_adjacent se aplican por tarea. Cada función recibe el archivo del host, su resumen y el directorio de salida. True acepta esa parte. Los duplicados o resultados obsoletos devuelven False. Hasta recibir todas se repite la toma activa. Después cambian juntas al inicio del ciclo siguiente. Un error de validación, cancel o una nueva reserva descarta el grupo. Sin plazo automático. Solo sin conexión.

Para cambiar voces al volver al inicio del bucle, indique la revisión activa como base_revision y una nueva revisión superior. Antes del envío fije el ID de publicación, intervalos, voces y resúmenes del estado y del archivo. Una base antigua produce ValueError sin cancelar la reserva válida. La función de un solo uso devuelve True al programar o False si se cancela o sustituye. Un error de lectura o verificación genera una excepción sin cambiar la reproducción. Solo se sustituyen los intervalos solicitados. Los fundidos afectan a los bordes de edición. El bucle vuelve sin fundido. Una reserva nueva sustituye a la pendiente. Solo sin conexión.

Antes del envío guarde en el host requestedRanges y publicationId de prepareRanges. Páselos como requested_ranges y publication_id a receive_selected, receive_tracks, receive_placed o PlacementTarget.begin. Son opcionales. Use de 1 a 64 intervalos ordenados sin solapamiento, con rateHz, startFrame y frameCount enteros. Antes de leer PCM se comprueban frecuencia, orden y límites exactos incluso con join_adjacent. La pista admite márgenes. Una discrepancia produce ValueError. PlacementTarget copia la solicitud al reservar.

Para una edición parcial pase el publicationId reservado por prepareRanges a PlacementTarget.begin antes de iniciar la tarea. receive_placed también acepta publication_id. Guarde el ID separado del resultado. Una discrepancia produce ValueError antes de leer PCM y consume la función. Cancelar durante la lectura impide aplicar el resultado y devuelve False si la verificación termina correctamente. Omitir el ID mantiene la comprobación previa sin distinguir repeticiones. Seleccione las voces por separado.

Para repetir una entrada, use prepareRanges en el reproductor devuelto por replace. Copia los intervalos y reserva el publicationId existente (UUID v4 en minúsculas). Antes de start envíelo por separado al receptor de confianza como publication_id. Una discrepancia produce ValueError y consume la función. Omitir el ID conserva la comprobación de entradas anterior. start devuelve null para reservas canceladas, sustituidas o usadas. Reservar no interrumpe un render activo. Use un solo intervalo completo para el bucle y una reserva por tarea.

Para sustituir la toma completa desde archivos, llame a begin_delivery antes del envío con los SHA-256 del estado y del OSTFP aprobado que conserva el host (64 dígitos hexadecimales en minúsculas). None exige storedProjectSha256 nulo. Guarde el resumen de la instantánea aparte de la carpeta de salida. La función de un solo uso verifica ambas identidades, un único intervalo que cubra exactamente la pista, el recibo y el PCM solicitado fuera del bloqueo. Una discrepancia produce ValueError sin cambiar la reproducción. Una reserva superada devuelve False y True programa el próximo ciclo. Entradas idénticas pueden repetirse. Mantenga la instantánea asociada a cada trabajo.

Llame a begin(revision=…) antes del envío para invalidar las solicitudes y reservas anteriores. Conserve la función de un solo uso con su tarea y pásele la toma completa de esa tarea. True reserva el próximo ciclo. Los resultados antiguos, cancelados o repetidos devuelven False. Una revisión no creciente o una toma incompatible produce ValueError. Un fallo consume la función. Mientras espera se repite la toma activa. cancel invalida la tarea sin detener el proceso. Prepare el PCM fuera del bloqueo que sincroniza la lectura y la recepción. Solo sin conexión.

Use LoopTakes sin conexión con tomas preparadas por receive_tracks. Asigne revisiones enteras crecientes de 0 a 2⁵³−1 antes del envío. queue acepta una toma nueva con igual frecuencia, inicio, longitud e identificadores en cualquier orden. Una incompatibilidad produce ValueError. Una revisión antigua o repetida devuelve False. cancel descarta la toma pendiente y conserva el límite de revisión. Para trabajos asíncronos llame a begin antes del envío. Todas las voces cambian al volver al inicio. read_into devuelve el siguiente cuadro y su revisión incluso al terminar justo en el límite. Sin fundido.

read_loop_into usa los mismos búferes y frecuencia que read_into. Devuelve el siguiente cuadro absoluto para start_frame. El bucle usa cuadros no negativos e incluye loop_start y excluye loop_end. La entrada previa suena una vez. Empezar en el final vuelve al inicio de inmediato. Puede haber varias vueltas por bloque. Fuera de la pista hay silencio. Un bucle vacío o invertido o un inicio posterior al final produce ValueError antes de escribir. Sin fundido al volver. Solo Python sin conexión.

Cree TrackBlocks con el resultado de receive_tracks. read_into usa posición absoluta no negativa y la frecuencia preparada. Asigne un bytearray distinto de al menos 4 × frame_count bytes por voz. Se escriben las primeras muestras solicitadas en mono f32le, con ceros fuera de la pista y sin tocar el resto. Devuelve los cuadros que se solapan con la pista, incluido el silencio interno. Se puede retroceder. Frecuencias, tamaños o búferes inválidos producen ValueError antes de escribir. Ejemplo Python sin conexión, con memoria temporal y sin lecturas de archivo durante la reproducción.

Para pistas nuevas use receive_tracks con las mismas reglas de voces y recibo que receive_selected. Devuelve un diccionario con rateHz, startFrame, frameCount, format y stems en el orden solicitado. El host crea las pistas y coloca cada búfer mono f32le en startFrame. Los márgenes y huecos contienen ceros. Use inicio absoluto no negativo y una duración de un cuadro a 60 segundos a la frecuencia de entrega. Una frecuencia distinta o un intervalo fuera del destino produce ValueError.

Para una pista sin toma previa, receive_selected devuelve una lista ordenada de intervalos con startFrame absoluto, frameCount, rateHz, format y stems en orden de reparto (bytes mono f32le por ID). Conserve los huecos. Pase una lista o tupla no vacía de ID únicos y datos del host con receiptSha256. La exportación selectiva exige el conjunto exacto. La completa permite un subconjunto. Solo se lee y verifica el PCM solicitado. Un archivo ausente produce OSError y una selección o PCM inválidos producen ValueError. No se devuelve una lista parcial.

El quinto argumento opcional de writePublishedWindows es una lista no vacía de identificadores distintos del reparto. El host y el recibo guardan deliveredVoiceIds en orden de reparto y se conserva la numeración original de los archivos. Pase el mismo conjunto en voice_ids a PlacementTarget.begin o receive_placed. Una discrepancia impide aplicar el resultado. Para receive omita el quinto argumento y exporte todas las voces. Se renderizan todas y se conservan sus metadatos. En la entrega selectiva solo se lee el PCM elegido. Los tamaños excluyen JSON.

Seleccione las voces con voice_ids en PlacementTarget.begin o receive_placed. None incluye todas. Se copia una lista o tupla no vacía de identificadores conocidos sin duplicados. Se verifica toda la entrega. Para cambios locales independientes pase a replace_voices un diccionario no vacío de identificadores existentes y PCM completo e inmutable de igual longitud. Los cambios en otras voces se conservan incluso durante la verificación. Editar o deshacer en una voz seleccionada invalida toda la solicitud. Las selecciones o ediciones inválidas producen ValueError. Use replace para cambios compartidos de tiempo, partitura o rutas.

Si el host divide una edición, indique join_adjacent=True en PlacementTarget.begin o receive_placed. Dentro de una misma entrega verificada se funden solo los extremos del conjunto contiguo y el mínimo de 2N+1 se aplica al conjunto. Un solo cuadro sin seleccionar separa dos ediciones. El valor predeterminado False mantiene los fundidos por parte. Solo se admiten booleanos. receive conserva las partes originales.

fade_frames=N fija ambos extremos de cada intervalo en cuadros del host. Cero sustituye directamente. Para N positivo, el peso nuevo es sin²(πd/2N) hasta que la distancia al extremo más cercano d llega a N, luego es 1. El resto corresponde a la base. Un N negativo o no entero, menos de 2N+1 cuadros o muestras base no finitas en el fundido producen ValueError. Se probaron N=32 y 128 a ambas frecuencias. Sin ajuste de fase ni evaluación auditiva.

Use un PlacementTarget por toma. Serialice begin() con la creación del trabajo. Llame a replace(rate_hz=…, start_frame=…, stems=…) para cambios compartidos o al deshacerlos, o a cancel() para invalidar la tarea. Otro begin() sustituye la solicitud. La función de un solo uso devuelve True al aplicar todas las voces seleccionadas y False si el resultado caducó o se repite. Un error de validación lanza una excepción y consume la función. Consulte la revisión y las voces con snapshot(). Solo sin conexión.

El host elige la toma base. Proporcione bytes inmutables de igual longitud por voz (mono float32 little endian, máximo 60 segundos) y el inicio absoluto en cuadros del host. receive_placed exige receiptSha256, valida el lote y devuelve un diccionario nuevo en el orden de entrada. Aplique solo si la base sigue vigente. Por defecto, los intervalos seleccionados proceden de la nueva toma. Se conservan los huecos y extremos sin fundido. En Windows x64 se probaron dos tomas de tres voces con los mismos tickets y orden invertido a ambas frecuencias. Se rechazaron carpeta, frecuencia, posición, voces y longitud incorrectas. receive sigue leyendo el formato anterior.

writePublishedWindows requiere el batch original de renderPublishedWindows en el mismo proceso y una carpeta padre existente. Comprueba el recibo original, crea un directorio y escribe receipt.json al final. Conserve expected (bytes JSON UTF-8) y su sha256 por separado. receiptSha256 vincula el recibo completo y los hashes de las pistas. Python también acepta el formato anterior sin esta verificación adicional. Se rechazaron las carpetas intercambiadas en ambos sentidos y la sustitución conjunta de la voz inferior y su hash. El host gestiona las exportaciones completadas. Solo entre procesos de confianza sin conexión.

publishWithSources añade publicationId al informe y a cada grupo, y requestIds por voz al informe. Conserve el informe y los intervalos del host por separado, uno por grupo. renderPublishedWindows valida el lote antes de iniciar CLAP y devuelve outputs y un recibo JSON. receivePublishedWindows devuelve las salidas en orden o lanza una excepción. receive en Python verifica ambos relojes y devuelve diccionarios por intervalo. Los índices empiezan en cero. Coincidieron tres voces de 5512 cuadros a 44,1 kHz y dos cuadros aislados. Detecta confusiones en un entorno de confianza sin autenticar al remitente ni impedir duplicados entre procesos.

report.intervals enumera los fragmentos aceptados en orden de entrega. Cada entrada incluye el ticket local de la conexión y los objetos transport y pcm con rateHz, startFrame y frameCount. Conserva huecos y vecinos de interpolación. Un reintento completo reemplaza los fragmentos descartados. changes recoge ambas transiciones en orden de voz. El intercambio de bancos en ambos sentidos produjo la misma salida CLAP en las tres voces. Rechazar la voz inferior no alteró el historial.

publishWithSources(consume) comparte un único uso con publish. El consumidor síncrono recibe el resultado y un informe con stateSha256, storedProjectSha256 (null si todo es local), voices (voiceId, route, source) y changes (voiceId, route, from, to). local incluye síntesis reutilizada. Los cambios se comparan con la última entrega correcta. Una excepción consume el intento sin avanzar el historial. Una voz guardada nueva al recuperar requiere retryOnBankLoss y cumplir storedVoiceIds. Sin la primera autorización se informa bank-loss-opt-in-required con voiceId y route. Las tres pistas CLAP a 44,1 kHz coincidieron antes y después de restaurar el banco en Windows x64.

cancel() impide la entrega y deja terminar la lectura de respuestas pendientes. Si en ese momento se detecta la desconexión todavía se puede recuperar. Tras cancelar la recuperación se puede repetir recover con otra conexión. Un salto nuevo puede sustituir la recuperación, pero conserva la política de pérdida de bancos hasta la primera entrega correcta. Cancelar el reproductor anterior no afecta al actual. El host cierra los procesos sin uso.

Tras perder la conexión, recover(worker) repite la última solicitud entregada de forma síncrona en una conexión del host. Devuelve una promesa de entrega única o null si se sustituye. Conserva partitura, aprobaciones, permisos y referencia temporal original. Una nueva pista guardada exige retryOnBankLoss. Se rechazan archivos distintos, voces no autorizadas o la falta de una entrega anterior. Se puede reintentar explícitamente con otra conexión válida. Para intervalos separados solo se repiten los seleccionados. Sin arranque automático ni recuperación en el hilo de audio.

El host inicia un proceso hijo con tres tuberías por conexión simultánea. openWindowWorker(child, timeoutMs = 180000, startupSignal) devuelve una promesa con hello, nextTicket(), exchange(request) y close(). El límite se aplica por separado al saludo y a cada solicitud. La señal solo cubre el inicio. Un fallo de transporte cierra esa conexión. Espere close() incluso tras cambiar de conexión. Si hay una operación en curso se cancela. Se terminó el proceso Python anterior durante la solicitud nueva y en otra prueba antes de entregar el resultado. Sin reintento automático ni garantía de tiempo real.

Cree un destino por salida. replace valida el identificador, las aprobaciones del estado y archivo, la partitura y el saludo antes de retirar la sesión anterior. Si falla, la sesión actual sigue activa. Use conexiones independientes y cierre los procesos desde el host. Las promesas de render, renderRanges y reclock devuelven una entrega de un solo uso o null si se sustituye. publish(consume) llama una vez al consumidor síncrono y devuelve true. Tras usarla, otra solicitud, cancel, sustitución o close devuelve false sin entrega. El host gestiona el audio ya entregado. Probado en el host de referencia Windows x64.

En la primera carga Node verifica el tamaño y lee el mismo archivo abierto. En cada solicitud posterior Python comprueba una vez el OSTFP completo para las tres voces con un búfer de 64 KiB. Al llegar a 4 000 000 bytes comprueba el fin de archivo. Cambiar el último byte durante un lote detuvo la síntesis posterior e invalidó la caché del archivo. Al restaurarlo se recuperaron los mismos paquetes. Solo se midieron lecturas de aplicación, sin medir disco ni latencia.

El proceso híbrido conserva PCM inmutable ya decodificado y metadatos compactos de un archivo aprobado. Cada reutilización verifica el hash del proyecto, la identidad, los metadatos, el orden, las longitudes y los bytes de las voces y los límites. Si falla el hash de un banco se descartan sus pistas locales. Los bytes excluyen objetos de Python, hashes, PCM local y puntos de control. Sin medición de latencia ni memoria total.

El proceso híbrido por voces valida cada pista, omite la mezcla sin uso y reutiliza el audio guardado ya decodificado en la misma solicitud. La voz inferior procede del archivo. Las otras dos mantienen 925 920 bytes PCM en conjunto en cada solicitud, sin metadatos, puntos de control ni archivo. Se midieron operaciones y PCM, sin medir tiempo ni memoria total. La salida mezclada conserva el mezclador.

renderRanges(rateHz, ranges) solicita directamente de 1 a 64 intervalos absolutos positivos del archivo aprobado, ordenados y sin solapamiento, incluso antes de render. Máximo total de 2 880 000 cuadros de origen incluidos los vecinos de interpolación y 11 520 000 sumando las voces. Cada intervalo tiene su propio turno. La promesa devuelve grupos ordenados con transport o null por cancelación o sustitución. Se valida antes del envío. Una voz guardada sin permiso o un cambio entre audio local y guardado rechaza el lote sin repetir el intervalo completo. La referencia de reclock se mantiene. Solo se midieron solicitudes y salida nativa. El motor puede calcular frases completas.

Use las opciones de renderReclock del grupo completo y de 1 a 64 intervalos absolutos ordenados sin solapamiento y con longitudes enteras positivas. Se extraen las muestras necesarias de los paquetes verificados, incluidos los vecinos de interpolación. Se devuelve una lista de resultados de renderReclock en orden, omitiendo huecos. Un error lanza una excepción sin resultados parciales. En cada frecuencia, cinco partes unidas y dos cuadros aislados coincidieron con la salida completa de las tres voces. Un proceso por voz y parte, solo sin conexión. Se limita la salida, no la síntesis.

Ejemplo opcional para Windows x64. El host proporciona una carpeta de confianza con host.exe y voice.clap, coordenadas y aprobaciones independientes. Se unen los recibos, se compara todo el PCM de origen con el archivo aprobado y se comprueban permisos antes de aislar cada voz. Devuelve rateHz, startFrame, frameCount, format y stems (Map por ID). Un error lanza una excepción sin resultado parcial. Dos o tres voces, bloques de 1 a 512 cuadros (257 por defecto). Se midieron tres voces con la inferior guardada y 70 515 muestras coincidentes. Interpolación lineal, un proceso por voz, solo sin conexión. Sin evaluación auditiva ni de aliasing.

Tras aceptar render, reclock(rateHz, maxFrames) solicita el mismo intervalo a 44100, 48000 o 96000 Hz. Ambos límites se redondean hacia arriba con razones enteras desde el último render explícito aceptado. Un salto rechazado conserva la referencia. La promesa devuelve el grupo con transport (rateHz, startFrame, frameCount) o null si otra solicitud lo sustituye. Se rechaza si falta la referencia, el intervalo queda vacío o se superan 64 partes. maxFrames limita cada fragmento inicial en cuadros del host. Un reintento completo autorizado puede superarlo. PCM permanece a 48 kHz sin remuestreo.

Las sesiones persistentes copian storedVoiceIds al crearse. Para renderWindows y renderWindowsWithReceipts se indica en host. Cada respuesta verificada determina la aceptación porque los bancos pueden volver. Un fragmento denegado detiene el grupo antes de otra solicitud o reintento. Un salto denegado conserva el historial aceptado. Se puede continuar en la misma conexión tras la recuperación. La lectura directa del archivo es independiente.

El host limita por voz el audio revisado de OSTFP con storedVoiceIds. Omitir conserva el comportamiento anterior y [] prohíbe todo audio guardado. Se copia la lista al inicio. Se rechazan ID vacíos, repetidos o desconocidos. Si falta un banco sin permiso, se detiene el envío. Una pérdida posterior puede consumir trabajo, pero un recibo no autorizado invalida todo el grupo con diagnostics (stored-voice-denied, voiceId, route). Siguen vigentes la verificación y retryOnBankLoss. Windows x64 con Node y CPython, dos ediciones de tono y cambio de tempo. 96 kHz solo para posiciones.

Al reconectar, retryOnBankLoss vale false por defecto. Actívelo solo si el anfitrión autoriza usar el OSTFP aprobado para nuevas ausencias. Los cambios de registro al inicio aparecen en recovery.bankChanges con voiceId, route, from y to. Consulte windows[].receipt.voices para saber qué audio se utilizó. Un resumen incorrecto del banco o del proyecto impide la entrega. En /4 coincidieron ambas voces de 18000 muestras tras la pérdida y la recuperación.

Para un grupo sin conexión, launch() devuelve de forma síncrona un proceso nuevo de confianza con tres tuberías. La función se ocupa de cerrarlo. timeoutMs se aplica al inicio y a cada respuesta por separado (180000 por defecto, cierre 5000 ms). reconnect está desactivado por defecto. Al activarlo se permite un reinicio completo tras perder la conexión, conservando la partitura, las ediciones y el OSTFP aprobados. recovery contiene reason, phase y lastTicket o null. retried indica el reintento por cambio de fuente. La cancelación, los números incorrectos y los errores de contenido impiden reconectar.

Use una conexión serie por sesión. render(rateHz, firstFrame, counts) devuelve el resultado completo o null tras cancel() o una solicitud posterior. Solo se envía la última solicitud pendiente tras leer la respuesta en curso. Un segundo cambio de fuente invalida el grupo. Un error de transporte o un número de respuesta incorrecto cierra la sesión. El anfitrión controla el tiempo de espera y el cierre del proceso. close() cancela la salida pendiente e impide nuevas solicitudes.

En el hilo de control, renderWindowsWithReceipts acepta de 1 a 64 intervalos contiguos. La promesa devuelve packets unidos a 48 kHz, windows con packets y receipt por intervalo aceptado y el indicador retried. Al cambiar de fuente se permite un único reintento completo. Solo se conserva ese resultado. Si falla un fragmento o el reintento, no se entregan datos parciales. Coincidieron 6000 muestras por voz con solicitudes a 96 kHz y con renderWindows a 44,1 kHz. No se midió el remuestreo físico.

Consulte error.diagnostics al rechazarse un salto. El prefijo stored-project- señala un fallo del proyecto sin voiceId. Las terminaciones missing, unavailable, too-large, digest-mismatch y rejected indican archivo ausente, fallo de lectura, más de 4 000 000 bytes, resumen distinto o rechazo del lector con resumen correcto. La solicitud 14 detectó primero el banco y la 15 el OSTFP sustituido. Restaure los bytes aprobados y use otro número de solicitud. La 17 detectó el cambio con igual ruta y tamaño incluso con caché. Un rechazo no entrega PCM ni modifica el historial.

Con dos bancos independientes, las primeras siete solicitudes pasaron de cinco llamadas de síntesis a tres. Las tres voces coincidieron con el PCM original a 48 kHz en [34000,40000), incluido el cambio de tempo. La caché híbrida conserva una síntesis local por voz como máximo. Durante la ausencia se usa solo el OSTFP verificado para esa voz. Al volver deben coincidir la identidad del banco, el comando y la solicitud. La solicitud 11 no devolvió PCM y descartó la voz intermedia y el archivo decodificado. Tras retirar el banco incorrecto se verificó el OSTFP de nuevo. La solicitud 12 pasó de dos llamadas a cero. La 13 sintetizó solo la voz intermedia.

Use createSeekSession(score, hello) por conexión. prepare(ticket, rateHz, firstFrame, frameCount) exige números crecientes y sustituye la solicitud pendiente. cancel() descarta su respuesta sin detener el proceso. accept(reply) consume la solicitud una sola vez. La primera ventana verificada fija la referencia. Después changes indica voiceId, route, from y to. La caché cuenta como local. Cada ventana aceptada coincidió con 18000 muestras por voz a 48 kHz. Con --reuse-hybrid las seis solicitudes pasaron de cinco llamadas de síntesis a tres. Al cambiar rutas solo se reutiliza audio local si coinciden el archivo aprobado, la partitura, el reparto, las ediciones, la revisión, el comando y la solicitud de voz. Se mantienen la verificación del archivo y la comparación del PCM local.

El lector Node mantiene seek.accept(reply) y añade seek.acceptWithReceipt(reply). Devuelve packets y receipt juntos tras verificar todas las voces. Una fuente almacenada falsa o una diferencia de PCM produce un error. La tabla mide /4 sin el banco guest y con caché híbrida. La última fila verifica el intervalo a 96 kHz y las muestras de origen a 48 kHz. No se probaron el remuestreo ni la reproducción física.

El ejemplo Node bakeReviewedTake(python, {request, reply, held}, voiceOrder, options) devuelve score en bytes y los objetos state y project con bytes y sha256. Para referencias indique los paquetes en held. Fuera del hilo de audio se sintetiza la obra completa con recursos locales y se valida el intervalo con el SDK TypeScript compilado. Faltas y discrepancias producen errores. Sin proceso de síntesis se permite la reproducción explícita del OSTFP verificado. El cambio automático requiere confirmar la ausencia de un banco registrado. Compruebe la resíntesis por separado.

El ejemplo Node retryCastSingers(candidate, report, hello, ticket, changes) devuelve una solicitud de revisión para una lista no vacía de voces rechazadas sin duplicados. Cada entrada usa la misma revisión y los campos de retryCastSinger. Un error invalida toda la lista. En el modo secuencial use la última solicitud y respuesta. Sintetice solo tras aprobar todas las voces. Ambos métodos produjeron el mismo PCM a 48 kHz en [90000,108000) en procesos independientes.

El ejemplo Node retryCastSinger(candidate, report, hello, ticket, change) devuelve otra solicitud de revisión tras un rechazo de idioma o fonema. Requiere perfil fijado, número nuevo, selección actual y sustitución registrada con su inventario por idioma. Rechaza datos caducados, otra voz o la misma selección. Corrija aparte la notación o el idioma ambiguo. Conserve la toma hasta validar la nueva. Se comparó el PCM sin medir la reutilización de caché.

El ejemplo Node 24 retryCastNotation(candidate, report, ticket, edit) devuelve una nueva solicitud de revisión para unmapped-token o unsupported-notation. Indique un símbolo IPA y un número de solicitud nuevo. Se rechazan un resumen obsoleto, un evento ajeno o un símbolo vacío. Solo el evento elegido pierde su espacio de nombres. Se genera otro JSON y se conserva el original. Corrija los errores restantes y compruebe la voz antes de sintetizar.

[La prueba Python](../../../../../../examples/sdk/offline-singing/check_cast_preflight.py) contrasta 45 símbolos X-SAMPA locales con Node. Solo verifica la conversión. Un símbolo desconocido o con espacio de nombres detiene el cálculo temporal. Cada evento afectado exige un aviso con trackId, clipId y performanceId coincidentes. Las demás voces quedan sin comprobar.

[Node](../../../../../../examples/sdk/offline-singing/cast_receiver.mjs) contrasta el IPA con los eventos y la tabla X-SAMPA local. Con notación resuelta y política lingüística exige un aviso por evento incompatible. [La edición](../../../../../../examples/sdk/offline-singing/check_cast_preflight.mjs) conserva «ah» y su lectura, añade una opción IPA inglesa y cambia A por i en la voz principal. Se revisan la partitura y el inventario nuevos. La voz inferior conserva el PCM en [90000,108000).

El anfitrión Node ordena error.pronunciationIssues por voz guardada. Seleccione con voiceId y eventId. text y pronunciation proceden de la unidad original o valen null si faltan. Los errores de idioma y fonema incluyen la nota y el intervalo de la partitura a 48 kHz con fin exclusivo. Puede faltar el tiempo en errores de notación. En 25–30 solo se restauró el inventario. El PCM y la exportación coinciden con la ejecución en frío.

Los errores de revisión identifican las rutas propuestas. Para pronunciation-blocked, error.checks[voiceId].diagnostics indica evento, unidad de letra, nota e intervalo de fotogramas. keepOnPronunciationBlock permite mantener la conexión tras un rechazo verificado de idioma o fonema. Ambas opciones están desactivadas por defecto. Se conserva la toma anterior. Tras corregir la tabla o restaurar el banco, use dos identificadores nuevos. Se probó un inventario IPA japonés limitado manualmente.

keepOnBankMismatch: true mantiene la conexión tras un rechazo solo si la revisión o la síntesis devuelve exclusivamente bank-digest-mismatch y el receptor verifica todas las voces afectadas. Se conserva la toma anterior y se devuelve el error. Restaure los bytes originales antes de reintentar. Otro registro requiere otra conexión. En /4 y /5 se modificó el contenido sin variar el tamaño. Tras restaurarlo se sintetizaron dos voces y se reutilizó la tercera.

Use un proceso por editor con registros fijos y solicitudes en serie. openRecoveryWorker(session, child, timeoutMs = 180000, startupSignal) gestiona el proceso. run(ticket, {change, renderTicket, timeoutMs}) devuelve Promise<boolean>. Cada intercambio tiene un plazo. Se rechazan la concurrencia, retry y onMissingBank. Por defecto, tras cancelar o rechazar una solicitud enviada o cambiar el registro, abra otra conexión. Espere a close(). Se contaron síntesis sin consultas de capacidades. PCM y JSON coincidieron con un proceso nuevo. No se midió latencia.

Con --state-reuse el proceso anuncia stateReuse = ostfpcm1-sha256/1. Solo la solicitud de síntesis incluye knownStates de las voces intactas. En las pruebas se recibieron dos referencias stateSha256 y el state completo de la voz inferior. El JSON guardado coincidió byte a byte con la transferencia completa en /4 y /5. Cada paquete omitido ocupaba 12024 bytes antes de Base64. Un proceso nuevo sintetizó todas las voces. Una referencia incorrecta invalida el grupo.

Si languagePolicies es null en /4 o /5, indique en change.languagePolicies todas las voces tras el cambio. Se rechazan vínculos ausentes u obsoletos antes de iniciar el proceso. Un fonema no admitido en cualquier voz impide sintetizar. Si ya hay políticas solo se admite change.policy para la voz elegida. Al volver a abrir la nueva revisión se comprueban las rutas actualizadas. La prueba usa tablas IPA manuales para ja, en, es, zh y fr.

Un informe missing-bank o bank-digest-mismatch debe incluir todas las voces del registro afectado. Si faltan voces se rechaza antes del reintento y se conserva la fuente. omitted enumera las voces omitidas en el orden guardado. diagnostics conserva el informe original. Registros distintos se comprueban por separado aunque los archivos sean idénticos.

Dos bancos independientes en /4 y /5. Si el proceso de reserva comunica problemas distintos al inicio o tras sintetizar, ambas voces conservan la fuente anterior. El error incluye confirmation.reported y confirmation.observed con phase, ticket, active y voices en el orden guardado. Cada voz afectada incluye voiceId, route, status y, si procede, fields. El error original se conserva en cause. Una discrepancia no autoriza la reproducción del archivo.

El proceso local con perfil fijado vuelve a comprobar los bancos antes de publicar la región. Con onMissingBank en stored y un reintento disponible, un error exclusivamente missing-bank permite solicitar un saludo nuevo. Solo las mismas voces ausentes con hashes registrados coincidentes autorizan el grupo guardado. Si hay recursos se exige una síntesis verificada. Sin reserva, con un hash distinto o confirmación incoherente se conserva la fuente y se devuelve un error. Un saludo guardado no sirve. La prueba retira el archivo después de calcular el PCM y antes de publicar la caché.

Llame a refresh con un identificador nuevo tras cada cambio. Mantenga la ruta registrada y el hash esperado aunque falte el archivo. Con onMissingBank en stored, recover y run devuelven {mode:"stored",ticket,missing} si al inicio solo falta un banco registrado que coincide, {mode:"local",ticket} tras verificar la síntesis o {mode:"superseded"} al cancelar. Se elige todo el grupo guardado antes de enviar la partitura. Rutas desconocidas, hashes distintos y errores de transporte se rechazan. Sin vigilancia automática. No combinar con cambios temporales. Sin la opción se mantiene el booleano. Se comparó el PCM fuente de 48 kHz, sin salida de dispositivo.

Tras confirmar el cambio en /2, /4 o /5, exportRecast() devuelve una copia del estado y su SHA-256. Rechaza operaciones pendientes y sesiones sin cambio activo. Guarde ambos hashes por separado. Crear el OSTFP requiere recursos y ajustes coincidentes. En /2 se comprueban los bytes del reparto. Si falla la creación, puede quedar el JSON. La reproducción guardada no requiere Python ni banco. La nueva síntesis usa la partitura original y los recursos nuevos. En Windows x64 se compararon ambas voces durante 231480 fotogramas en /2 y 5000 en /4 y /5.

En /4 y /5 con políticas guardadas se requiere el inventario IPA del nuevo cantante por idioma. Reserve identificadores crecientes para revisión y síntesis en cada intento. timeoutMs se aplica por fase. La reserva repite la revisión. Una pronunciación no admitida devuelve error.checks antes de sintetizar. Se conservan tiempos y voces sin editar. El ejemplo /2 omite la revisión. Se excluye /3. Si el mapa es null, indique las políticas de todas las voces.

Prueba temporal de una voz solo para /2. En recover o runner.run indique la selección guardada current y la nueva selection registrada por el anfitrión. Ambas voces deben estar disponibles. El anfitrión conserva la posición. Cada intento comprueba el perfil y los recursos. La voz intacta debe coincidir en todo el PCM y el identificador. Una solicitud sustituida devuelve false. Un error conserva la fuente anterior. activeChange() devuelve una copia o null. Antes de otro cambio use useStored() o recupere la selección original. No se modifica el archivo ni se reutilizan aprobaciones de /3–5.

Si se rechazan recursos, error.recovery identifica el intento y la fuente conservada (local o stored). La fase hello detecta ausencias, rutas sin registrar o cambios antes de enviar la partitura. En response solo se vinculan missing-bank y bank-digest-mismatch a las rutas guardadas de voces conocidas con banco y sin duplicados. Los demás errores conservan sus detalles. No hay sustitución ni reintento por discrepancia. La prueba 80 modifica el archivo en la misma ruta tras el saludo.

`runner.run()` conserva `OSTF_RECOVERY_STARTUP_TIMEOUT` y añade `startupStage` al error final (`queue` antes del lanzamiento o `hello` al esperar el saludo). Durante el cierre solo puede esperar una solicitud. Otra solicitud o useStored() cancela la que espera (false) sin esperar el cierre. Si vence el plazo de inicio en cola se permite un intento de reserva. En la prueba IPC vencieron ambos intentos y se cancelaron 32 solicitudes sin lanzar procesos. Tras el cierre, la solicitud 74 reprodujo ambas voces guardadas con exactitud.

Ejemplo sin conexión en Node. Use un runner por sesión. El anfitrión elige comandos de confianza e identificadores nuevos. El inicio incluye la cola y la respuesta incluye el cierre, con límite adicional en ms. El siguiente proceso espera el cierre del hijo directo. Una salida con error descarta la respuesta y conserva el audio guardado. Windows x64, 9 cierres y máximo 1 simultáneo. Sin gestión de descendientes ni prueba en DAW en tiempo real.

Puede pasar el saludo existente o una función asíncrona hello(signal) que abre la conexión y devuelve el saludo. La función requiere startupTimeoutMs (entero de 1 a 2147483647). retry.startupTimeoutMs hereda ese valor si se omite. El plazo de inicio genera OSTF_RECOVERY_STARTUP_TIMEOUT antes de enviar la partitura. El inicio y la respuesta comparten un solo reintento. El host gestiona el cierre. En la prueba con límite de 25 ms, el host terminó el proceso Python que no respondía y abrió el de reserva. Solo este recibió la partitura. Los límites de 30 y 90 segundos son ejemplos.

Indique retry.timeoutMs o déjelo sin definir para heredar timeoutMs. Cada plazo empieza al enviar la solicitud tras el saludo. En checkDualRecovery dos procesos Python ejecutaron el mismo motor y sintetizaron ambas voces por separado. La prueba retuvo la respuesta principal (21, límite de 15 ms). Se leyeron 257 cuadros guardados durante el reintento (22, límite de 90000 ms) y 257 locales al aceptarlo. Ambos grupos completos de paquetes a 48 kHz coincidieron con la toma aprobada. La respuesta tardía tras useStored() no cambió la fuente. Los plazos son parámetros de prueba. No se evaluaron tiempos de arranque ni motores diferentes.

El parámetro opcional timeoutMs admite enteros de 1 a 2147483647 por intercambio asíncrono. Si omite ambas opciones no hay plazo. Por defecto solo se reintenta al vencer un plazo. Use otra conexión con su propio hello y un ticket mayor sin usar. Se vuelven a verificar el registro y el audio. Al agotar el plazo se rechaza con TimeoutError, código OSTF_RECOVERY_TIMEOUT, ticket y timeoutMs. Se conserva la mezcla. Otra solicitud o useStored() termina la espera anterior con false. Transmita AbortSignal para liberar recursos. No interrumpe código síncrono ni detiene procesos por fuerza. Se simularon esperas de 15 ms, reintentos y respuestas tardías sin medir latencia de dispositivo.

Use el handle verificado de assessCastRecall y conserve la posición en el host. read(rateHz, first, count) devuelve mode, start, frames y paquetes OSTFPCM1 de 48 kHz para el intervalo solicitado dentro de la toma. recover(hello, ticket, exchange) exige números crecientes. Solo cambia el grupo si coinciden identidades y resúmenes. Devuelve true al aceptar, false si se sustituye la solicitud y rechaza los fallos activos sin cambiar el audio. useStored() invalida las respuestas pendientes y vuelve al archivo. Solo para el hilo de control. En dos voces coincidieron la unión durante la espera de Python y los paquetes para 44.1, 48 y 96 kHz. Se retrasaron respuestas de prueba. Sin pruebas de latencia de dispositivo ni escucha.

En el hilo de control use los resúmenes aprobados por separado. Un estado o partitura incorrectos generan una excepción. Pase null sin motor u omita los dos últimos argumentos para no abrir el archivo. resources.voices detalla problemas por voz. resources.ready solo indica disponibilidad declarada de materiales. playback.ready exige pistas aprobadas y resúmenes de paquetes verificados. Para reproducción explícita use handle.saved(). La conmutación automática también exige que falte un banco registrado con el resumen previsto y que las demás rutas sean compatibles. Se comprobaron once casos y dos rechazos de identidad con dos voces a 48 kHz, sin DAW comercial ni escucha.

La prueba independiente --recall-rate entrega a GroupHandoff los resultados preparados tras perder o recuperar el banco. El hilo de control publica ambas voces durante la reproducción simulada de CLAP en bloques de 257 fotogramas. A las tres frecuencias, la entrega puntual usó un fundido de 480 fotogramas de origen. Si llegó tarde, se mantuvo el par anterior incluso al retroceder. Otra voz inferior permite detectar un cambio omitido. La síntesis y la comprobación del archivo son previas. No se midieron plazos de hardware.

Por defecto, perder un banco entre intervalos invalida el grupo. Con host.retryOnBankLoss en true, prepareTransportCast y prepareCast pueden repetir una vez el intervalo entero si desaparece un banco identificado y hay audio OSTFP aprobado. Deben coincidir el archivo, los bancos ausentes, las voces guardadas y los identificadores de síntesis. Ante rutas sin registrar, otro cambio o una edición obsoleta, conserve el grupo anterior. Se retiró el banco inferior tras 257 fotogramas a cada frecuencia indicada, con la reproducción detenida.

En el hilo de control, pase intervalos contiguos como en joinTransportCast. Al volver el banco inferior después de los primeros 257 fotogramas, se descartó la secuencia mixta y se solicitó una sola vez el intervalo de ambas voces con las muestras de interpolación. Reproduzca solo el intervalo solicitado. Una generación obsoleta, una aprobación incorrecta o un hueco invalidan el grupo. CLAP coincidió con la reproducción completa a las tres frecuencias.

Use prepareCast en el hilo de control. Con fuentes estables no hay petición adicional. Una transición de audio aprobado a todas las voces locales solicita una sola vez el tramo completo con un ticket nuevo. El anfitrión asigna tickets crecientes y comprueba la generación antes y después del intercambio y al aplicar el resultado. Si vuelve el audio guardado, cambia el identificador o la generación o se daña la respuesta, conserve el grupo anterior. El ejemplo replaceGroup sustituye el grupo con el procesamiento detenido.

Para unir intervalos contiguos del mismo proceso, pase como quinto argumento el SHA-256 del OSTFP aprobado por separado. Cada respuesta con audio guardado debe coincidir. Mantenga fijos el archivo, las rutas sin registrar, los bancos ausentes y la fuente de cada voz. Se admite la caché local. Si vuelve un banco, conserve el grupo anterior y solicite el intervalo entero. El proceso local de confianza verifica el archivo y sus pistas.

La tabla compara una ejecución antes y otra después de reutilizar la respuesta verificada con --reuse-hybrid. El comando mide la versión actual. Se midió desde la serialización del mensaje hasta comprobar ambas pistas PCM, sin arranque ni reproducción. Se comprueban en cada salto el SHA-256 del archivo completo, la caché y el intervalo. Se rechazaron cambios del mismo tamaño y datos dañados. La mediana supera los 200 ms del tramo y depende de la carga.

Para saltos repetidos añada --reuse-hybrid a --fallback y --hybrid. Actualice antes el receptor para aceptar reused en voces disponibles. Cada solicitud verifica el OSTFP aprobado, reparto, tiempos, capacidades e identidad. Solo se reutilizan pistas locales completas e idénticas. Una solicitud correcta totalmente local o totalmente guardada vacía esta caché. Se cuentan únicamente llamadas de síntesis, sin consultas de capacidades ni lecturas del archivo.

El receptor Node compara la última solicitud del anfitrión, la respuesta, el orden de voces y la aprobación independiente. Devuelve un Map ordenado o lanza un error. El anfitrión consume el ticket una sola vez y conserva las voces anteriores si falla. Se presupone un proceso local de confianza. La prueba sin conexión en Windows x64 con dos instancias CLAP a 48 kHz verificó 983 520 muestras. Al truncar la segunda voz, ambas conservaron el tramo anterior. Sin prueba en un DAW comercial ni cambio en vivo.

Con --hybrid y --fallback se sintetizan las voces disponibles (full) y se recuperan las ausentes (stored). Sin --hybrid se conserva el grupo guardado si falta alguna voz. Compruebe storedProjectSha256 y reuse.mode. Se verifican todas las identidades y tiempos antes de sintetizar. Un cambio de partitura invalida la recuperación. Por defecto el modo combinado procesa voces completas sin actualizar la caché. Node verificó 231480 muestras y un tramo de 9600. La prueba del proceso confirmó también la selección inversa y la ausencia total de motores.

Con --fallback el anfitrión proporciona un OSTFP aprobado y su SHA-256 independiente. Por defecto, la ausencia de rutas o bancos permite usar todas las pistas guardadas. Un banco distinto produce un error. Conserve el archivo original y envíe castBytes en base64 junto a cast. Se requieren pistas individuales con identificadores, sin ajustes adicionales. Compruebe storedProjectSha256 y reuse.mode antes de reproducir. En Windows x64 coincidieron dos pistas de 231480 muestras y un intervalo de 9600. Se rechazaron nueve casos. Sin prueba entre equipos ni DAW comercial.

## zh

可选的 protectLoop 以宿主帧固定原始循环区间，含起点、不含终点。宿主应保留每个声部完整且已核验的 selectionImpact.loopEvents。搜索和 advance 最多扩展到所有声部中最近的区间外音符或音素边界。可在 protection.edges 查看声部、事件及音素所对应的歌词单元 ID。从元音开始时，同一歌词单元的前置辅音也保留在区间外。时刻缺失或无效可能导致准备失败。仅保护谱面区间，尾音或插值仍可能带入相邻声音。

首次调用带 maxIncrease 的 advance 前，以宿主帧为单位调用 suggestLoop(rateHz, loopStart, loopEnd, earliestStart, latestEnd)。含原区间最多 4096 对边界。只对超限循环向外扩展。各声部的测量值均不得增大，且每个告警声部的最大跳变必须下降。按最小峰值、最少扩展帧数、最小起点偏移依次选择。无合适方案时 candidate 为 null。检查 isCurrent() 后将认可的边界显式传给 advance。表中使用双声部标记。循环长度会改变，宿主须保护相邻歌词和拍点。

调用 advance 前可检查旧版循环、首次切换及新版后续循环边界处相邻宿主 float32 采样的绝对差。可选 maxIncrease 为非负有限线性振幅。任一声部增量超限时，首次折返即结束预留，返回全部旧声部，seamReport.blocked 为真，switchOffset 为 null。等于上限时通过。省略选项保留原行为。示例中的零为测试值。此检查不修整波形，也不判断听感。

离线折返切换时使用 prepareLoop(packet)，向返回的 advance 传入与 readVoiceLoop 相同的参数。switchOffset 为 null 时，保持采样率和循环区间不变，从 nextFrame 继续。位置不连续时抛出异常。首次折返时同时切换全部声部。switchOffset 表示使用 previousRevision 的帧数，可等于 count。此后用 readVoiceLoop 读取。预留取消、被替代或已采用后，advance 返回 null。切换使用 Node 标记数据验证，未测试 CLAP 实时切换或淡化。

在控制线程以宿主帧为单位调用 readVoiceLoop(rateHz, first, count, loopStart, loopEnd)。first 位于含起点、不含终点的循环区间。pcmF32LE 按声部 ID 提供单声道 float32 LE 缓冲区。从 nextFrame 继续读取。采用新版本后旧结果失效，使用前请检查 isCurrent()。每次最多 288 万帧，所有声部合计最多 1152 万个采样。Node 使用标记验证了整个循环，CLAP 仅比较折返后音符开始的 320 帧。未测试交叉淡化和实时循环。

各声部 PCM 起点不同时，在控制线程调用 readVoiceBlocks(rateHz, first, count)。先将各输出清零。对于 body 非空的声部，从宿主绝对位置 body.first 处理 body.packet（OSTFPCM1）共 body.count 帧，写入各输出的 leadingSilence 帧偏移处。表中主声部辅音比音符提前 62.5 毫秒。使用标记 PCM，Node 验证了完整区间，本地 CLAP 验证了音符开始后的 320 帧。已保存的渲染凭据仍需共同起点。

各声部起点相同时，在控制线程调用 readBlock(rateHz, first, count)，宿主起始帧不得为负。先将输出清零。若 body 为 null，则整段静音。否则从绝对位置 body.first 处理 body.packets 共 body.count 帧，写入输出的 leadingSilence 帧偏移处。前后静音均以宿主帧为单位。起止位置均向上取整，避免首个采样提前混入上一帧。Node 验证完整块，CLAP 验证有效区间。

对于起点相同的声部，readThroughTail(rateHz, first, count) 返回与 read 相同的数据结构。只在播放副本中为较短声部补零。最后一个宿主帧必须位于最长声部结束前，若插值所需的右侧采样越界则取零。撤销时使用新版本号，以已采用的请求和未补零的 PCM 为基准。表中为测试标记值。

每次编辑或更换歌手时，在控制线程上预留严格递增的版本号。即使新版本的基准不匹配，旧预留也会失效。过期的 prepare 返回 null。调用 cancel 或再次预留后，commit 返回 false。只有成功提交才会一起切换所有声部。read 在共同区间内复制各声部的 OSTFPCM1 数据，包含插值所需的相邻采样。请保留宿主原始播放位置。本地 CLAP 测试使用标记 PCM 和 1、257、512 帧的块，未测试实时切换。

使用 patches=True 时，stems 的每个声部包含 header 和 payload。将 payload 解码为 Node Buffer，held 为声部 ID 到上次 PCM 缓冲区的 Map。宿主独立保存当前审核信息和各声部目标 PCM 哈希 afterSha256。上图仅统计修改一帧时的音频数据，不含头部和测试编码。receiveSelection 返回新的 Map，失败时抛出异常并保留 held。切换前再次核对版本与歌手。输出为含尾音的 48 kHz 数据。标准输入仅供测试。

仅当所有先前声部均通过核验且无声部被阻止时，才提供 renderSelection。已核验输入保留在内存中。工作线程调用 exchange(voice, request)，返回包含延迟和尾音的引擎响应。即使独唱，也会按声部返回全套 request、report 和单声道 PCM16LE 字节，位置见 report.outputPcm。检查已结束时返回 None。核验或适配器异常会向上传递，不返回部分结果。失败时保持原有播放。采用前，由宿主重新检查 revision、sourceSha256、selectionSha256 和当前歌手及音源绑定。

可选的 previous_render_dir 指向可信本地目录，其中包含所有声部的编号文件 .request.json、.report.json 和 .wav。控制线程按声部 ID 核对完整的上次请求、PCM 和适用的检查点。出现差异即停止检查。省略目录时 priorVerified 为假，区间仅为估算。使用 resume 时，reuse.render 先核对重叠部分，再替换至尾音结束。处理期间请保持快照不变。哈希无法认证发送者。

提供前一次或本次 offline-selection/1 数据及其 SHA-256 后，即使独唱，selectionImpact 也会比较全部声部。省略的一侧使用基础 IPA 策略。changedPhonemes 使用 hostRateHz，计算上下文 render 和 PCM 替换区间 replace 使用 engineRateHz，以 startFrame 和 frameCount 表示。上方模拟示例包含 1440 帧前瞻。若 blocked 为真，请停止处理该声部。使用 unchanged 或 window 前，须根据 previousRequestId、乐谱和发音策略核对上次的 PCM 和处理凭据。无法确认时使用包含尾音的 full。检查过程不生成音频。

同时传入 offline-selection/1 字节和 SHA-256。即使只读取独唱声部，也须提供全部声部的能力信息和歌手身份。过期或无效选择会在读取前引发 ValueError。appliedAlternatives 覆盖整批选择，并反映在所选音素、元音区间和诊断中。prepareSelection 在保留行上追加新确认。PCM 未更新，因此每块包含 selectionSha256 和 selectionRendered=False。若复核后移除全部行，请省略这两个参数。

出现冲突后使用与 inspect_saved_selection 相同的输入，仅添加用户确认的更改。replacements 提供声部、歌词单元、当前 selectionId 和 symbols。仅对 no-current-issue 使用 retirements，提供 voiceId、unitId 和保存时的 selectionId，不含 symbols。每项冲突需要一个决定。缺失、过期、多余或重复的决定引发 ValueError。返回复用行 reusedSelections、移除行 retiredSelections、复核结果 report 和按原顺序重建的 payload 字节。全部移除时 payload 为 None，状态为 no-selection。另请检查 blockedVoices。此操作不修改文件或音频。

无需待审核版本或启动引擎即可复核。传入当前文件、IPA 策略、已保存选择的原始字节与独立保存的 SHA-256，以及全部声部的可信能力信息和预期歌手身份。language_policies 可选。输入无效时引发 ValueError。current 表示选择仍有效，其他发音问题请检查 blockedVoices 和 voices。conflict 返回 recovery，不应用任何行。可复用的行需加入新的批次。文件字节变化可能导致两个声部的选择均失效。此检查不验证音源安装或音质。

歌手检查计划提供 prepareSelection(selections=rows)。提交非空的已确认列表，每组 voiceId 和 unitId 仅一行，使用确认时显示的 selectionId。全部有效时返回 UTF-8 JSON 字节（最多 65536 字节），审核失效时返回 None。无效输入引发 ValueError。选项过期或不可用时，异常的 report 包含 conflicts 和 recovery.reusableSelections。不会应用任何更改。合成前请用当前文件、发音设置、歌手身份及引擎能力调用 negotiate.run，指定 inspect_only=True 和 apply_ipa=payload 重新检查。

include_issues=True 在 offers 中按 voiceId 和 unitId 提供当前区间的诊断候选。即使只读取元音的一部分，候选仍是文件中该歌词单元的完整 IPA 序列。无候选时 alternatives 为空，selectionId 为 null，noAlternativeReason 给出 explicit-timing 或 language-inventory 等原因。读取不会自动更改发音。用户确认后，合成前应使用当前文件、发音设置和歌手重新检查 offline-selection/1。48 kHz 预检确认切换歌手后会拒绝旧选择。

诊断包含原始显示歌词 text、读音 pronunciation 和选择后的 startTick、endTick。仅在沿用原 ID 时填写 sourceEventId，重新分段后为 null。sourceOverlaps 按顺序列出与所选音素在时间上重叠的原音素，区间不含终点。时间重叠不代表发音等价。各项保留原音符、标记方式、符号和完整宿主帧范围。offset 与 frameCount 表示本段内与可见诊断的交集，无交集时为 null 和 0。完整划分见 timingChanges。

完成歌手检查后设置 include_issues=True，会在各 pitchRuns 段内或 readSpan 返回块中添加按声部分组的 issues。默认 False，非布尔值或未检查歌手时引发 ValueError。codes 按所选事件汇总不支持的音素、语言限制和无匹配候选（no-compatible-candidate）。checkedSymbol 是预检使用的符号，即使没有选中候选也会显示。startFrame 与 endFrame 为宿主采样率下完整音素的绝对位置，不含终点。offset 和 frameCount 仅表示该段内的重叠部分。空列表仅适用于本段，整个声部的状态请查看 singerReview。

将 sdk/python/src 和 examples/sdk/offline-singing 加入 PYTHONPATH。除已核对摘要的发音选择外，为每个选中声部传入可信的 singer_caps 和独立保存的 singer_bindings。可用 language_policies 按声部指定 singerBinding 与 ipaByLanguage。身份不符时引发 ValueError。检查时不启动引擎。candidateRank 从1开始，适用于整个歌词单元。缺少能力信息时有序候选的 pendingSinger=true。无匹配时 pendingSinger=false，symbol 和 candidateRank 均为 null。各声部的 blocked 包含窗口外的不支持音素。诊断位置的采样率见 diagnosticRateHz。仍可读取比较 PCM，其来源由宿主管理。

include_lyrics=True 同时请求音高。read 在 pitchRuns 各段内添加 lyrics，readSpan 在块中添加 lyrics。每个声部包含当前歌词单元副本 units、原始 phonemes 和引擎替换前的 selectedPhonemes。通过 unitId 查询显示歌词 text、读音 pronunciation 及候选 phonetics。提前辅音的 noteId 可指向稍后开始的音符。startFrame 和 endFrame 为完整音素的绝对位置，不含终点。offset 和 frameCount 表示单次播放中的可见部分。未明确选择时 language 为 null。候选尚待歌手能力确认时 pendingSinger=true、symbol=null。默认 False，非布尔值引发 ValueError。

read(include_pitch=True) 增加 pitchRuns，最多包含开头片段、完整循环和结尾片段三段。各段 startFrame 为绝对位置。pitch 按 readSpan 格式提供每个声部一次播放的数据，音符偏移量相对于段首。repeatCount 包括第一次播放。第 i 次播放从零计数，返回 PCM 内的位置为段 offset ＋ i × frameCount ＋ 音符 offset。PCM 已包含全部循环和淡化，无需重复音频。省略该选项时返回原有结构。

readSpan(include_pitch=True) 按所选声部返回与块重叠的音符 pitch。每段含 noteId、midi、块内偏移 offset、绝对区间 [startFrame, endFrame)、curveId、interpolation 和 points（绝对帧 frame 与相对 midi 的音分差 cents）。step 与 linear 保留内部控制点和首尾采样值，末帧为 endFrame−1。曲线外保持端点值，无曲线时 ID 为 null、音分差为零。数据表示引擎添加表现力前的目标音高，未测量音频实际音高。该参数为布尔值，默认 False。

symbol_span 跨音符选择同一显式 symbolIndex。省略 cues 时只比较 active 和 held。span 的 startFrame、endFrame 和 parts 表示完整音素，visibleStartFrame 和 visibleEndFrame 表示一次播放与窗口的交集，均不含终点。occurrence 从零开始仅计算有交集的轮次，包括不完整的第一轮。回绕后另算一轮。span.offset 和返回块的偏移量以父窗口为基准，visibleParts 与 readSpan 以可见起点为基准。保留父窗口的增益和所选声部。轮次不存在或读取越界时引发 ValueError，失效后返回 None。

跨音符延长元音时，selectedSymbol 用 unitId、noteId 和 selectedSymbols 内从零开始的 symbolIndex 代替 id。通过声部和 ipa-choice/3 明确指定的归属区分提前的辅音和各音符的元音。resolvedSymbols 仅列出这些条目，包含从零开始的原始位置 cueIndex、voiceId、unitId、noteId、symbolIndex、symbol、eventId 和循环展开前的绝对帧区间 [startFrame, endFrame)。归属缺失或不明确时引发 ValueError。已验证三种采样率的恒值 PCM 和 48 kHz 引擎预检。

selectedPhoneme 需要同时提供 ipa_choices（最多 65536 字节）和 ipa_choices_sha256。phoneme 始终使用原始 ID，已删除的 ID 不会自动映射到新音素。宿主负责将文件、发音选择及 PCM 绑定到同一版本。此时结果增加 ipaChoicesSha256 和所选声部全曲的 timingChanges。sourceEventIds 与 sourceFrames 表示原始划分，eventIds 与 frames 表示选择后的划分，均使用 rateHz 的绝对帧。摘要不符、时间无效或 ID 缺失会引发 ValueError。已用三种采样率的恒值 PCM 和 48 kHz 参考引擎预检验证 ipa-choice/2，不涵盖引擎后续的音素替换。

prepare_score_review 用 cues、原始文件字节和宿主为该版本保存的 SHA-256 代替 switches。宿主负责将 PCM 与文件对应。仅使用 Python SDK 内部离线投影支持的原始 ID。指定已选声部的音符或音素起点或不含在区间内的终点，全部已选声部同时切换。occurrence 从窗口开始按到达次序从零计数，length 为输出帧数。只在宿主采样率下舍入一次。返回含 sourceSha256、revision、rateHz、switches 和 read 的字典，失效后返回 None。摘要不符、未知边界、无法到达或重叠时引发 ValueError。表格使用恒值 PCM 和模拟交付测得。

省略 switches 或传入 None 时仅返回原有两组数据。按顺序提供含 1 至 256 个互不重叠的 (偏移量, 长度) 对的列表或元组后，preview 会为各选中声部提供只读 f32le 视图。从 active 开始，在 held 和 active 之间交替切换。偏移量从窗口起点按输出帧从零计数，循环时不重置。长度包括两个端点，至少两帧。淡化区内第 i 帧的目标权重为 i/(长度−1)，RMS 匹配后所有声部共用该权重。允许相邻淡化。无效或越界时引发 ValueError。准备阶段每个声部额外占用一个窗口的内存，不会批准编辑。

离线可变长度分块使用 prepare_review_blocks，参数与 review_matched 相同。它将调整后的两个版本保存在内存中并返回读取函数。read(offset=…, count=…) 接受从零开始的输出偏移量和窗口内的正帧数，越界引发 ValueError。即使绝对位置 startFrame 和 nextFrame 循环回绕，offset 和 nextOffset 仍可区分不同轮次。增益和调整前的 RMS 取自整个窗口。active 和 held 为各声部提供只读 f32le memoryview。审核失效后准备和读取均返回 None，请丢弃之前的视图。读取会创建对象并短暂加锁。

离线比较时，review_matched 在 review_pair 参数上增加 peak_limit（默认 1.0），返回相同结构的调整副本。activeRms 和 heldRms 根据调整前所有选中声部的全部采样计算。每个版本的声部共用一个增益，衰减到较小的 RMS（matched）。silent-active、silent-held 或 silent-both 时跳过匹配。必要时两个版本再按相同比例衰减，使各声部采样不超过向下取整到 f32 的 peakLimit。请一次指定整个比较区间，分段计算可能改变增益。此操作不限制混音峰值，也不测量主观响度。上限超出 (0,1]、低于 f32 最小正值或采样非有限时抛出 ValueError，审核失效时返回 None。

review_levels 的参数、时钟与版本信息同 review_pair，用 voices 替代两组 PCM。changedFrames 统计样本值不同的帧，重复播放也计入。firstChange、lastChange 和 peakPosition 给出从零开始的输出位置 offset 及宿主绝对帧 frame，无变化时为 null。peakDifference 为最大绝对样本差，并列时取首次出现位置。activeRms 和 heldRms 是整个窗口的线性振幅有效值。rmsDeltaDb 为 20 log10(heldRms / activeRms)，任一方静音时为 null。非有限样本抛出 ValueError，审核已结束则返回 None。未评估听感。

决定前对待审版本调用 review_pair。返回 baseRevision、revision、rateHz、startFrame、frameCount、nextFrame、looped、format 及两个按指定声部顺序排列的单声道 f32le 字节映射（active 与 held），不调节增益。省略 voice_ids 时读取所有声部。使用准备时的采样率，长度为一帧至60秒。默认线性读取，轨道外补零。looped=True 使用播放循环。采样率、范围或声部无效时抛出 ValueError。若待审版本已过期或审核已结束，包括复制期间发生的变化，返回 None。比较不改变播放或审核状态。仅限离线。

可选的 review_limit 与 max_increase 均使用线性 PCM 振幅。示例中的零是测试值。仅检查同一声部相邻任务的接点。增量严格超过阈值或样本非有限时，整组暂停切换（held）。等于阈值或省略阈值时自动切换。等待期间无限重复当前版本。更改显示阈值不会改变 reviewLimit 或解除等待。将宿主的布尔决定传给 resolve_review 的 approve。True 预约下次回绕，False 丢弃整组。过期或重复决定返回 False。仅限离线。

对 begin_edits 查询播放中或已预约的版本。不可用时返回 None。同声部内没有相邻任务时 seams 为空。frame 为右侧任务首个宿主绝对帧，leftPublicationId 和 rightPublicationId 标识左右任务。baseStep 和 editedStep 分别为编辑前后该帧与前一帧的样本差绝对值，单位为浮点 PCM 线性振幅。increase = editedStep − baseStep。严格超过非负有限阈值 max_increase 时报告 step-increase。非有限样本报告 nonfinite-sample，无法测量的值为 null。无效阈值抛出 ValueError。诊断不改变播放，也不能判断听感。

在 begin_edits 指定 joined_fade_frames=N，可按声部跨任务合并相邻区间。每个连续区间首尾各 N 帧与原录音混合。即使只间隔一帧，也会保留原样本并分开淡化。每个合并区间至少需要 2N+1 帧。N 为非负整数，各任务的 fade_frames 须省略或设为零。长度无效时在更新预约前抛出 ValueError。内部接点直接使用收到的 PCM，不校正相位，也不在循环回绕处淡化。

派发前一起预约两至三项编辑。各字典使用 begin_edit 的参数，共享 revision 和 base_revision。发布 ID 必须唯一。同一声部可编辑相邻区间或填补其他编辑的空隙。即使仅重叠一帧，也会在更换预约前抛出 ValueError。不同声部可在时间上重叠。默认按任务分别处理淡化和 join_adjacent。各回调接收宿主文件、摘要和输出目录。True 表示该项已接收，重复或过期返回 False。全部通过前继续播放当前版本，齐备后在下次回绕时一起切换。验证异常、cancel 或新预约会丢弃整组。无自动超时。仅限离线示例。

在下次循环回绕时更新指定声部，将当前播放版本设为 base_revision，并为编辑分配更高的 revision。派发前固定发布 ID、区间、声部 ID、状态和归档摘要。旧基准版本触发 ValueError，不取消有效预约。一次性回调在预约成功时返回 True，已取消或被替代时返回 False。读取或验证失败抛出异常，播放不变。仅替换指定区间。淡化仅用于编辑区间边缘，循环回绕本身直接切换。新预约取代尚未生效的预约。仅限离线。

派发前由宿主保存 prepareRanges 固定的 requestedRanges 和 publicationId。可作为 requested_ranges 和 publication_id 传入 receive_selected、receive_tracks、receive_placed 或 PlacementTarget.begin。旧调用可省略。按时间顺序指定1至64个不重叠区间，rateHz、startFrame、frameCount 均为整数。即使启用 join_adjacent，也在读取 PCM 前核对采样率、顺序及每个分段边界。目标轨道可保留首尾空白。不符时抛出 ValueError。PlacementTarget 在预约时复制区间。

局部编辑时，在启动前把 prepareRanges 预留的 publicationId 传入 PlacementTarget.begin 的 publication_id。receive_placed 也接受该参数。ID 应与接收结果分开保存。不匹配时在读取 PCM 前抛出 ValueError，回调不可复用。读取期间取消后，即使验证成功也返回 False，不应用结果。省略 ID 则沿用原回执核对，不区分相同输入的重复任务。声部选择独立于任务 ID。

重复渲染同一输入时，在 replace 返回的播放器上调用 prepareRanges。它复制区间并预留现有的 publicationId（小写 UUID v4）。调用 start 前将此 ID 独立发送给可信接收端作为 publication_id。报告 ID 不匹配会抛出 ValueError 并消耗回调。省略 ID 时沿用原输入核对。已取消、被替代或使用过的预约调用 start 返回 null。仅预约不会中断正在执行的渲染。循环交付使用覆盖整轨的单一区间，每项任务单独预约。

从文件整段替换时，派发前将宿主保存的状态和获批 OSTFP 的 SHA-256（各64位小写十六进制）传给 begin_delivery。归档传 None 时仅接受 storedProjectSha256 为 null。宿主快照摘要与输出目录分开保存。一次性回调在播放锁外核对两项输入、与整个轨道完全一致的单一区间、回执和所选 PCM。不匹配时抛出 ValueError，原播放保持不变。过期返回 False，成功预约下次回绕返回 True。相同输入的重复运行无法仅凭输入摘要区分，请按任务保存快照。

派发前调用 begin(revision=…) 使先前的预约和未完成请求失效。将一次性回调与任务绑定，仅传入该任务准备好的完整录音。True 表示下次回绕时切换，旧版、已取消或重复结果返回 False。版本号未递增或录音不兼容时抛出 ValueError，失败的回调不可复用。等待期间继续循环当前录音。cancel 使当前请求失效，不停止工作进程。读取和提交用锁串行处理，PCM 在锁外准备。仅限离线。

LoopTakes 用于宿主离线处理，输入为 receive_tracks 准备的录音。发送任务前分配从0到2⁵³−1的递增整数版本号。queue 接受采样率、起点、长度、声部 ID 集合相同的新版本，顺序不限。不兼容时抛出 ValueError，旧版本或重复版本返回 False。cancel 取消排队的录音并保留版本上限。异步任务发送前调用 begin。下次回绕时所有声部同步切换。即使块尾恰好回绕，read_into 也返回下一帧及其生效版本。无交叉淡化。

read_loop_into 沿用 read_into 的缓冲区与采样率，返回下次 start_frame 所需的绝对帧。循环帧非负，包含 loop_start，不含 loop_end。循环前的部分只读一次。从终点开始时立即回到起点。每块可多次回绕，轨道外补零。空循环、逆序区间或起点超过终点时写入前抛出 ValueError。回绕处不做淡化。仅限 Python 离线示例。

用 receive_tracks 的结果创建 TrackBlocks。read_into 使用非负绝对起始帧和准备时的采样率。每个声部 ID 使用独立的 bytearray，至少 4 × frame_count 字节。仅写入指定帧数的单声道 f32le，轨道之外补零，尾部保持原样。返回与轨道重叠的帧数，包含内部静音。可以回退。采样率、长度或缓冲区无效时写入前抛出 ValueError。此 Python 离线示例读取时不访问文件，仍会分配临时内存。

新轨道使用 receive_tracks，声部与回执规则同 receive_selected。返回一个字典，含 rateHz、startFrame、frameCount、format 和按指定 ID 顺序排列的 stems。宿主创建轨道并将各单声道 f32le 缓冲区放在 startFrame。首尾和区间空隙补零。绝对起点非负，长度为交付采样率下的一帧至60秒。采样率不符或区间越界抛出 ValueError。

新轨道没有原始录音时，receive_selected 按区间顺序返回列表。每段含宿主绝对起点 startFrame、长度 frameCount、采样率 rateHz、格式 format 和按原顺序排列的 stems（每个 ID 对应单声道 f32le 字节）。保留区间间隙。传入非空且 ID 唯一的列表或元组，以及含 receiptSha256 的宿主快照。选择导出要求 ID 集合一致，完整导出可选子集。仅读取并验证所选 PCM。缺失文件抛出 OSError，选择或 PCM 无效抛出 ValueError，不返回部分结果。

writePublishedWindows 的可选第五个参数为非空且不重复的声部 ID 数组。宿主快照与回执均按原顺序记录 deliveredVoiceIds，文件编号不变。PlacementTarget.begin 或 receive_placed 的 voice_ids 必须指定同一集合，否则拒绝应用。普通 receive 使用省略第五个参数的完整导出。仍渲染全部声部并保留所有元数据。选择性交付时接收端仅读取指定声部的 PCM。表中大小不含 JSON。

用 PlacementTarget.begin 或 receive_placed 的 voice_ids 选择要应用的声部。None 表示全部。请求时复制非空列表或元组，ID 必须已知且唯一。接收时仍验证全部声部。独立本地编辑用 replace_voices 传入非空字典，键为现有声部 ID，值为长度不变的完整不可变 PCM。验证期间也保留其他声部的修改。编辑或撤销任一所选声部都会使整项请求失效。无效选择或编辑抛出 ValueError。共用时间、曲谱或路由变更用 replace。

宿主拆分同一次编辑时，在 PlacementTarget.begin 或 receive_placed 中设置 join_adjacent=True。同一次交付内连续的区间通过验证后合并，只在整体两端淡化。最短长度 2N+1 按合并后计算。只要隔开一个宿主帧就分别处理。默认 False 逐段淡化。仅接受布尔值。receive 保留原始分段。

fade_frames=N 按宿主帧数设置每个选区两端的淡化长度。0 表示直接替换。N 为正时，新音频权重随到最近端点的距离 d 按 sin²(πd/2N) 增长，达到 N 后保持为 1，其余为原音频权重。N 非整数或为负、区间少于 2N+1 帧或淡化范围内原样本非有限时抛出 ValueError。两种采样率均验证了 N=32 和 128。未进行相位校正或听感评估。

每个录音版本使用一个 PlacementTarget。创建任务和调用 begin() 之间不能插入编辑。共用设置变更或撤销时调用 replace(rate_hz=…, start_frame=…, stems=…)，或用 cancel() 取消待处理结果。新的 begin() 会使旧请求失效。一次性回调在全部所选声部更新后返回 True，过期或重复时返回 False。验证失败会抛出异常并消耗该回调。用 snapshot() 获取当前修订号和声部。仅限离线。

宿主选择基础录音。按声部 ID 提供等长不可变 bytes（单声道小端 float32，最长60秒），起点使用宿主绝对帧。receive_placed 要求 receiptSha256，整批通过校验后按输入声部顺序返回新字典。仅在基础录音仍有效时应用。默认将选区替换为新录音，前后及间隙逐字节保留，不交叉淡化。Windows x64 实测两个三声部版本在两种采样率下使用相同请求编号、逆序声部。目录、采样率、位置、声部集合或长度不符均被拒绝。旧格式仍可通过 receive 读取。

writePublishedWindows 要求同一进程内 renderPublishedWindows 返回的原始 batch 和现有父目录。核对渲染时的回执后创建新目录，最后写入 receipt.json。宿主另行保留 expected（UTF-8 JSON 字节）及其 sha256。新增的 receiptSha256 绑定整个回执和各声部的 PCM 摘要。Python 仍可按原有检查范围读取旧版。双向交换目录以及同时替换低声部和摘要均被拒绝。成功导出的文件由宿主管理。只适用于可信进程间的离线处理。

publishWithSources 为报告及每组添加 publicationId，报告中还包含各声部的 requestIds。宿主独立保留报告及每组一个请求区间。renderPublishedWindows 在启动 CLAP 前验证整批，返回 outputs 和可转为 JSON 的 receipt。receivePublishedWindows 按顺序返回输出，不匹配则抛出异常。Python 的 receive 独立核对两种时钟，按区间返回声部字典。文件编号从0开始。44.1 kHz 三声部各5512帧及两个离散单帧均一致。用于可信离线流程中的防错，不提供发送者认证或跨进程防重复接收。

report.intervals 按交付顺序列出最终接受的区间。每项包括连接内的 ticket，以及分别包含 rateHz、startFrame 和 frameCount 的 transport 与 pcm。保留间隙和插值相邻样本。整段重试后仅列出重试结果。changes 按声部顺序记录同时发生的两项变化。在分段请求期间双向切换缺失音源，三声部 CLAP 输出一致。拒绝低声部录音后交付历史不变。

publishWithSources(consume) 与 publish 共用一次交付机会。同步回调接收结果和报告，含 stateSha256、storedProjectSha256（全部本地时为 null）、voices（voiceId、route、source）及 changes（voiceId、route、from、to）。local 包含复用的合成音频。变化以上次成功交付为准。抛出异常后该次结果不能再交付，历史保持不变。恢复时新增录音来源须启用 retryOnBankLoss 并符合 storedVoiceIds。缺少前者时返回 bank-loss-opt-in-required、voiceId 和 route。Windows x64 上使用录音与音源恢复后的三声部 CLAP 44.1 kHz 输出一致。

cancel() 取消交付，已发送的请求仍会读完响应并丢弃。此时发现连接中断也能恢复。取消恢复后可用另一条连接重新调用 recover。新跳转可取代恢复请求，首次交付成功前仍须遵守原音源缺失策略。旧播放器的取消操作不影响当前连接。宿主负责关闭闲置进程。

通信中断后，recover(worker) 在宿主提供的连接上重新执行上次成功同步交付的请求。Promise 返回一次性交付对象，被取代时返回 null。固定原乐谱、批准值、声部权限和转换前的时间基准。新增录音来源须启用 retryOnBankLoss。存档不符、声部无权限或无交付记录时拒绝。失败后可用有效连接手动重试。离散选区只重新请求已交付的区间。不自动启动进程，也不在音频线程恢复。

宿主为每个并发连接启动独立的子进程，三个标准流均使用管道。openWindowWorker(child, timeoutMs = 180000, startupSignal) 的 Promise 返回 hello、nextTicket()、exchange(request) 和 close()。初始响应及各请求分别计时。信号仅用于启动。通信失败会关闭该连接。切换后仍需等待旧连接的 close() 完成，进行中的通信会被取消。分别在新请求处理中及结果交付前强制结束无响应的旧 Python 进程。无自动重试或实时保证。

每个播放目标创建一个实例。replace 先核对句柄、状态与项目批准值、乐谱及初始响应，再停用旧会话。校验失败保留当前会话。并行绑定使用独立连接，由宿主负责关闭进程。render、renderRanges 和 reclock 的 Promise 返回一次性交付对象，处理期间被取代则返回 null。publish(consume) 同步调用一次并返回 true。重复使用、发出新请求、cancel、更换连接或 close 后返回 false 且不交付。已交付音频由宿主管理。仅在 Windows x64 参考宿主验证。

首次加载时 Node 用同一文件句柄检查大小并读取。复用时 Python 使用64 KiB缓冲区，每次请求为三个声部共同校验一次完整 OSTFP。达到400万字节上限时仍检查文件尾。分段请求期间更改最后一个字节会在继续合成前拒绝整批并清除存档缓存。恢复批准的文件后，PCM 包与原来一致。表中为应用层读取量，未测物理磁盘读取量或延迟。

串行混合工作进程保留一个已批准存档的解码后不可变 PCM 和紧凑元数据。每次复用均检查项目摘要、缓存标识、元数据、声部顺序、长度、内容及请求范围。音源摘要不符时清除其对应的本地声部缓存。表中不含 Python 对象、摘要、本地 PCM 和检查点。未测总内存或耗时。

混合来源分声部输出时，验证各轨后省去未使用的混音，同次请求复用已解码的存档音频。低声部来自存档。四次请求中主声部和中声部共保留925,920字节 PCM，不含元数据、检查点与存档。仅测量工作量与 PCM，未测耗时或总内存。混音输出仍执行混音。

renderRanges(rateHz, ranges) 可在首次 render 前直接请求选区。按时间顺序指定已核验存档内1至64个不重叠的宿主绝对区间，长度为正。含插值相邻样本共限288万源帧，全部声部合计1152万帧。每段独立编号。Promise 按顺序返回带 transport 的分组，取消或被取代时返回 null。发送前检查输入。未授权录音或区间之间切换本地与存档来源时整批拒绝，不重试整段。reclock 基准保持不变。仅实测请求范围和原生输出，内部仍可能计算或缓存完整乐句。

options 与整组 renderReclock 相同。按时间顺序传入1至64个不重叠的区间，使用宿主绝对帧位置和正整数长度。从已验证的接收包中截取所需源样本，包括插值相邻样本。按顺序返回 renderReclock 结果数组，跳过间隙。输入错误或执行失败时抛出异常，不返回部分结果。每种采样率下，五段拼接与两个独立单帧均与三声部整段输出一致。每段每声部启动一个离线进程，仅省略未选区域的输出处理，合成范围不变。

Windows x64 可选示例。宿主提供包含 host.exe 和 voice.clap 的可信目录，以及独立保存的区间与批准信息。先合并回执，对照已核验存档逐字节检查源 PCM 并确认声部权限，再由原生总线分离各声部。返回 rateHz、startFrame、frameCount、format 和按声部 ID 索引的 stems（Map）。失败时抛出异常，不返回部分结果。支持两到三声部，每块1至512帧，默认257。实测三声部，仅低声部使用录音，70,515 个样本与独立计算一致。线性插值，每个声部一个进程，仅限离线。未评估混叠或听感。

render 成功后，reclock(rateHz, maxFrames) 可按 44100、48000 或 96000 Hz 重新请求同一时段。两端均从上次成功的显式 render 按整数比向上取整。被拒的跳转不改变基准。Promise 返回附带 transport（rateHz、startFrame、frameCount）的分组，被取代时返回 null。无基准、空区间或超过64段时拒绝。maxFrames 为初次分段的宿主帧数上限，须为正整数。获准的整段重试可能超过该值。PCM 保持 48 kHz，不进行重采样。

持久会话在创建时固定 storedVoiceIds。renderWindows 和 renderWindowsWithReceipts 通过 host 指定。音源可能恢复，因此逐个检查已验证的响应。遇到未授权录音时停止后续分段和重试，保留上次接受的声部来源历史。恢复后可在原连接继续。直接读取存档不受此选项限制。

宿主可用 storedVoiceIds 限制哪些声部可以使用已核验的 OSTFP 录音。省略时沿用旧行为，[] 禁用全部录音。入口复制列表，拒绝空白、重复或未知的声部 ID。未授权声部缺少音源时停止发送。发送后缺失可能产生计算开销，但发现未授权录音时整组拒绝，diagnostics 包含 stored-voice-denied、voiceId、route。仍须验证归档并遵守 retryOnBankLoss。Windows x64 上用 Node 和 CPython 验证两处音高编辑与速度变化。96 kHz 仅用于定位。

重连后新缺失的音源默认不能改用保存音频。宿主允许使用已确认的 OSTFP 时请设置 retryOnBankLoss 为 true。启动时注册状态的变化记录在 recovery.bankChanges，包含 voiceId、route、from 和 to。实际来源见 windows[].receipt.voices。音源或项目摘要不符仍会拒绝整组结果。/4 的缺失和恢复测试中，两声部各 18000 帧均一致。

用于独立离线区间。launch() 同步返回带三个管道的可信新子进程，由此函数负责关闭。timeoutMs 分别限制启动和每次响应，默认 180000 毫秒，关闭等待 5000 毫秒。reconnect 默认关闭，开启后通信中断或超时允许重连一次，保持已确认的曲谱、编辑和 OSTFP，从头获取整个区间。recovery 返回 reason、phase 和 lastTicket，未重连时为 null。retried 表示来源切换引发的重试。取消、响应编号错误和内容校验失败时不会重连。

每个会话使用一个串行连接。render(rateHz, firstFrame, counts) 返回整组结果，调用 cancel() 或被新请求取代时返回 null。已经发送的操作可以继续，读完响应后仅发送最新的等待请求。再次切换来源会拒绝整组结果。通信失败或响应编号不符会关闭会话。宿主管理超时和工作进程退出。close() 丢弃待处理结果并拒绝后续请求。

控制线程可通过 renderWindowsWithReceipts 请求 1 至 64 个连续区间。Promise 返回合并的 48 kHz 数据包 packets、每个已接受区间的 packets 和 receipt 组成的 windows，以及是否重试的 retried。来源切换时最多重试整个区间一次，仅保留重试结果。任一片段或重试失败时不返回部分结果。96 kHz 请求与原 renderWindows 的 44.1 kHz 请求均与每声部 6000 帧原始数据一致，未测设备重采样。

定位请求被拒绝后请查看 error.diagnostics。stored-project- 前缀表示项目级错误，无 voiceId。后缀 missing、unavailable、too-large、digest-mismatch 和 rejected 分别表示文件缺失、读取失败、超过 400 万字节、摘要不符和摘要一致但读取端拒绝。请求 14 先报告音源不符，移除该音源后请求 15 检出 OSTFP 被替换。保留原批准摘要，恢复原文件并用新序号重试。请求 17 在缓存可用时也检出了同路径同大小的替换。拒绝时不返回 PCM，也不更新来源历史。

两个独立音源的前七次请求中，合成调用从五次降至三次。三个声部在跨越变速点的 48 kHz 区间 [34000,40000) 均与原 PCM 一致。混合缓存每声部最多保留一份本地合成结果。缺失期间该声部仅使用已验证的 OSTFP 音频。恢复后须核对音源标识、执行命令和合成请求才可复用。请求 11 因中声部摘要不符未返回 PCM，并清除了中声部缓存和已解码的音频包。移除错误文件后，请求 12 重新核验 OSTFP，合成调用从两次降为零。恢复正确文件后，请求 13 仅重新合成中声部。

每个连接创建一个 createSeekSession(score, hello)。prepare(ticket, rateHz, firstFrame, frameCount) 使用递增序号并取代待处理请求。cancel() 丢弃响应，工作进程继续运行。accept(reply) 只能使用一次。首次校验通过的区间建立基准，后续 changes 返回发生切换的声部的 voiceId、route、from 和 to。缓存复用仍为 local。每个成功区间在 48 kHz 下每声部 18000 帧均与保存音频一致。启用 --reuse-hybrid 后，这六次请求的合成调用从五次降至三次。切换时仅在已确认的 OSTFP、曲谱、配音、编辑、预检结果、执行命令及声部合成请求均一致时复用本地音频。混合使用时仍核验文件并比对本地 PCM。

Node 读取端保留 seek.accept(reply)，新增 seek.acceptWithReceipt(reply)。所有声部通过校验后一起返回 packets 和 receipt。虚报保存音频来源或 PCM 不一致会报错。表中为 /4 更换歌手后缺少 guest 音源并启用混合缓存的实测结果。最后一行仅核对 96 kHz 请求区间及对应的 48 kHz 原始采样，未验证重采样或设备播放。

Node 示例 bakeReviewedTake(python, {request, reply, held}, voiceOrder, options) 返回曲谱字节 score，以及包含 bytes 和 sha256 的 state 和 project。引用传输时通过 held 提供原始数据包。在音频线程外使用本地音源合成全曲，再用已构建的 TypeScript SDK 独立校验试听区间。缺少素材或不匹配会报错。无合成进程时可手动播放已验证的 OSTFP。仅确认已注册音源缺失后才自动切换。重新合成条件另行判断。

Node 宿主示例 retryCastSingers(candidate, report, hello, ticket, changes) 将多个未通过的声部合并为一次预检。每项均基于同一版本，字段与 retryCastSinger 相同。空列表、重复声部或任一无效修改会导致整批被拒绝。逐个修改时请使用最新请求和响应，所有声部通过后再合成。两种方式分别启动独立进程，在 48 kHz 的 [90000,108000) 帧内两个声部的 PCM 均一致。

Node 示例 retryCastSinger(candidate, report, hello, ticket, change) 在语言或音素不受支持时返回新预检请求。需固定合成配置，提供新序号、当前选择、已注册的替换歌手和分语言音素表。过期输入、无关声部或未更改选择会报错。记号和语言歧义需另行修复。验证新结果前请保留原音频。仅比较 PCM，未测缓存复用。

Node 24 示例 retryCastNotation(candidate, report, ticket, edit) 为 unmapped-token 或 unsupported-notation 返回新的预检请求。请指定一个 IPA 音素和新序号。旧摘要、无关事件或空音素会报错。只移除所选事件的命名空间，重新序列化 JSON 并保留原稿。修复其余错误并重新检查歌手支持后再合成。

[Python 测试](../../../../../../examples/sdk/offline-singing/check_cast_preflight.py)与 Node 核对本地 X-SAMPA 表中的 45 项，仅验证转换。未知符号或带命名空间的记号会在解析时间前停止处理。每个相关事件须有一条 trackId、clipId 和 performanceId 相符的诊断。其他声部保持未检查状态。

[Node 接收端](../../../../../../examples/sdk/offline-singing/cast_receiver.mjs)按定时事件和本地 X-SAMPA 表核对 IPA。记号可解析且提供语言策略时，每个不支持的语言或音素事件须报告一次。[手工编辑](../../../../../../examples/sdk/offline-singing/check_cast_preflight.mjs)保留显示和读音 ah，添加英语 IPA 候选，仅将主声部 A 改为 i。重新检查曲谱和支持列表后，下声部在 [90000,108000) 帧内的 PCM 保持一致。

Node 宿主按保存的声部顺序返回 error.pronunciationIssues。用 voiceId 和 eventId 共同定位。text 和 pronunciation 取自保存的歌词单元，缺失值为 null。语言和音素错误带有音符标识和从曲首计算的 48 kHz 帧区间，不含终点。标记错误可能没有时间。25–30 仅恢复支持列表。缓存 PCM 和导出结果与冷启动一致。

预检错误使用变更后的注册名。pronunciation-blocked 声部可通过 error.checks[voiceId].diagnostics 查看音素事件、歌词单元、音符和帧区间。启用 keepOnPronunciationBlock 后，经过核对的语言或音素不支持错误允许保留连接。两个选项均默认为 false。拒绝时保留原播放来源。修正清单或恢复原音库后使用两个新编号重试。测试手动限制了日语 IPA 清单。

keepOnBankMismatch: true 仅在预检或合成响应只包含 bank-digest-mismatch 且接收方核对了所有受影响声部时允许拒绝后保留连接。请求仍报错，保留上次采用的音频。恢复原文件后须明确重试。更改注册信息须重新连接。/4 和 /5 测试中替换文件内容但保持相同大小，恢复后仅重新合成两个受影响声部，另一声部复用。

每个编辑器使用一个注册信息固定的进程，串行发送请求。openRecoveryWorker(session, child, timeoutMs = 180000, startupSignal) 管理子进程。run(ticket, {change, renderTicket, timeoutMs}) 返回 Promise<boolean>。每次通信均有期限。不接受并发、retry 或 onMissingBank。默认在发送后取消、拒绝或更改音源注册时须重新连接，结束时等待 close()。统计仅含合成请求，不含能力查询。PCM 和保存的 JSON 与新进程的输出一致。未测量实时延迟。

启用 --state-reuse 后，进程声明 stateReuse = ostfpcm1-sha256/1。仅在合成请求中传入未修改声部的 knownStates。测试中中声部和上声部返回 stateSha256，下声部返回完整 state。/4 和 /5 导出的 JSON 与完整传输逐字节一致。省略的每个包在 Base64 编码前为 12024 字节。每次新启动的进程仍需合成全部声部。错误引用会导致整组被拒绝。

已检查的 /4 或 /5 中若 languagePolicies 为 null，请在 change.languagePolicies 提供更换后所有声部的策略。缺少声部或歌手绑定不符时在启动前拒绝。任一声部含不支持的音素都会在预检时停止合成。已有策略时仅接受所选声部的 change.policy。导出结果包含新检查记录，重新打开后按新路由判断音库缺失及恢复。测试采用 ja、en、es、zh、fr 的手工 IPA 清单。

missing-bank 或 bank-digest-mismatch 报告须包含使用该注册名的全部声部。漏报时在重试前拒绝并保留播放来源。omitted 按保存顺序列出漏报声部，diagnostics 保留原报告。即使文件内容相同，不同注册名仍单独检查。

/4 和 /5 分别注册两个外部音库。若备用连接在初始响应或合成后报告不同的音源问题，两个声部均保留原播放来源。错误中的 confirmation.reported 和 confirmation.observed 分别包含 phase、ticket、active 以及按保存顺序排列的 voices。受影响声部含 voiceId、route、status 和可选的 fields。通过 cause 可查看原错误。结果矛盾时不允许切换至存档音频。

固定配置的本地进程在提交区间前再次核对所用音库。onMissingBank 为 stored 且仍可重试时，仅含 missing-bank 的错误可触发新连接复核。仅当缺失声部相同且注册摘要一致时才采用整组保存音频。音源齐全则须重新合成并验证。没有备用连接、摘要不同或复核矛盾时保留原来源并报错。不能用缓存的初始响应确认。测试在 PCM 计算后、缓存提交前移除文件，不做持续监控。

音库变化后用新编号调用 refresh。文件缺失时仍需传入已注册路由和预期摘要。onMissingBank 设为 stored 时，recover 和 run 在初始响应中仅发现已登记且摘要匹配的音库缺失时返回 {mode:"stored",ticket,missing}，验证合成后返回 {mode:"local",ticket}，取消时返回 {mode:"superseded"}。发送曲谱前选择整组已验证的保存音频。未知路由、摘要变化或通信错误均拒绝。不自动监视文件，不与临时换声并用。省略选项保留布尔返回值。跳转测试对比 48 kHz 源 PCM，未测试设备输出。

/2、/4 或 /5 换声成功后，exportRecast() 返回状态字节副本及 SHA-256。请求未完成或没有生效的换声时拒绝导出。请独立保存两个新摘要。创建 OSTFP 需要匹配的音源和设置。/2 还会核对序列化后的配音信息。创建失败时可能保留 JSON。播放已存音频无需 Python 或音库，重新合成需要原始曲谱和更换后的音源。Windows x64 对比了两个声部，/2 为 231480 帧，/4 和 /5 各 5000 帧。

对保存语言策略的 /4 和 /5，传入新歌手按语言划分的 IPA 清单。每次尝试为发音检查与合成预留递增编号。timeoutMs 分阶段生效，备用连接重新检查发音。不支持的发音在合成前通过 error.checks 返回。编辑时刻和未改声部必须一致。上面的 /2 示例无需预检。不支持 /3。语言策略为 null 时须提供全部声部的策略。

仅适用于未编辑的 /2 单声部临时试听。在 recover 或 runner.run 中传入保存的 current 和宿主明确选择的已注册 selection。更换后两个声部均需音源。宿主保留播放位置。每次尝试都核对配置与音源，未变声部的整段 PCM 和请求 ID 必须一致。被新请求取代时返回 false，失败时保留原播放来源。activeChange() 返回副本或 null。再次更换前调用 useStored() 或成功恢复原配音。不改写存档，不自动替换，不沿用 /3–5 的编辑批准。

音源校验失败时，error.recovery 给出请求编号和保留的播放来源（local 或 stored）。hello 阶段在发送曲谱前报告缺失、未注册或不匹配。response 阶段仅将已知且不重复的音库声部的 missing-bank 和 bank-digest-mismatch 关联到已保存的路由。其他错误保留原始信息。不匹配时不替换歌手或重试。测试 80 在初始响应后更改同一路径下的文件内容。

`runner.run()` 保留 `OSTF_RECOVERY_STARTUP_TIMEOUT`，并在最终错误中添加 `startupStage`（启动前排队为 `queue`，启动后等待初始响应为 `hello`）。关闭期间仅允许一个启动请求等待。新请求或 useStored() 可取消等待并返回 false，无需等到旧进程退出。排队时启动超时也可尝试一次备用连接。IPC 测试中主备均超时，另有 32 个请求取消，均未启动。旧进程退出后请求 74 启动，两声部与保存音频一致。

Node 离线示例。每个会话保留一个 runner，由宿主选择可信命令和未用的请求编号。启动时限包含排队，响应时限包含关闭等待，关闭另有毫秒上限。前一个直接子进程关闭后才启动下一个。异常退出时拒绝响应，保留已存音频。Windows x64 验证了 9 个进程全部关闭，同时最多 1 个。不管理孙进程，未在实际 DAW 中实时验证。

可传入现成的握手信息，或传入异步建立连接并返回握手信息的函数 hello(signal)。使用函数时需指定 startupTimeoutMs（1 至 2147483647 的整数）。retry.startupTimeoutMs 默认沿用主连接的值。启动超时在发送文件前报告 OSTF_RECOVERY_STARTUP_TIMEOUT。启动和响应超时共用一次重试机会。宿主负责清理进程。测试中，宿主按 25 毫秒的限时终止无响应的 Python 子进程，随后启动备用进程，仅向备用进程发送文件。示例中的 30 秒和 90 秒为示例配置。

可单独指定 retry.timeoutMs，省略时沿用 timeoutMs。计时从握手后各次请求发出时开始。checkDualRecovery 用两个独立 Python 进程运行同一引擎，分别重新合成两个声部。测试暂缓主连接响应（编号 21，限时 15 毫秒），等待备用连接响应（编号 22，限时 90000 毫秒）时读取 257 帧存档，采用后读取 257 帧本地音频。两个进程的完整 48 kHz 数据包均与批准的音频一致。useStored() 后释放主连接响应未改变播放来源。限时为测试参数，未验证启动时间或不同引擎间的切换。

可选 timeoutMs 是每次异步等待的毫秒数，取 1 至 2147483647 的整数。省略两项则不限时。默认仅超时时可重试一次。提供另一连接的 hello 和更大的未用 ticket，重新核对注册信息与音频。最终超时返回 TimeoutError，含 code OSTF_RECOVERY_TIMEOUT、ticket 和 timeoutMs，保留原混音。新请求或 useStored() 让上次等待以 false 结束。将 AbortSignal 传给通信层以便清理。它不能中断同步代码或强制终止进程。以 15 毫秒设置模拟无响应、重试、连续超时和迟到响应，未测量设备延迟。

使用 assessCastRecall 已验证的 handle，宿主保留播放位置。read(rateHz, first, count) 返回保存试听区间内指定范围的 mode、start、frames 和 48 kHz OSTFPCM1 数据包。recover(hello, ticket, exchange) 要求编号递增。全部声部的绑定和哈希匹配后才整体切换并返回 true，被取代时返回 false，当前请求失败时保留音频并抛出异常。useStored() 使待处理结果失效并恢复存档。仅用于控制线程。双声部测试确认等待 Python 时读取的存档和后续本地音频拼接一致，在 44.1、48、96 kHz 播放位置核对了源数据包。迟到测试采用受控延迟。未测试设备时限或听感。

在控制线程传入独立保存的已批准哈希。状态或文件不一致时抛出异常。没有引擎时 hello 传 null，不检查存档时省略末两个参数。resources.voices 提供逐声部诊断，resources.ready 仅表示声明的重合成素材匹配。playback.ready 表示已核对获准的分轨和保存时的数据包哈希。手动播放使用 handle.saved()。自动切换还要求缺失的音色库已注册且哈希符合预期，其他路径也必须兼容。双声部 48 kHz 测试通过 11 种组合和 2 项身份不符拒绝，未测试商业 DAW 或听感。

独立的 --recall-rate 测试在 CLAP 模拟播放期间将音源丢失或恢复后准备的两声部交给 GroupHandoff。音频线程按 257 帧处理，控制线程发布两声部。上表各采样率下，按时提交时使用 480 个源帧交叉淡化，迟到时即使回退也保留原两声部。另用不同的下声部歌手检测切换遗漏。合成和归档核验均在模拟播放前完成，未测设备时限。

区间之间丢失音源时默认拒绝整组。将 host.retryOnBankLoss 设为 true 后，若指定音源文件消失且有已确认的 OSTFP 音频，prepareTransportCast 和 prepareCast 可对整个区间重试一次。重试时归档、缺失音源集合、使用保存音频的声部和渲染 ID 必须一致。未注册的路径、再次切换或编辑版本过期时拒绝并保留原组。上表各采样率均在 257 帧后移除下声部音源，在停止播放时切换。

在控制线程上传入与 joinTransportCast 相同的连续主机区间。前 257 帧后下声部音源恢复时，接收端丢弃混合序列，对两声部的整个区间仅重新请求一次，并包含插值所需采样。只播放指定主机区间。编辑版本过期、OSTFP 校验值不符或缺段时拒绝整组。CLAP 测试主机在三种采样率下均与完整播放一致。

在控制线程使用 prepareCast 自动处理恢复。来源稳定时无需额外请求。从已确认的保存音频一次切换到全声部本地合成时，用新 ticket 重新请求完整区间一次。主机分配递增的 ticket，并在收发前后及应用结果前核对编辑版本。如果再次回退到保存音频、合成标识或版本发生变化、响应损坏，则保留原声部组。replaceGroup 示例在处理停止时整体替换。

拼接同一进程返回的连续区间时，第五个参数传入主机独立确认的 OSTFP SHA-256。逐条核对含保存音频的响应。归档、未注册路由、缺失音源和每个声部的来源必须保持一致。可复用本地合成缓存。音源中途恢复时保留原声部组，重新请求整个区间。归档和声部音频由可信的本地进程验证。

表中为 --reuse-hybrid 复用已核验的读取结果前后各一次运行。命令测量当前版本。从请求序列化到双声部 PCM 核对，不含启动和插件播放。每次跳转仍核验整个文件的 SHA-256、缓存和区间。已拒绝同大小内容变更、缓存损坏和越界请求。耗时随系统负载变化，优化后的中位数仍超过 200 毫秒的区间长度。

重复跳转时，在 --fallback 和 --hybrid 后添加 --reuse-hybrid。请先更新接收端以接受可用声部的 reused 状态。每次请求仍核验已确认的 OSTFP、配役、时间、音源能力和请求标识。首次合成完整声部，之后只复用匹配的本地音频。全部使用本地音源或全部读取保存音频成功后清空此独立缓存。仅统计合成调用，不计能力查询和归档读取。

Node 接收器核对宿主保留的最新请求、响应、声部顺序及独立确认的摘要，按宿主顺序返回 Map。宿主负责防止重复使用票号，失败时保留原声部。仅适用于受信任的本地工作进程。Windows x64 独立宿主以 48 kHz 对两个 CLAP 实例核对了 983,520 个样本。恢复音源时截短第二声部，两个声部均保留原区间。未验证商业 DAW 或播放中切换。

同时指定 --hybrid 和 --fallback 时，对有音源的声部重新合成（full），缺失的声部使用保存音频（stored）。省略 --hybrid 时仍整组读取。采用前请检查 storedProjectSha256 和各声部的 reuse.mode。合成前核对所有请求标识和时间。修改后的乐谱不能沿用旧音频。默认情况下，混合模式完整合成可用声部后截取区间，不更新实时合成缓存。Node 核对了 231480 帧和中途 9600 帧。工作进程还验证了反向选择和全部音源缺失。

宿主通过 --fallback 提供已确认的 OSTFP 和独立保留的 SHA-256。默认在音源或路由缺失时整组采用已保存的音频。音源内容不符时停止。保留原始文件，并同时提交 cast 和原始配役 JSON 的 base64 字段 castBytes。需要带请求标识的独立声部且无附加编辑设置。播放前检查 storedProjectSha256 和 reuse.mode。Windows x64 实测两个声部各 231480 帧及中途 9600 帧一致，拒绝九种异常情况。未验证跨设备或商业 DAW。
