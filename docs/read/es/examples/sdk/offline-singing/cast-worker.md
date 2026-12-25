# offline-cast-worker/1 · OSTFPCM1

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/offline-singing/cast-worker.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/offline-singing/cast-worker.md) [![Español](../../../../../images/nav/lang-es.svg)](cast-worker.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/offline-singing/cast-worker.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/offline-singing/cast-worker.md)

[Español](#es)


[English](#en) · [日本語](#ja) · [Español](#es) · [简体中文](#zh) · [OSTFP · --fallback / --hybrid / --reuse-hybrid](cast-recall.md) · [--nasal-links](sea-links.md) · [Worker](../../../../../../examples/sdk/offline-singing/cast_worker.py) · [Node host](../../../../../../examples/sdk/offline-singing/check_cast_worker.mjs) · [Score](../../../../../../examples/sdk/offline-singing/mixed.ostf) · [Bank](../../../../../../examples/sdk/offline-singing/alto.formants.json) · [Cast](../phoneme-window/cast.md) · [PCM](clap/worker.md) · [CLAP group](clap/group.md)

Machine-assisted translations · 機械翻訳支援あり · Traducción asistida · 机器辅助翻译

[First take](../../../../../../examples/sdk/offline-singing/restore_cast.mjs) · [Host example](../../../../../../examples/sdk/offline-singing/check_first_cast.mjs) · [prepareReviewedCast](../../../../../../examples/sdk/offline-singing/cast_receiver.mjs) · [mixed.ostf](../../../../../../examples/sdk/offline-singing/mixed.ostf)

~~~powershell
node examples/sdk/offline-singing/check_first_cast.mjs $python
~~~

`SELECTION.json`

~~~json
[["voice.lower","alto"],["voice.lead","extended"]]
~~~

~~~text
BASE = SCORE.ostf HELLO.json SELECTION.json PREFLIGHT_TICKET [--event-plan PLAN.json] [--language-policies POLICIES.json | --singer-policies SINGERS.json]
REVIEW = PREFLIGHT_REQUEST.json PREFLIGHT_REPLY.json
WINDOW = RENDER_TICKET START_FRAME FRAME_COUNT

node restore_cast.mjs --first-preflight BASE
node restore_cast.mjs --first-check BASE REVIEW
node restore_cast.mjs --first-render BASE REVIEW WINDOW
node restore_cast.mjs --first-accept BASE REVIEW WINDOW RENDER_REQUEST.json RENDER_REPLY.json NEW_DIR
~~~

[POLICIES.json · ipa-by-language/1](../phoneme-window/language-limits.md) · [check_first_cast.mjs](../../../../../../examples/sdk/offline-singing/check_first_cast.mjs)

~~~js
// Example host declarations for mixed.ostf only. Use the bindings approved
// with the inventory. Keep this file unchanged through all four commands.
const demo={ja:["s","ɯ"], en:["ɑ"], es:["s","i"], zh:["y"], fr:["ɛ"]};
const policies={
  "voice.lower":{singerBinding:hello.routes.alto,ipaByLanguage:demo},
  "voice.lead":{singerBinding:hello.routes.extended,ipaByLanguage:demo}
};
writeFileSync("POLICIES.json",JSON.stringify(policies),{flag:"wx"});
~~~

[--boundary-options](../../../../../../examples/sdk/offline-singing/restore_cast.mjs) · [mixed.ostf](../../../../../../examples/sdk/offline-singing/mixed.ostf) · 48 kHz

~~~powershell
node examples/sdk/offline-singing/restore_cast.mjs --boundary-options examples/sdk/offline-singing/mixed.ostf 103500 103501
~~~

| targetFrame | status | exact (tick) | earlier (frame, deltaFrames) | later (frame, deltaFrames) |
|---|---|---|---|---|
| 103500 | unique | 2790 | 103450, −50 | 103550, +50 |
| 103501 | off-grid | null | 103500, −1 | 103550, +49 |

[--event-plan selection.json](../../../../../../examples/sdk/offline-singing/restore_cast.mjs) · offline-boundary-selection/1 · [mixed.ostf](../../../../../../examples/sdk/offline-singing/mixed.ostf)

~~~json
{
  "format": "offline-boundary-selection/1",
  "sourceSha256": "8e30e79139d7a986bbe557c69e173a14f1eb06f0a87312623cc40b9bc580e990",
  "moves": [{
    "voiceId": "voice.lead", "left": "a.lead.1", "right": "s.lead.2",
    "fromFrame": 102000, "targetFrame": 103501, "choice": "earlier", "toFrame": 103500
  }]
}
~~~

[read_join.py](../../../../../../examples/sdk/offline-singing/read_join.py) · Python 3 · float32 LE

~~~text
python -I -B read_join.py JOIN_DIR JOIN_SHA256 RATE FIRST COUNT NEW_DIR
python -I -B read_join.py joined DIGEST 96000 198001 11998 playback
~~~

| join.json · 48 kHz | playback.json · 96 kHz | float32 LE |
|---|---|---|
| 0.pcm · [99000, 105000) | 0.f32le · [198001, 209999) | 47992 bytes |
| 1.pcm · [99000, 105000) | 1.f32le · [198001, 209999) | 47992 bytes |

[--join-receipts](../../../../../../examples/sdk/offline-singing/restore_cast.mjs) · offline-cast-join/1 · [Python](../../../../../../examples/sdk/offline-singing/check_candidate_clock.py) · [OSTFP](../../../../../../examples/sdk/offline-singing/check_review_archive.mjs)

~~~text
node restore_cast.mjs --prepare-transport SCORE.ostf STATE.json STATE_SHA256 HELLO.json TICKET RATE FIRST COUNT
node restore_cast.mjs --accept-transport SCORE.ostf STATE.json STATE_SHA256 HELLO.json TICKET RATE FIRST COUNT SENT.json REPLY.json PART_DIR
node restore_cast.mjs --join-receipts STATE.json STATE_SHA256 RATE FIRST COUNT NEW_DIR [--archive PROJECT.ostfp PROJECT_SHA256] PART_DIR...
~~~

| --accept-transport · 96 kHz | 48 kHz | ticket |
|---|---|---|
| [198001, 201000) | [99000, 100501) | 8 |
| [201000, 209999) | [100500, 105000) | 9 |
| --join-receipts · [198001, 209999) | [99000, 105000) | 8, 9 |

[joinTransportReceipts](../../../../../../examples/sdk/offline-singing/cast_receiver.mjs) · [Player](../../../../../../examples/sdk/offline-singing/check_live_switch.mjs) · [CLI](../../../../../../examples/sdk/offline-singing/check_review_archive.mjs)

~~~js
import {joinTransportReceipts} from "./cast_receiver.mjs";

const parts = [];
for (const [ticket, first, count] of [[5, 68001, 3999], [6, 72000, 139999]]) {
  player.selectTransport(96000, first, count);
  const part = await player.dispatchWithReceipt(ticket);
  if (!part) throw Error("Selection retired");
  parts.push(part);
}
const stems = joinTransportReceipts(parts, stateBytes, stateSha256, 96000, 68001, 143998);
~~~

~~~text
joinTransportReceipts(windows, bytes, pin, rateHz, first, count, approved?) → Map<voiceId, Buffer>
windows[i] = {receipt, packets: Map<voiceId, Buffer>}
~~~

| DAW · 96 kHz | OSTFPCM1 · 48 kHz | frames |
|---|---|---|
| [68001, 72000) | [34000, 36001) | 2001 |
| [72000, 211999) | [36000, 106000) | 70000 |
| [68001, 211999) | [34000, 106000) | 72000 |

[selectTransport · withTransportInterval](../../../../../../examples/sdk/offline-singing/cast_receiver.mjs) · [CLI](../../../../../../examples/sdk/offline-singing/restore_cast.mjs) · [check_transport_receipts.py](../../../../../../examples/sdk/offline-singing/check_transport_receipts.py)

~~~js
player.selectTransport(96000, 71999, 6);
const result = await player.dispatchWithReceipt(25, 30000);
if (result) {
  const {transport, rateHz, startFrame, frameCount} = result.receipt;
  console.log(transport); // {rateHz: 96000, startFrame: 71999, frameCount: 6}
  console.log(rateHz, startFrame, frameCount); // 48000 35999 4
}
~~~

~~~powershell
python -B examples/sdk/offline-singing/check_transport_receipts.py
~~~

| transport.rateHz | transport.startFrame | transport.frameCount | startFrame · 48 kHz | frameCount · 48 kHz |
|---|---|---|---|---|
| 44100 | 32000 | 2000 | 34829 | 2178 |
| 48000 | 102000 | 3000 | 102000 | 3000 |
| 96000 | 71999 | 6 | 35999 | 4 |

[--with-receipt · OSTFP](../../../../../../examples/sdk/offline-singing/restore_cast.mjs) · [check_review_archive.mjs --pitch](../../../../../../examples/sdk/offline-singing/check_review_archive.mjs)

~~~text
node restore_cast.mjs --with-receipt --stored PROJECT.ostfp STATE.json STATE_SHA256 NEW_DIR PROJECT_SHA256
node restore_cast.mjs --with-receipt --stored-seek PROJECT.ostfp STATE.json STATE_SHA256 NEW_DIR PROJECT_SHA256 RATE FIRST COUNT
node restore_cast.mjs --with-receipt PYTHON SCORE.ostf STATE.json STATE_SHA256 NEW_DIR --on-missing-bank PROJECT.ostfp PROJECT_SHA256 WORKER_OPTIONS
node restore_cast.mjs --with-receipt PYTHON SCORE.ostf STATE.json STATE_SHA256 NEW_DIR --hybrid-preview PROJECT.ostfp PROJECT_SHA256 WORKER_OPTIONS
node restore_cast.mjs --with-receipt PYTHON SCORE.ostf STATE.json STATE_SHA256 NEW_DIR --hybrid-seek PROJECT.ostfp PROJECT_SHA256 RATE FIRST COUNT WORKER_OPTIONS
~~~

| offline-cast-state/5 · receipt.json | ticket | voice.lower | voice.lead | [startFrame, end) · 48 kHz |
|---|---|---|---|---|
| --stored | null | stored | stored | [35000, 40000) |
| --on-missing-bank · alto | null | stored | stored | [35000, 40000) |
| --hybrid-preview · alto | 1 | stored | full | [35000, 40000) |
| --stored-seek · 48000 102000 3000 | null | stored | stored | [102000, 105000) |
| --hybrid-seek · 48000 102000 3000 | 1 | stored | full | [102000, 105000) |
| --hybrid-seek · 96000 71999 6 | 1 | stored | full | [35999, 36003) |

[--with-receipt](../../../../../../examples/sdk/offline-singing/restore_cast.mjs) · offline-cast-receipt/1 · [Python check_receipt](../../../../../../examples/sdk/offline-singing/check_candidate_clock.py) · [Node](../../../../../../examples/sdk/offline-singing/check_first_cast.mjs)

~~~text
node restore_cast.mjs --with-receipt --first-accept BASE REVIEW WINDOW RENDER_REQUEST.json RENDER_REPLY.json NEW_DIR
node restore_cast.mjs --with-receipt --accept-seek SCORE.ostf STATE.json STATE_SHA256 HELLO.json TICKET START FRAMES SENT.json REPLY.json NEW_DIR
node restore_cast.mjs --with-receipt --accept-reply SCORE.ostf STATE.json STATE_SHA256 HELLO.json TICKET SENT.json REPLY.json NEW_DIR
~~~

| receipt.json | stateSha256 | writtenStateSha256 | stdout |
|---|---|---|---|
| --first-accept | SHA-256(NEW_DIR/state.json) | SHA-256(NEW_DIR/state.json) | writtenStateSha256 |
| --accept-seek | STATE_SHA256 | SHA-256(NEW_DIR/state.json) | writtenStateSha256 |
| --accept-reply | STATE_SHA256 | null | — |

[dispatchWithReceipt(ticket, timeoutMs?, candidate?)](../../../../../../examples/sdk/offline-singing/cast_receiver.mjs) · [check_live_switch.mjs](../../../../../../examples/sdk/offline-singing/check_live_switch.mjs) · [check_review_archive.mjs](../../../../../../examples/sdk/offline-singing/check_review_archive.mjs)

~~~js
player.select(102000, 3000);
const result = await player.dispatchWithReceipt(24, 30000);
if (result) {
  const {packets, receipt} = result;
  for (const {voiceId, route, binding, mode, packetSha256} of receipt.voices) {
    const pcm = packets.get(voiceId);
    console.log(voiceId, route, binding.singer.id, mode, packetSha256, pcm.length);
  }
}
~~~

| ticket · [102000, 105000) | voice.lower | voice.lead |
|---|---|---|
| 16 | stored | reused |
| 17 | reused | reused |
| 21 | stored | full |
| 22 | stored | reused |

~~~text
Promise<null | {packets: Map<voiceId, Buffer>, receipt: {
  ticket, sourceSha256, stateSha256, storedProjectSha256,
  rateHz, startFrame, frameCount,
  voices: [{voiceId, route, binding, mode, requestId, packetSha256}]
}}>
~~~

[dispatch(ticket, timeoutMs, candidate)](../../../../../../examples/sdk/offline-singing/cast_receiver.mjs) · [checkBankChanges](../../../../../../examples/sdk/offline-singing/check_review_archive.mjs)

~~~js
// Host has already opened and verified the matching OSTFP.
const worker = {hello, exchange};
const hybrid = {...worker, archive: {handle, approved}};
player.select(102000, 3000);
const onLoss = await player.dispatch(21, 30000, hybrid);
player.select(102000, 3000);
const onReturn = await player.dispatch(22, 30000, worker);
player.select(102000, 3000);
const onSecondLoss = await player.dispatch(23, 30000, hybrid);
~~~

| offline-cast-state/5 · [102000, 105000) | archive | voice.lower | PCM |
|---|---|---|---|
| 1 | ✓ | stored | 2 × 3000 ✓ |
| 2 | — | reused | 2 × 3000 ✓ |
| 3 | ✓ | stored | 2 × 3000 ✓ |

[dispatch(ticket, timeoutMs, localCandidate)](../../../../../../examples/sdk/offline-singing/cast_receiver.mjs) · [check_review_archive.mjs --pitch](../../../../../../examples/sdk/offline-singing/check_review_archive.mjs)

~~~js
// After archive recovery, with all registered singers available again.
player.select(102000, 3000);
const stems = await player.dispatch(9, 30000, {
  hello: localWorker.hello,
  exchange: job => localWorker.exchange(job)
});
if (stems) {
  player.select(35900, 201);
  const next = await player.dispatch(10, 30000);
}
~~~

| offline-cast-state/5 · 48 kHz | voice.lower | voice.lead | PCM |
|---|---|---|---|
| [102000, 105000) | full | full | 2 × 3000 ✓ |
| [35900, 36101) | full | full | 2 × 201 ✓ |

[openStoredCast / matchesStoredCast](../../../../../../examples/sdk/offline-singing/play_stored_cast.mjs) · [recover](../../../../../../examples/sdk/offline-singing/cast_receiver.mjs) · [check_review_archive.mjs --pitch](../../../../../../examples/sdk/offline-singing/check_review_archive.mjs)

~~~js
import {openStoredCast} from "./play_stored_cast.mjs";

// Host control thread. Use independently pinned state and OSTFP bytes.
const handle = openStoredCast(stateBytes, stateSha256, projectPath, approved);
player.connect(stateBytes, stateSha256, scoreBytes, hello, exchange,
  async ({ticket}, inspect) => {
    const next = await pool.acquire();
    const report = inspect(next.hello);
    const retry = {hello: next.hello, ticket: next.reserveTicketAfter(ticket),
      exchange: job => next.exchange(job)};
    if (report.local) return retry;
    if (!report.canCheckArchive) throw Error("Incompatible singer binding");
    return {...retry, archive: {handle, approved}};
  });
~~~

| offline-cast-state/5 · 48 kHz | voice.lower | voice.lead | PCM |
|---|---|---|---|
| [102000, 105000) | stored | full | 2 × 3000 ✓ |
| [35900, 36101) | stored | full | 2 × 201 ✓ |

[connect · recover](../../../../../../examples/sdk/offline-singing/cast_receiver.mjs) · [check_live_switch.mjs](../../../../../../examples/sdk/offline-singing/check_live_switch.mjs) · [check_exit_worker.py](../../../../../../examples/sdk/offline-singing/check_exit_worker.py)

~~~js
// The host supplies the worker pool and confirms process exit in exchange.
player.connect(stateBytes, stateSha256, scoreBytes, hello, exchange,
  async ({ticket, start, frames}, inspect) => {
    const worker = pool.candidates.find(candidate => {
      try {
        return inspect(candidate.hello).local;
      } catch (error) {
        pool.report(candidate, error);
        return false;
      }
    });
    if (!worker) throw Error("No compatible local worker");
    return {
      hello: worker.hello,
      exchange: job => worker.exchange(job),
      ticket: worker.reserveTicketAfter(ticket)
    };
  });
~~~

| check_first_cast.mjs · 48 kHz | ticket | [start, end) | result |
|---|---:|---|---|
| check_exit_worker.py | 1 | [34000, 40000) | exit 23 |
| cast_worker.py · B | 4 | [34000, 40000) | 2 × 6000 ✓ |
| cast_worker.py · B | 5 | [34000, 40000) | 2 × 6000 ✓ |

| offline-cast-state/5 · 48 kHz | ticket | [start, end) | PCM |
|---|---:|---|---|
| pitch + /s/ | 1 → 2 | [35000, 105000) | 2 × 70000 ✓ |
| /s/ · 103500 | 3 | [103400, 103601) | 2 × 201 ✓ |
| −20 cents · 120 → 60 BPM · 36000 | 4 | [35900, 36101) | 2 × 201 ✓ |

[createReviewedSeekPlayer](../../../../../../examples/sdk/offline-singing/cast_receiver.mjs) · [check_live_switch.mjs](../../../../../../examples/sdk/offline-singing/check_live_switch.mjs) · [check_first_cast.mjs](../../../../../../examples/sdk/offline-singing/check_first_cast.mjs)

~~~js
import {createReviewedSeekPlayer} from "./cast_receiver.mjs";

const player = createReviewedSeekPlayer();
player.connect(stateA, pinA, scoreBytes, helloA, job => workerA.exchange(job));
player.select(34000, 6000);
const pendingA = player.dispatch(1);
player.connect(stateB, pinB, scoreBytes, helloB, job => workerB.exchange(job));
player.select(34000, 6000);
const current = await player.dispatch(1, 30000);
const retired = await pendingA;
player.close();
~~~

| Windows x64 · 48 kHz | voice.lower | voice.lead | dispatch(ticket) → Promise |
|---|---|---|---|
| A · 1 | alto | extended | null |
| B · 1 | extended | extended | Map&lt;voiceId, Buffer&gt; · 2 × 6000 |

[createReviewedSeekController](../../../../../../examples/sdk/offline-singing/cast_receiver.mjs) · [check_reviewed_seek.mjs](../../../../../../examples/sdk/offline-singing/check_reviewed_seek.mjs) · [check_candidate_clock.py](../../../../../../examples/sdk/offline-singing/check_candidate_clock.py)

~~~js
import {createReviewedSeekController} from "./cast_receiver.mjs";

const player = createReviewedSeekController(stateBytes, stateSha256, scoreBytes, hello);
player.select(99000, 6000);
const a = player.dispatch(8);
player.select(100499, 3);
player.select(103499, 3);
const b = player.dispatch(9);
// Send a and b via the host. Deliver replies in completion order.
const current = player.accept(replyB); // Map<voiceId, Buffer> · OSTFPCM1
const late = player.accept(replyA);    // null
player.cancel();
player.close();
~~~

| select(start, frames) | dispatch(ticket) | accept(reply) |
|---|---|---|
| 99000, 6000 | 8 | 8 → null |
| 100499, 3 | — | — |
| 103499, 3 | 9 | 9 → 2 × 3 |

[--prepare-seek / --accept-seek](../../../../../../examples/sdk/offline-singing/restore_cast.mjs) · [prepareReviewedSeek](../../../../../../examples/sdk/offline-singing/cast_receiver.mjs) · [check_candidate_clock.py](../../../../../../examples/sdk/offline-singing/check_candidate_clock.py)

~~~text
node restore_cast.mjs --prepare-seek SCORE.ostf STATE.json STATE_SHA256 HELLO.json TICKET START FRAMES
node restore_cast.mjs --accept-seek SCORE.ostf STATE.json STATE_SHA256 HELLO.json TICKET START FRAMES SENT.json REPLY.json NEW_DIR
prepareReviewedSeek(bytes, pin, score, hello, ticket, start, frames) → {request, accept(reply) → Map<voiceId, Buffer>}
~~~

| offline-cast-state/4 · 48 kHz | START | FRAMES |
|---|---:|---:|
| state | 100500 | 3000 |
| 1 | 103499 | 3 |
| 2 | 99000 | 6000 |
| 3 | 100499 | 3 |
| 4 | 100500 | 3000 |
| 5 | 103499 | 3 |

| offline-cast-state/5 · PPQ | pointFrame | [START, END) | PCM |
|---|---:|---|---|
| 960 | 36162 | [36062, 36263) | 2 × 201 ✓ |
| 960000 | 36162 | [36062, 36263) | 2 × 201 ✓ |


[check_pair · check_candidate_clock.py](../../../../../../examples/sdk/offline-singing/check_candidate_clock.py) · [cast_receiver.mjs](../../../../../../examples/sdk/offline-singing/cast_receiver.mjs) · 48 kHz

| voiceId | left → right | fromFrame → toFrame | [100500, 103500) |
|---|---|---|---|
| voice.lead | a.lead.1 → s.lead.2 | 102000 → 103500 | a.lead.1 |
| voice.lower | a.lower.1 → s.lower.2 | 102000 → 100500 | s.lower.2 |

[Fractional tempo · check_candidate_clock.py](../../../../../../examples/sdk/offline-singing/check_candidate_clock.py)

~~~powershell
python -B -X utf8 examples/sdk/offline-singing/check_candidate_clock.py
~~~

| 128 → 97.5 → 83.25 → 123.456 → 101.1 BPM | PPQ 960 | PPQ 960000 |
|---|---|---|
| lower · pitchEdit · 48 kHz | 36162 | 36162 |
| lead · 83730 → 84811 | tick 2760 → 2790 | ambiguous boundary tick |
| pitchEdit only · [35162,89162) | 2 × 54000 | 2 × 54000 identical |

[--first-candidates / --first-compare](../../../../../../examples/sdk/offline-singing/restore_cast.mjs) · [Node host](../../../../../../examples/sdk/offline-singing/check_first_cast.mjs) · [scoreClock](../../../../../../examples/sdk/offline-singing/score_clock.mjs)

~~~text
CHOICES.json = ["compact-wide","alto","extended"]
node restore_cast.mjs --first-candidates BASE voice.lower CHOICES.json
node restore_cast.mjs --first-compare BASE voice.lower CHOICES.json SENT.jsonl REPLIES.jsonl
~~~

| mixed.ostf · voice.lower | ticket | supported | checks |
|---|---|---|---|
| compact-wide | 21 | false | es /i/ · a.lower.2 · 108000 |
| alto | 22 | true | ✓ |
| extended | 23 | true | ✓ |

| mixed.ostf · PLAN.json | song tick | 48 kHz frame |
|---|---|---|
| lower · 100 → −20 cents | 1440 | 36000 |
| lead · /ɑ/ → /s/ | 2760 → 2790 | 102000 → 103500 |
| tempo · 120 → 60 BPM | 1440 | 36000 |

alto · ticket 32 → 34 · [34000,106000) · 2 × 72000 frames

[SINGERS.json · --singer-policies](../../../../../../examples/sdk/offline-singing/restore_cast.mjs) · [check_first_cast.mjs](../../../../../../examples/sdk/offline-singing/check_first_cast.mjs)

~~~js
// Alternative host library using the demo inventory above. Review each
// binding before storing it. Do not recreate it when a route changes.
const singers=[
  {singerBinding:hello.routes.extended,ipaByLanguage:demo},
  {singerBinding:hello.routes.alto,ipaByLanguage:demo},
  {singerBinding:hello.routes["compact-wide"],ipaByLanguage:{...demo,es:["s"]}}
];
writeFileSync("SINGERS.json",JSON.stringify(singers),{flag:"wx"});
~~~

| mixed.ostf · voice.lower | es | --first-check |
|---|---|---|
| extended | s, i | supported |
| compact-wide · host A | i | supported |
| compact-wide · host B | s | unsupported-language-phoneme · a.lower.2 · 108000 |

| mixed.ostf · 48 kHz | voice.lead | voice.lower | --first-render |
|---|---|---|---|
| ja / en / es / zh / fr | supported | supported | ✓ |
| lead es = [i] · PLAN.json | unsupported-language-phoneme · s.lead.2 · [103500,108000) | supported | × |
| lower en omitted | supported | unsupported-language | × |

[PLAN.json · singing-region-events/1](../../../../../../examples/sdk/offline-singing/check_first_cast.mjs) · [mixed.ostf](../../../../../../examples/sdk/offline-singing/mixed.ostf) · [clip-point-cents/2](../../../../../../examples/sdk/offline-singing/cast_receiver.mjs)

~~~json
{
  "format": "singing-region-events/1",
  "moves": [{"voiceId":"voice.lead","left":"a.lead.1","right":"s.lead.2","fromFrame":102000,"toFrame":103500}],
  "pitchEdit": {
    "version": 2,
    "sourceSha256": "8e30e79139d7a986bbe557c69e173a14f1eb06f0a87312623cc40b9bc580e990",
    "points": [{"voiceId":"voice.lower","clipId":"clip.lower","noteId":"lower.a","curveId":"curve.lower","at":480,"expectedCents":100,"cents":-20}]
  }
}
~~~

| mixed.ostf · 48 kHz · [34000,106000) | voice.lower | voice.lead |
|---|---|---|
| pitchEdit | 100 → −20 cents | = original |
| pitchEdit + moves | = pitchEdit | /ɑ/ → /s/ +1500 frames (31.25 ms) |
| offline-cast-state/5 | 72000 frames identical | 72000 frames identical |

| mixed.ostf · 48 kHz · [34000,40000) | voice.lower · 0.pcm | voice.lead · 1.pcm |
|---|---|---|
| 1 → 2 | alto | extended |
| 3 → 4 | extended · changed | extended · identical |
| 5 | — | ɬ · unsupported-phoneme |

[--prepare-request / --accept-reply](../../../../../../examples/sdk/offline-singing/restore_cast.mjs) · [restoreCastState](../../../../../../examples/sdk/offline-singing/cast_receiver.mjs) · [check_cast_trio_recall.mjs](../../../../../../examples/sdk/offline-singing/check_cast_trio_recall.mjs)

~~~text
node restore_cast.mjs --prepare-request SCORE.ostf STATE.json STATE_SHA256 HELLO.json TICKET
node restore_cast.mjs --accept-reply SCORE.ostf STATE.json STATE_SHA256 HELLO.json TICKET REQUEST.json REPLY.json NEW_DIR
~~~

~~~js
// Node host, working directory examples/sdk/offline-singing.
// exchange(line) sends one line and returns a single JSON response as UTF-8 bytes.
import {execFileSync} from "node:child_process";
import {writeFileSync} from "node:fs";
async function recall(score,state,pin,hello,ticket,request,reply,out,exchange) {
  const args=[score,state,pin,hello,String(ticket)];
  const run=(mode,...files)=>execFileSync(process.execPath,
    ["restore_cast.mjs",mode,...args,...files],{maxBuffer:4194304,windowsHide:true});
  const line=run("--prepare-request");
  writeFileSync(request,line,{flag:"wx"});
  writeFileSync(reply,await exchange(line),{flag:"wx"});
  run("--accept-reply",request,reply,out);
}
~~~

| offline-cast-worker/1 · offline-cast-state/5 | ticket | 48 kHz | NEW_DIR |
|---|---|---|---|
| reviewed take | 41 | [34000,40000) | voices.json + 0.pcm … 2.pcm |
| stale reply | 40 | [34000,40000) | — |
| changed start | 41 | [34001,40001) | — |

[--inspect](../../../../../../examples/sdk/offline-singing/restore_cast.mjs) · [inspectCastState](../../../../../../examples/sdk/offline-singing/cast_receiver.mjs) · [playStoredCast](../../../../../../examples/sdk/offline-singing/play_stored_cast.mjs) · [check_cast_trio_recall.mjs](../../../../../../examples/sdk/offline-singing/check_cast_trio_recall.mjs)

~~~text
node restore_cast.mjs --inspect STATE.json STATE_SHA256 PROJECT.ostfp APPROVED_SHA256 [--worker PYTHON SCORE.ostf WORKER_OPTIONS... | --greeting HELLO.json SCORE.ostf]
~~~

~~~powershell
# Example from examples/sdk/offline-singing with host-supplied pins and paths
node restore_cast.mjs --inspect $reviewJson $trustedDigest $newProject $approvedSha256
node restore_cast.mjs --inspect $reviewJson $trustedDigest $newProject $approvedSha256 --greeting $helloJson $originalScore
node restore_cast.mjs --inspect $reviewJson $trustedDigest $newProject $approvedSha256 --worker $python $originalScore --preflight --event-plan --bank alto $altoPath $altoPin --bank mid $midPath $midPin
~~~

| offline-cast-state/5 · Windows x64 | playback.verified | resynthesis.checked | resynthesis.ready |
|---|---|---|---|
| Node · --inspect | true | false | — |
| --greeting · matching snapshot | true | true | true |
| --worker · worker-unavailable / worker-exit | true | false | — |
| --worker · mid voicebank 1 → 2 | true | true | false |
| --worker · alto + mid missing | true | true | false |
| --worker · restored banks + wrong archive pin | false | true | true |

~~~json
{"playback":{"verified":true,"voiceOrder":["voice.middle","voice.lead","voice.lower"]},"resynthesis":{"checked":true,"source":"worker","ready":false,"voices":[{"voiceId":"voice.middle","route":"mid","status":"missing-bank"},{"voiceId":"voice.lead","route":"extended","status":"available"},{"voiceId":"voice.lower","route":"alto","status":"missing-bank"}]}}
~~~

~~~powershell
$python = (Get-Command python).Source
node examples/sdk/offline-singing/check_cast_worker.mjs $python
# Optional, after building the group probe from clap/README.md
node examples/sdk/offline-singing/check_cast_worker.mjs $python build/singing-clap-demo
~~~

| mixed.ostf · 48 kHz | voice.lead | voice.lower |
|---|---|---|
| extended × 2 | full | full |
| voice.lower → alto | reused | full |
| voice.lead → compact-wide | full | reused |
| same selection after unsupported IPA | reused | reused |
| lead note 69 → 71 | partial | reused |
| [35000,44600) | reused | reused |

[joinCast](../../../../../../examples/sdk/offline-singing/cast_receiver.mjs) · [approved · OSTFP](cast-recall.md) · [check_cast_worker.mjs](../../../../../../examples/sdk/offline-singing/check_cast_worker.mjs)

~~~js
// Host retains the requests and their replies from one worker session.
const states = joinCast([{request: left, reply: a}, {request: right, reply: b}],
                        ["voice.lead", "voice.lower"], 21000, 231480);
const leadState = states.get("voice.lead"); // Buffer, OSTFPCM1
~~~

`joinCast(windows, voiceOrder, start, frames, approved?) → Map<string, Buffer>`

~~~text
mixed.ostf     21000             87001                      252480
48 kHz PCM       |----- 66001 -----|--------- 165479 ----------|
                 |---------------- 231480 --------------------|
voice.lead     CLAP max |Δ float32| vs full take
host Hz        44100         48000         96000
split          0.304827      0             0.186707
joined         0             0             0
~~~

[cast_receiver.mjs](../../../../../../examples/sdk/offline-singing/cast_receiver.mjs) · `--state-reuse` · `ostfpcm1-sha256/1`

`knownStates(packets: Map<string, Buffer>) → Record<string, string>`

`receiveCast(request, reply, voiceOrder, approved?, held?) → Map<string, Buffer>`

~~~js
// Start cast_worker.py with --state-reuse. Retain the exact request and buffers.
const request = {...nextJob};
if (hello.stateReuse === "ostfpcm1-sha256/1") request.knownStates = knownStates(held);
const reply = await exchange(request);
const packets = receiveCast(request, reply, voiceOrder, approved, held);
// For joinCast or prepareCast keep {request, reply, held} together per window.
~~~

| mixed.ostf · 231480 frames | state | stateSha256 | JSON bytes · UTF-8 |
|---|---|---|---:|
| full | lead + lower | — | 1235647 |
| lower → alto | lower | lead | 618395 |
| lead → compact-wide | lead | lower | 618403 |
| unchanged | — | lead + lower | 1163 |
| lead note 69 → 71 | lead | lower | 618496 |
| 69 → 71 · statePatch | — | lower | 130928 |

[stem-patch/1](../phoneme-window/stem-patch.md) · [applyStemPatch](../../../../../../examples/sdk/phoneme-window/receive_stem_patch.mjs)

~~~js
// Optional insertion immediately before exchange(request) above.
// previous is the accepted reply for held. Retain both until all voices pass.
if (hello.statePatch === "stem-patch/1" && held.has("voice.lead") && request.knownStates) {
  request.patchBases = {"voice.lead": previous.voices["voice.lead"].requestId};
}
// Optional for separated edits. Omit for the original contiguous payload.
if (request.patchBases && hello.patchRanges === "s16le-ranges/1")
  request.patchRanges = hello.patchRanges;
// Send as above, then call receiveCast(request, reply, voiceOrder, approved, held).
~~~

~~~text
48 kHz            21000             204000            252442    252480
voice.lead        |----- held --------|-- 96884 bytes ---|-- held --|
voice.lower       |---------------------- held ---------------------|
statePatch        { header: stem-patch/1, pcm: base64, packetSha256: hex }
~~~

[s16le-ranges/1](../../../../../../examples/sdk/offline-singing/cast_receiver.mjs) · [two edits](../../../../../../examples/sdk/offline-singing/check_cast_worker.mjs) · [limits](../../../../../../examples/sdk/offline-singing/check_cast_ranges_transport.py)

~~~powershell
python -I -B examples/sdk/offline-singing/check_cast_ranges_transport.py
~~~

~~~text
mixed.ostf + rest · 48 kHz · lead notes 1 and 5 +2 semitones
statePatch.ranges = [[24003,78000],[204000,252442]]
statePatch.pcm    = base64(PCM[24003,78000) || PCM[204000,252442))
                     53997 frames   126000 retained   48442 frames
JSON bytes           610827 → 274873
~~~

[clip-point-cents/2](../../../../../../examples/sdk/offline-singing/check_cast_pitch_batch.mjs) · [pitch_edit](../phoneme-window/pitch-edit.md)

```powershell
node examples/sdk/offline-singing/check_cast_pitch_batch.mjs $python build/singing-clap-demo build/pitch-pair-listen
```

```js
if (hello.pitchBatch !== "clip-point-cents/2") throw Error("batch unavailable");
candidate.eventPlan = {format:hello.eventPlan, pitchEdit:{
  version:2, sourceSha256:candidate.cast.sourceSha256, points:[
    {clipId:"clip.lead",voiceId:"voice.lead",noteId:"lead.a",curveId:"curve.lead",
      at:0,expectedCents:0,cents:-32},
    {clipId:"clip.lead",voiceId:"voice.lead",noteId:"lead.a",curveId:"curve.lead",
      at:960,expectedCents:100,cents:0}
  ]
}};
```

`check_cast_pitch_batch.mjs` · Windows x64 · 48 kHz · 120 → 60 BPM · [35000, 38000)

| voice | curve | at (ticks) | expectedCents → cents | pointFrame |
|---|---|---:|---:|---:|
| voice.lead | linear | 0 | 0 → −32 | 24000 |
| voice.lead | linear | 240 | 10 → 12 | 30000 |
| voice.lead | linear | 960 | 100 → 0 | 60000 |
| voice.lower | step | 480 | 100 → −20 | 36000 |

[clip-point-cents/1](../../../../../../examples/sdk/offline-singing/check_cast_pitch.mjs) · [pitch_edit](../phoneme-window/pitch-edit.md) · [CLAP](clap/README.md)

~~~powershell
node examples/sdk/offline-singing/check_cast_pitch.mjs $python build/singing-clap-demo build/pitch-listen
# build/pitch-listen/pitch-comparison.wav · 48 kHz mono · +100 → −50 cents
~~~

~~~js
// --event-plan --pin-profile --preflight, mixed.ostf
if (hello.pitchEdit !== "clip-point-cents/1") throw Error("pitch preview unavailable");
candidate.eventPlan = {format:hello.eventPlan, pitchEdit:{
  version:1, sourceSha256:candidate.cast.sourceSha256,
  voiceId:"voice.lead", clipId:"clip.lead", noteId:"lead.a", curveId:"curve.lead",
  at:960, expectedCents:100, cents:-50
}};
const checked = await exchange(candidate);
const audition = prepareReviewedCast(candidate, checked, voiceOrder, nextTicket(), 21000, 39000);
const pitchReply = await exchange(audition.request);
const audio = audition.accept(pitchReply);
~~~

[scoreEditRequest · reopenScorePreflight](../../../../../../examples/sdk/offline-singing/cast_receiver.mjs) · [save_score_edits](../../../../../../examples/sdk/offline-singing/save_cast_events.py) · [check_cast_pitch.mjs](../../../../../../examples/sdk/offline-singing/check_cast_pitch.mjs)

`scoreEditRequest(request, reply, voiceOrder, held?) → {sourceSha256, rateHz, moves, pitchEdit?}`

`save_score_edits(raw, request) → (score_bytes, receipt)`

`reopenScorePreflight(take, voiceOrder, receipt, saved, hello, ticket) → preflight request`

~~~js
const take = {request:audition.request, reply:pitchReply};
const proposal = scoreEditRequest(take.request, pitchReply, voiceOrder);
writeFileSync("edits.json", JSON.stringify(proposal), {flag:"wx"});
const receipt = JSON.parse(execFileSync(python, [
  "-I","-B","-X","utf8","examples/sdk/offline-singing/save_cast_events.py",
  "--score",originalPath,"--moves","edits.json","--output","edited.ostf"
]));
const fresh = reopenScorePreflight(take, voiceOrder, receipt, readFileSync("edited.ostf"),
  hello, nextTicket());
const reportAfterSave = await exchange(fresh);
const cleanTake = prepareReviewedCast(fresh, reportAfterSave, voiceOrder, nextTicket(),
  take.request.start, take.request.frames);
const regenerated = cleanTake.accept(await exchange(cleanTake.request));
~~~

| lead.a · 48 kHz | clip tick | song tick | pointFrame | target Hz @ 57000 | CLAP F0 Hz |
|---|---:|---:|---:|---:|---:|
| +100 cents | 960 | 1920 | 60000 | 464.48 | 464.51 |
| −50 cents | 960 | 1920 | 60000 | 428.25 | 428.27 |

[singing-region-events/1](../../../../../../examples/sdk/offline-singing/check_cast_events.mjs) · [events](../phoneme-window/region-events.md) · [frame moves](../phoneme-window/frame-boundaries.md)

~~~powershell
node examples/sdk/offline-singing/check_cast_events.mjs $python
# Optional CLAP integration after building host.exe and voice.clap
node examples/sdk/offline-singing/check_cast_events.mjs $python build/singing-clap-demo
# Optional final argument must be a new directory
node examples/sdk/offline-singing/check_cast_events.mjs $python build/singing-clap-demo build/phone-listen
~~~

~~~js
// Launch cast_worker.py --pin-profile --smooth-pickup-s --event-plan --state-reuse.
// On first selection retain the profile separately from the OSTF and cast.
if (hello.renderProfile?.format !== "offline-render-profile/1") throw Error("profile unavailable");
const renderProfile = structuredClone(hello.renderProfile);
if (hello.eventPlan !== "singing-region-events/1") throw Error("event plan unavailable");
const preview = {...nextJob, renderProfile, eventPlan:{format:hello.eventPlan, moves:[
  {voiceId:"voice.lead",left:"a.lead.1",right:"s.lead.2",fromFrame:102000,toFrame:103500}
]}};
const result = await exchange(preview);
const audio = receiveCast(preview,result,voiceOrder,undefined,held);
const units = result.eventPlan.lyricUnits;
const phones = result.voices["voice.lead"].events;
// After accepting the preview, serialize this object to moves.json.
const moves = boundaryRequest(preview,result,voiceOrder,held);
~~~

[sourceWindow · joinTransportCast · 44.1/48/96 kHz](clap/group.md) · [boundaryRequest](../../../../../../examples/sdk/offline-singing/cast_receiver.mjs) · [save_cast_events.py](../../../../../../examples/sdk/offline-singing/save_cast_events.py)

~~~powershell
& $python -I -B examples/sdk/offline-singing/save_cast_events.py --score examples/sdk/offline-singing/mixed.ostf --moves moves.json --output edited.ostf
~~~

~~~js
// Read receipt from the local writer's stdout and saved from edited.ostf (Buffer).
// freshHello and nextTicket belong to the destination worker.
const job = reopenCast({request:preview, reply:result, held}, voiceOrder,
                       receipt, saved, freshHello, nextTicket);
const rendered = await freshExchange(job);
const packets = receiveCast(job, rendered, voiceOrder);
~~~

~~~text
mixed.ostf · 48 kHz · 120 → 60 BPM
lead    /ɑ/       102000 |---- /s/ ----| 108000 /i/
preview /ɑ/          103500 |-- /s/ ---| 108000 /i/
tick                     2760 → 2790
PCM [103501,108501)     4499 × /s/  + 501 × /i/
~~~

[audition_edits.mjs](../../../../../../examples/sdk/offline-singing/audition_edits.mjs) · [CLAP host](../../../../../../examples/sdk/offline-singing/clap/host.cpp) · [mixed.ostf](../../../../../../examples/sdk/offline-singing/mixed.ostf)

| 48 kHz mono WAV | comparison.wav / matched.wav (s) | Full RMS (dBFS) | Δ frames vs previous | Changed samples |
|---|---:|---:|---:|---:|
| original.wav | 0–1.50 | −14.435 | — | — |
| timing.wav · /s/ +31.25 ms | 1.85–3.35 | −14.408 | [102000,252431) | 150393 |
| vowel.wav · /i/ → /e/ | 3.70–5.20 | −13.601 | [108005,190672) | 68211 |

[continuous.py](../../../../../../examples/sdk/offline-singing/continuous.py) · [cast_worker.py](../../../../../../examples/sdk/offline-singing/cast_worker.py) · [check_cast_events.mjs](../../../../../../examples/sdk/offline-singing/check_cast_events.mjs)

~~~powershell
node examples/sdk/offline-singing/check_cast_events.mjs $python build/singing-clap-demo build/phone-anchor --anchor-pickup-s
~~~

| mixed.ostf · /s/ 125 → 93.75 ms | Δ frames at 48 kHz | Changed samples | Edited /i/ first 10 ms RMS |
|---|---|---:|---:|
| default | [102000,252431) | 150393 | −20.275 dBFS |
| --anchor-pickup-s | [102000,108000) | 6000 | −20.329 dBFS |

[check_smooth_pickup.py](../../../../../../examples/sdk/offline-singing/check_smooth_pickup.py) · [check_smooth_pickup.mjs](../../../../../../examples/sdk/offline-singing/check_smooth_pickup.mjs)

~~~powershell
& $python -I -B -X utf8 examples/sdk/offline-singing/check_smooth_pickup.py
node examples/sdk/offline-singing/check_smooth_pickup.mjs $python compare.wav
~~~

| compare.wav · 48 kHz | /s/ 3850 frames | /s/ 3800 frames | /i/ [108000,156000) |
|---|---:|---:|---|
| --anchor-pickup-s | 0 s | 1.85 s | ≠ |
| --smooth-pickup-s | 3.70 s | 5.55 s | = |

[offline-render-profile/1](../../../../../../examples/sdk/offline-singing/cast_worker.py) · [receiveCast / reopenCast](../../../../../../examples/sdk/offline-singing/cast_receiver.mjs)

~~~powershell
node examples/sdk/offline-singing/check_cast_events.mjs $python build/singing-clap-demo --smooth-pickup-s
~~~

~~~text
hello.renderProfile → host snapshot → request.renderProfile = reply.renderProfile
                                       ↓
                                reopenCast → freshHello.renderProfile must match
~~~

[offline-cast-preflight/1](../../../../../../examples/sdk/offline-singing/cast_worker.py) · [receiveCastPreflight](../../../../../../examples/sdk/offline-singing/cast_receiver.mjs) · [Python](../../../../../../examples/sdk/offline-singing/check_cast_preflight.py) · [Node](../../../../../../examples/sdk/offline-singing/check_cast_preflight.mjs)

`receiveCastPreflight(request, reply) → checks[voiceId] = {selection, status, phonemeStatus, languageStatus, diagnostics, engineId?, eventCount?}`

~~~powershell
& $python -I -B -X utf8 examples/sdk/offline-singing/check_cast_preflight.py
~~~

~~~js
// Worker options --preflight --pin-profile --event-plan
if (hello.preflight !== "offline-cast-preflight/1") throw Error("preflight unavailable");
const candidate = {protocol:hello.protocol, ticket:nextTicket(), preflight:hello.preflight,
  score:originalScore.toString("base64"), cast:proposedCast, renderProfile:hello.renderProfile,
  eventPlan:{format:hello.eventPlan, moves:[{voiceId:"voice.lead", left:"a.lead.1",
    right:"s.lead.2", fromFrame:102000, toFrame:103500}]}};
const report = await exchange(candidate);
const checks = receiveCastPreflight(candidate, report);
if (report.supported && report.castReview) {
  const next = prepareReviewedCast(candidate, report, voiceOrder, nextTicket(), 103501, 5000);
  const packets = next.accept(await exchange(next.request));
}
~~~

[prepareSingerAudition](../../../../../../examples/sdk/offline-singing/cast_receiver.mjs) · [check_cast_pitch_batch.mjs](../../../../../../examples/sdk/offline-singing/check_cast_pitch_batch.mjs)

~~~sh
node examples/sdk/offline-singing/check_cast_pitch_batch.mjs PYTHON NATIVE --singer-only
node examples/sdk/offline-singing/check_cast_pitch_batch.mjs PYTHON NATIVE --held-singer-only
node examples/sdk/offline-singing/check_cast_pitch_batch.mjs PYTHON NATIVE --chain-singers-only
node examples/sdk/offline-singing/check_cast_pitch_batch.mjs PYTHON NATIVE --competing-singers-only
node examples/sdk/offline-singing/check_cast_pitch_batch.mjs PYTHON NATIVE --shared-singers-only
node examples/sdk/offline-singing/check_cast_pitch_batch.mjs PYTHON NATIVE --restart-shared-only
node examples/sdk/offline-singing/check_cast_pitch_batch.mjs PYTHON NATIVE --restart-render-only
node examples/sdk/offline-singing/check_cast_pitch_batch.mjs PYTHON NATIVE --shared-timeout-only
node examples/sdk/offline-singing/check_review_archive.mjs PYTHON --timeout-playback-only
node examples/sdk/offline-singing/check_review_archive.mjs PYTHON --timeout-seek-only NATIVE
node examples/sdk/offline-singing/check_review_archive.mjs PYTHON --timeout-loop-only NATIVE
node examples/sdk/offline-singing/check_review_archive.mjs PYTHON --timeout-queue-only NATIVE
node examples/sdk/offline-singing/check_review_archive.mjs PYTHON --shared-fallback-only
node examples/sdk/offline-singing/check_review_archive.mjs PYTHON --shared-bank-routes-only
node examples/sdk/offline-singing/check_review_archive.mjs PYTHON --distinct-banks-only
node examples/sdk/offline-singing/check_review_archive.mjs PYTHON --bank-launch-loss-only
node examples/sdk/offline-singing/check_review_archive.mjs PYTHON --cancel-bank-launch-only
node examples/sdk/offline-singing/check_review_archive.mjs PYTHON --bank-startup-timeout-only
~~~

~~~js
const trial = prepareSingerAudition(take, voiceOrder, hello, nextTicket(), change);
const report = await exchange(trial.request);
const checks = receiveCastPreflight(trial.request, report);
if (report.supported) {
  const held = take.packets; // optional Map<voiceId, Buffer> from previous accept()
  const render = trial.prepare(report, nextTicket(), held);
  const reply = await exchange(render.request);
  const packets = render.accept(reply);
  // For later saveReviewedCastState(render.request, reply, voiceOrder, held)
  // retain the original held map while reply contains references.
  presentCandidate(packets);
} else {
  showDiagnostics(checks);
}
~~~


`trial.render(report, nextTicket, exchange, held?) → Promise<{request, reply, packets, held, retried}>`

~~~js
// Alternative after the same successful preflight
const candidate = await trial.render(report, nextTicket, exchange, take.packets);
const saved = saveReviewedCastState(candidate.request, candidate.reply,
  voiceOrder, candidate.held);
const reverse = prepareSingerAudition(candidate, voiceOrder, hello, nextTicket(), {
  voiceId: change.voiceId, current: change.selection, selection: change.current,
  policy: take.request.languagePolicies[change.voiceId]
});
~~~

[createSharedSingerWorker](../../../../../../examples/sdk/offline-singing/cast_receiver.mjs) · [--shared-singers-only](../../../../../../examples/sdk/offline-singing/check_cast_pitch_batch.mjs)

~~~js
// exchangeOne writes a single JSON line and reads one response.
const hub = createSharedSingerWorker(hello, exchangeOne, lastTicket, {
  preflightMs: 30000, renderMs: 180000
});
const left = hub.editor();
const right = hub.editor();
try {
  const results = await Promise.allSettled([
    left.run(take, voiceOrder, leadChange, take.packets),
    right.run(take, voiceOrder, lowerChange, take.packets)
  ]);
  for (const [index, result] of results.entries()) {
    if (result.status === "rejected") showError(index, result.reason);
    else if (result.value.isCurrent()) presentCandidate(index, result.value.packets);
  }
} finally {
  left.close();
  right.close();
  await hub.close();
}
~~~

[--restart-shared-only](../../../../../../examples/sdk/offline-singing/check_cast_pitch_batch.mjs) · [exit fixture](../../../../../../examples/sdk/offline-singing/check_exit_worker.py)

~~~js
// After a transport failure and before closing the hub or editor
async function reconnectEditor(hub, editor, replacement, take, order, newChange) {
  await hub.reconnect(replacement.hello, (...args) => replacement.exchange(...args));
  return editor.run(take, order, newChange, take.packets);
}
~~~

[hub.fallback](../../../../../../examples/sdk/offline-singing/cast_receiver.mjs) · [openStoredCast](../../../../../../examples/sdk/offline-singing/play_stored_cast.mjs) · [--shared-fallback-only](../../../../../../examples/sdk/offline-singing/check_review_archive.mjs)

~~~js
// After transport failure, inspect the new greeting before reconnecting.
const info = await hub.fallback(nextHello, stateBytes, statePin, scoreBytes);
showMissingBanks(info.missing);
const handle = openStoredCast(stateBytes, statePin, projectPath, approvedProjectSha256);
const playback = await hub.fallback(nextHello, stateBytes, statePin, scoreBytes,
  {handle, approved: approvedProjectSha256});
if (playback.isCurrent()) {
  playSaved(playback.packets, playback.rateHz, playback.start, playback.frames);
}
~~~

[hub.bankRecovery](../../../../../../examples/sdk/offline-singing/cast_receiver.mjs) · [--shared-bank-routes-only](../../../../../../examples/sdk/offline-singing/check_review_archive.mjs)

~~~js
const recovery = hub.bankRecovery(nextHello, stateBytes, statePin, scoreBytes);
const locations = new Map();
for (const {voicebank, uses} of recovery.banks) {
  locations.set(voicebank.sha256, await locateLocalBank(voicebank, uses));
}
if (recovery.isCurrent()) {
  const restoredArgs = recovery.registrations(locations);
  // Keep available registrations and replace only the missing ones.
  const worker = await launchWorker([...availableArgs, ...restoredArgs]);
  await hub.reconnect(worker.hello, job => worker.exchange(job));
}
~~~

[recovery.stage](../../../../../../examples/sdk/offline-singing/cast_receiver.mjs) · [--distinct-banks-only](../../../../../../examples/sdk/offline-singing/check_review_archive.mjs)

~~~js
// Reuse the same recovery object for successive file selections.
async function locateOneBank(digest, absolutePath) {
  const step = recovery.stage(new Map([[digest, absolutePath]]));
  if (!step.ready) return showMissingBanks(step.remaining);
  const result = await recovery.launch((args, signal) =>
    launchWorker([...availableArgs, ...args], signal), 30000);
  if (result.mode === "missing") return showMissingBanks(result.remaining);
  return result.worker; // host closes it after the hub drains
}
~~~

[editor.runWithFallback](../../../../../../examples/sdk/offline-singing/cast_receiver.mjs) · [--timeout-playback-only](../../../../../../examples/sdk/offline-singing/check_review_archive.mjs)

~~~js
// Use a hub with deadlines. Retain the previous reviewed take independently.
const handle = openStoredCast(stateBytes, statePin, projectPath, approved);
const result = await editor.runWithFallback(take, voiceOrder, change,
  {handle, approved}, take.packets);
if (result.isCurrent()) {
  if (result.mode === "stored") {
    showSavedCast(result.cast, result.timeout);
    playSaved(result.packets, result.rateHz, result.start, result.frames);
  } else {
    presentCandidate(result.packets);
  }
}
~~~

[readTransport](../../../../../../examples/sdk/offline-singing/cast_receiver.mjs) · [--timeout-seek-only](../../../../../../examples/sdk/offline-singing/check_review_archive.mjs) · [CLAP](../../../../../../examples/sdk/offline-singing/clap/host.cpp)

~~~js
// Control thread, after runWithFallback or hub.fallback
if (result.mode === "stored" && result.isCurrent()) {
  const block = result.readTransport(44100, 32001, 2000);
  if (block.isCurrent()) queueVoiceBuffers(block.first, block.rateHz, block.pcmF32LE);
}
~~~

[readLoop](../../../../../../examples/sdk/offline-singing/cast_receiver.mjs) · [--timeout-loop-only](../../../../../../examples/sdk/offline-singing/check_review_archive.mjs)

~~~js
// Precompute blocks off the audio thread at 48 kHz.
let cursor = 36799;
for (const count of [17, 257, 512, 2048]) {
  if (!result.isCurrent()) break;
  const block = result.readLoop(48000, cursor, count, 35279, 36816);
  if (!block.isCurrent()) break;
  queueLoopBlock(block);
  cursor = block.nextFrame;
}
~~~

[openRecoveringReceiver](../../../../../../examples/sdk/offline-singing/queue_session.mjs) · [check_queue_partial.py](../../../../../../examples/sdk/offline-singing/check_queue_partial.py) · [check_queue_stage.py](../../../../../../examples/sdk/offline-singing/check_queue_stage.py) · [check_queue_exit.py](../../../../../../examples/sdk/offline-singing/check_queue_exit.py) · [--timeout-queue-only](../../../../../../examples/sdk/offline-singing/check_review_archive.mjs)

~~~js
const publisher = openRecoveringReceiver(python, routes);
try {
  queue.seek(48000, 36799, 35900, 36805);
  queue.enqueue(17);
  queue.enqueue(512);
  const {block, active, recovered} = await publisher.publish(queue, 48000, 36799, 17);
  if (block.isCurrent()) await publisher.publish(queue, 48000, block.nextFrame, 512);
} finally {
  publisher.close();
}
~~~

[openReceiver](../../../../../../examples/sdk/offline-singing/queue_session.mjs) · [QueuedReceiver](../../../../../../examples/sdk/offline-singing/receive_queued.py) · [--timeout-queue-only](../../../../../../examples/sdk/offline-singing/check_review_archive.mjs)

~~~js
const receiver = openReceiver(python, routes);
try {
  queue.seek(48000, 36799, 35900, 36805);
  queue.enqueue(17);
  const candidate = await receiver.stage(queue, 48000, 36799, 17);
  if (candidate.block.isCurrent()) await receiver.commit(candidate);
  else await receiver.clear();
} finally {
  receiver.close();
}
~~~

`receive_queued.py --session VOICE_ID ...` · UTF-8 JSON + LF ≤4096 bytes · one command → one reply
~~~json
{"op":"stage","bytes":315}
~~~
`stage` → queued-voices/1 (bytes) → `{"ok":true,"result":{"token":"…","receipt":{"id":"…","sha256":"…"}}}`

`commit` / `discard` → `{"op":"commit","ticket":{"token":"…","receipt":{"id":"…","sha256":"…"}}}`

`current` / `clear` → `{"op":"current"}` · `{"op":"clear"}`

`result` → null | `{"token":"…","id":"…","planes":["sha256…","sha256…"]}` · `{"ok":false,"error":"rejected"}`

[queue.deliver](../../../../../../examples/sdk/offline-singing/cast_receiver.mjs) · [prepare](../../../../../../examples/sdk/offline-singing/receive_queued.py) · [--timeout-queue-only](../../../../../../examples/sdk/offline-singing/check_review_archive.mjs)

~~~js
queue.seek(48000, 36799, 35900, 36805);
queue.enqueue(17);
const ready = await queue.deliver(48000, 36799, 17, prepare);
if (ready.isCurrent()) commitPrepared(ready.receipt.id);
~~~

`queued-voices/1` · UTF-8 JSON + LF (≤65536 bytes) + mono F32LE × count × voices.length

~~~json
{"format":"queued-voices/1","id":"a1713a61-b963-4fb8-9083-65bc9963bb79","rateHz":48000,"first":36799,"count":17,"nextFrame":35911,"wraps":1,"voices":["voice.lower","voice.lead"]}
~~~

[createQueue](../../../../../../examples/sdk/offline-singing/cast_receiver.mjs) · [--timeout-queue-only](../../../../../../examples/sdk/offline-singing/check_review_archive.mjs)

~~~js
const queue = result.createQueue();
queue.seek(48000, 36799, 35279, 36816);
const next = queue.enqueue(17); // 35279
queue.enqueue(512);
const block = queue.take(48000, 36799, 17);
if (block.isCurrent()) sendToHost(block.pcmF32LE);
queue.seek(48000, next); // discard the pending 512 frames and exit loop
queue.close();
~~~

[createSingerAuditionSession](../../../../../../examples/sdk/offline-singing/cast_receiver.mjs) · [--competing-singers-only](../../../../../../examples/sdk/offline-singing/check_cast_pitch_batch.mjs)

~~~js
const session = createSingerAuditionSession(); // one per editor
async function selectSinger(change) {
  try {
    const candidate = await session.run(take, voiceOrder, hello, change,
      nextTicket, (job, signal) => exchange(job, signal), take.packets);
    if (candidate.isCurrent()) presentCandidate(candidate.packets);
  } catch (error) {
    if (error.name === "AbortError") return;
    if (error.checks) showDiagnostics(error.checks);
    else throw error;
  }
}
function closeEditor() { session.cancel(); }
~~~

[prepareSingerPreflight](../../../../../../examples/sdk/offline-singing/cast_receiver.mjs) · [check_cast_preflight.py](../../../../../../examples/sdk/offline-singing/check_cast_preflight.py) · [Node](../../../../../../examples/sdk/offline-singing/check_cast_preflight.mjs)

~~~js
const voiceId = "voice.lead";
const selection = {route: "guest", binding: hello.routes.guest};
const job = prepareSingerPreflight(take, voiceOrder, hello, nextTicket(), {
  voiceId, current: take.request.cast.voices[voiceId], selection,
  policy: guestPolicy // singerBinding + ipaByLanguage from the host
});
const report = await exchange(job);
const checks = receiveCastPreflight(job, report);
if (report.supported) {
  const trial = prepareReviewedCast(job, report, voiceOrder, nextTicket(), 90000, 18000);
  const reply = await exchange(trial.request);
  const packets = trial.accept(reply);
  presentCandidate(packets);
} else {
  showDiagnostics(checks);
}
~~~

`prepareReviewedCast(candidate, report, voiceOrder, ticket, start, frames) → {request, accept(reply) → Map<voiceId, Buffer>}`

`castReview = {reviewSha256, bindingSha256}` · `[103501,108501) ∩ [104501,108501) = 4000 frames at 48 kHz`

[ipa-by-language/1](../phoneme-window/language-limits.md) · [check_cast_preflight.mjs](../../../../../../examples/sdk/offline-singing/check_cast_preflight.mjs)

~~~js
// Optional host declarations before sending the candidate above.
if (hello.languagePolicies !== "ipa-by-language/1") throw Error("language check unavailable");
candidate.languagePolicies = Object.fromEntries(voiceOrder.map(id => [id, {
  singerBinding: structuredClone(candidate.cast.voices[id].binding),
  ipaByLanguage: {ja:["s","ɯ"], en:["ɑ"], es:["s","i"], zh:["y"], fr:["ɛ"]}
}]));
// Test only: keep Japanese /s/ and disallow Spanish /s/ on the lead.
candidate.languagePolicies["voice.lead"].ipaByLanguage.es = ["i"];
~~~

| voice.lead · mixed.ostf | phonemeStatus | languageStatus | diagnostic |
|---|---|---|---|
| extended | supported | not-declared | — |
| extended · ja/en/es/zh/fr | supported | supported | — |
| extended · es = i | supported | blocked | unsupported-language-phoneme · s.lead.2 · [103500,108000) |
| limited · en omitted | blocked | blocked | unsupported-language + unsupported-phoneme · a.lead.1 |

| mixed.ostf · a.lead.1 → X-SAMPA A | voice.lead | voice.lower | PCM render calls |
|---|---|---|---:|
| extended + extended | supported | supported | 0 |
| limited + extended | blocked · ɑ · lead.1 · [60000,103500) | supported | 0 |
| unmapped token | blocked | unchecked | — |

[check_review_archive.mjs](../../../../../../examples/sdk/offline-singing/check_review_archive.mjs) · [bake_preview.mjs](../../../../../../examples/sdk/offline-singing/bake_preview.mjs) · [play_stored_cast.mjs](../../../../../../examples/sdk/offline-singing/play_stored_cast.mjs)

~~~powershell
node examples/sdk/offline-singing/check_review_archive.mjs $python
node examples/sdk/offline-singing/check_review_archive.mjs $python --pitch
# Equipped host, example with a local alto bank and smooth pickup
node examples/sdk/offline-singing/bake_preview.mjs $python $originalScore $reviewJson $trustedDigest $newProject --smooth-pickup-s --bank alto $bank $bankSha256
# After separate approval of the project, choose one destination per command
node examples/sdk/offline-singing/restore_cast.mjs --stored $newProject $reviewJson $trustedDigest $storedOut $approvedSha256
node examples/sdk/offline-singing/restore_cast.mjs $python $originalScore $reviewJson $trustedDigest $autoOut --on-missing-bank $newProject $approvedSha256 --preflight --event-plan --smooth-pickup-s --bank alto $bank $bankSha256
node examples/sdk/offline-singing/restore_cast.mjs $python $originalScore $reviewJson $trustedDigest $hybridOut --hybrid-preview $newProject $approvedSha256 --preflight --event-plan --smooth-pickup-s --bank alto $bank $bankSha256
~~~

[offline-cast-state/5](../../../../../../examples/sdk/offline-singing/cast_receiver.mjs) · [1](../../../../../../examples/sdk/offline-singing/check_cast_pitch.mjs) · [2](../../../../../../examples/sdk/offline-singing/check_cast_pitch_batch.mjs)

```js
const session = saveReviewedCastState(take.request, reply, voiceOrder);
// Host stores session.bytes and an independently trusted session.sha256.
// Keep the original score bytes. Start with --pin-profile --event-plan --preflight.
const recall = restoreCastState(session.bytes, session.sha256, originalScore, hello, 1);
const packets = recall.accept(await sendToWorker(recall.request));
```

[offline-cast-state/4](../../../../../../examples/sdk/offline-singing/cast_receiver.mjs) · [restore_cast.mjs](../../../../../../examples/sdk/offline-singing/restore_cast.mjs) · [check_cast_preflight.mjs](../../../../../../examples/sdk/offline-singing/check_cast_preflight.mjs)

`saveReviewedCastState(request, reply, voiceOrder, held?) → {bytes, sha256}`

~~~js
// Local reviewed render with an optional host language table.
const take = prepareReviewedCast(candidate, report, voiceOrder, nextTicket(), 103501, 5000);
const rendered = await exchange(take.request);
take.accept(rendered);
const savedReview = saveReviewedCastState(take.request, rendered, voiceOrder);
// On restart use the original score and independently retained digest.
const resume = restoreCastState(savedReview.bytes, savedReview.sha256, originalScore, hello, nextTicket());
const verified = resume.accept(await exchange(resume.request));
~~~

~~~powershell
node examples/sdk/offline-singing/restore_cast.mjs $python $originalScore $reviewJson $trustedDigest $newOutput --preflight --event-plan
~~~

| /4 · --hybrid-preview · 48 kHz | voice.lead | voice.lower | PCM |
|---|---|---|---|
| No event plan | full | stored | 2 × 5000 |
| Event metadata | full | stored | 2 × 5000 |
| Boundary edit | full | stored | 2 × 5000 |
| Same edit · --reuse-hybrid | reused | stored | 2 × 5000 |

| /4 · 48 kHz · 2 voices | Stored | Reopened |
|---|---|---|
| ja / en / es / zh / fr · X-SAMPA A | 2213 bytes | voice.lower → voice.lead |
| s.lead.2 | 103500 | 103500 |
| OSTFPCM1 | [103501,108501) | 2 × 5000 frames identical |

[offline-cast-state/1](../../../../../../examples/sdk/offline-singing/cast_receiver.mjs) · [restore_cast.mjs](../../../../../../examples/sdk/offline-singing/restore_cast.mjs) · [check_cast_events.mjs](../../../../../../examples/sdk/offline-singing/check_cast_events.mjs)

`saveCastState(request, reply, voiceOrder, held?) → {bytes, sha256}`
`restoreCastState(bytes, pin, score, hello, ticket, approvedPreview?) → {request, accept(reply)}`

~~~js
const state = saveCastState(job, rendered, voiceOrder);
writeFileSync("take.json", state.bytes, {flag:"wx"});
// Persist state.sha256 independently in the host project.
// Later, in a new host connected to a fresh --pin-profile worker:
const loaded = restoreCastState(readFileSync("take.json"), project.takeSha256,
                                readFileSync("edited.ostf"), greeting, nextTicket);
const verified = loaded.accept(await exchange(loaded.request)); // Map in saved voice order
~~~

~~~powershell
# Local extended pair, smooth pickup. Register any required banks locally with --bank.
node examples/sdk/offline-singing/restore_cast.mjs $python edited.ostf take.json $pin restored --smooth-pickup-s
~~~

~~~text
edited.ostf + take.json + host SHA-256 → fresh local worker
                                      → check both OSTFPCM1 digests
                                      → restored/0.pcm + 1.pcm + voices.json
~~~

[bake_preview.mjs](../../../../../../examples/sdk/offline-singing/bake_preview.mjs) · [bake_cast.py](../../../../../../examples/sdk/offline-singing/bake_cast.py) · [play_stored_cast.mjs](../../../../../../examples/sdk/offline-singing/play_stored_cast.mjs)

~~~powershell
# Original score + approved /3 state + local worker options → new OSTFP
node examples/sdk/offline-singing/bake_preview.mjs $python $originalScore $previewJson $trustedDigest $newProject --smooth-pickup-s --bank alto $bank $bankSha256
# After separate approval of the project digest, Node + built TypeScript SDK only
node examples/sdk/offline-singing/restore_cast.mjs --stored $newProject $previewJson $trustedDigest $newOutput $approvedSha256
~~~

`score.ostf (original) + assets/cast.json (JSON.stringify(state.cast)) + assets/edits.json (exact /3 bytes) + mix + stems → OSTFPCM1`

[offline-cast-state/3](../../../../../../examples/sdk/offline-singing/cast_receiver.mjs) · [check_cast_events.mjs](../../../../../../examples/sdk/offline-singing/check_cast_events.mjs) · [restore_cast.mjs](../../../../../../examples/sdk/offline-singing/restore_cast.mjs)

`savePreviewCastState(request, reply, voiceOrder, held?) → {bytes, sha256}`

~~~js
// --pin-profile --event-plan, original score, verified preview reply
const preview = savePreviewCastState(request, reply, voiceOrder, held);
const next = restoreCastState(preview.bytes, preview.sha256, originalScore, hello, nextTicket);
const packets = next.accept(await exchange(next.request));
~~~

~~~powershell
node examples/sdk/offline-singing/check_cast_events.mjs $python build/singing-clap-demo --smooth-pickup-s
node examples/sdk/offline-singing/restore_cast.mjs $python $originalScore $previewJson $trustedDigest $newOutput --event-plan --smooth-pickup-s
node examples/sdk/offline-singing/restore_cast.mjs $python $originalScore $previewJson $trustedDigest $autoOut --on-missing-bank $newProject $approvedSha256 --event-plan --smooth-pickup-s --bank alto $bank $bankSha256
node examples/sdk/offline-singing/restore_cast.mjs $python $originalScore $previewJson $trustedDigest $hybridOut --hybrid-preview $newProject $approvedSha256 --event-plan --smooth-pickup-s --bank alto $bank $bankSha256
~~~

| voice.lead · 48 kHz | Before | Preview | Δ |
|---|---:|---:|---:|
| a.lead.1 → s.lead.2 | 102000 | 103500 | +1500 frames |
| /s/ → vowel | 108000 | 108000 | 0 frames |

[offline-cast-state/2](../../../../../../examples/sdk/offline-singing/cast_receiver.mjs) · [playStoredCast](../../../../../../examples/sdk/offline-singing/play_stored_cast.mjs) · [restore_cast.mjs](../../../../../../examples/sdk/offline-singing/restore_cast.mjs) · [check_stored_state.mjs](../../../../../../examples/sdk/offline-singing/check_stored_state.mjs) · [OSTFP](cast-recall.md)

`saveArchiveCastState(request, reply, voiceOrder, held?) → {bytes, sha256}`

`playStoredCast(bytes, pin, project, approved) → Map<string, Buffer>`

[openStoredCast](../../../../../../examples/sdk/offline-singing/play_stored_cast.mjs) · [--stored-seek](../../../../../../examples/sdk/offline-singing/restore_cast.mjs) · [CLAP](../../../../../../examples/sdk/offline-singing/clap/host.cpp)

`openStoredCast(bytes, pin, project, approved) → {firstFrame, endFrame, saved, read, prepareSeek, renderWindows}`

`saved() → Map<string, Buffer>`

`read(rateHz, first, count) → {start, frames, packets: Map<string, Buffer>}`

```js
const take = openStoredCast(bytes, pin, project, approved);
const {start, frames, packets} = take.read(44100, 32000, 2000);
// 48 kHz source [34829, 37007). Keep the original 44.1 kHz host interval.
```

```powershell
node examples/sdk/offline-singing/check_review_archive.mjs $python --pitch build/singing-clap-demo
node examples/sdk/offline-singing/restore_cast.mjs --stored-seek $project $state $pin $newOutput $approved 48000 102000 3000
```

| /5 · 48 kHz | firstFrame | endFrame (exclusive) |
|---|---:|---:|
| OSTFP | 21000 | 252480 |
| saved() | 35000 | 40000 |
| read(48000, 102000, 3000) | 102000 | 105000 |

`prepareSeek(score, hello, ticket, rateHz, first, count) → {request, accept}` · [receiver](../../../../../../examples/sdk/offline-singing/cast_receiver.mjs) · [test](../../../../../../examples/sdk/offline-singing/check_review_archive.mjs)

```js
// Worker startup options include --pin-profile --preflight --event-plan
// --hybrid --reuse-hybrid --fallback <project> <approved> and local singer settings.
const archive = openStoredCast(bytes, pin, project, approved);
const seek = archive.prepareSeek(originalScore, hello, nextTicket, 96000, 203999, 9600);
const packets = seek.accept(await sendToWorker(seek.request));
// Use the host interval [203999, 213599) at 96 kHz with the returned 48 kHz source packets.
```

```powershell
node examples/sdk/offline-singing/restore_cast.mjs $python $originalScore $reviewJson $trustedDigest $newOutput --hybrid-seek $newProject $approvedSha256 48000 102000 3000 --preflight --event-plan --smooth-pickup-s --bank alto $bank $bankSha256
```

| /5 · 48 kHz source · [21000, 252480) | voice.lead | voice.lower |
|---|---|---|
| 1 | full | stored |
| 2–7 | reused | stored |

[registered-bank-recall/1](../../../../../../examples/sdk/offline-singing/cast_worker.py) · [restoreCastState](../../../../../../examples/sdk/offline-singing/cast_receiver.mjs) · [checkBankChanges](../../../../../../examples/sdk/offline-singing/check_review_archive.mjs)

```js
// hello.hybridPreview from --pin-profile --hybrid --fallback with --event-plan or --preflight
const {format, projectSha256, bankRoutes} = hello.hybridPreview;
if (format !== "registered-bank-recall/1" || projectSha256 !== approved ||
    !bankRoutes.includes("alto")) throw Error("unexpected fallback registration");
// Keep the original greeting. Use a new ticket for each transport request.
const plan = archive.prepareSeek(originalScore, hello, nextTicket, 48000, 102000, 3000);
const group = plan.accept(await sendToWorker(plan.request));
```

| /5 · one worker | Hz | first | count | voice.lower |
|---|---:|---:|---:|---|
| 1 | 48000 | 102000 | 3000 | local |
| 2 | 48000 | 102000 | 3000 | stored |
| 3 | 96000 | 203999 | 9600 | stored |
| 4 | 48000 | 102000 | 3000 | SHA-256 mismatch, no PCM |
| 5 | 48000 | 102000 | 3000 | local |
| 6 | 44100 | 32000 | 2000 | stored |

`renderWindows(score, hello, rateHz, first, counts, host) → Promise<Map<string, Buffer>>`
· [openStoredCast](../../../../../../examples/sdk/offline-singing/play_stored_cast.mjs) · [prepareTransportCast](../../../../../../examples/sdk/offline-singing/cast_receiver.mjs) · [CLAP test](../../../../../../examples/sdk/offline-singing/check_review_archive.mjs)

```js
const revision = currentRevision();
const packets = await archive.renderWindows(originalScore, hello, 96000, 203999, [3000, 6600], {
  isCurrent: () => currentRevision() === revision,
  nextTicket: () => ++ticket,
  exchange: request => sendToWorker(request),
  retryOnBankLoss: true
});
```

| /5 · Windows x64 | Hz | first | counts | 48 kHz retry [start, end) |
|---|---:|---:|---|---|
| stored → local | 96000 | 203999 | 3000 + 6600 | [101999, 106800) |
| local → stored | 44100 | 93300 | 1200 + 1000 + 1000 | [101551, 105034) |
| stored → stored | 44100 | 94500 | 1000 + 1000 | — |

[check_cast_trio_recall.mjs](../../../../../../examples/sdk/offline-singing/check_cast_trio_recall.mjs) · [CLAP --trio-seek-rate / --trio-handoff / --trio-sequence](clap/group.md) · /5 · 48 kHz source [34000, 40000)

| Host Hz | first | counts | 48 kHz source windows | Shared frame |
|---:|---:|---|---|---:|
| 44100 | 31238 | 1839 + 3673 | [34000, 36003) + [36002, 40000) | 36002 |
| 48000 | 34000 | 2000 + 4000 | [34000, 36000) + [36000, 40000) | — |
| 96000 | 68001 | 3999 + 7999 | [34000, 36001) + [36000, 40000) | 36000 |

```powershell
node examples/sdk/offline-singing/check_cast_trio_recall.mjs $python build/singing-clap-demo
```

| Missing banks before | Missing banks after | retryOnBankLoss | Result |
|---|---|---|---|
| lower + middle | lower | false | 1 retry · 3 × 6000 |
| lower | middle | false | rejected · 44100 Hz |
| lower | middle | true | 1 retry · 3 × 6000 |
| middle | lower + middle | true | 1 retry · 3 × 6000 |
| lower + middle | lower + middle | false | 0 retries · 3 × 6000 |
| lower + middle | middle → lower + middle | true | rejected on retry · 96000 Hz |






~~~js
// Local --pin-profile worker, exact cast bytes from the OSTFP writer.
const req = {...job, ticket:host.reserveTicket(), castBytes:readFileSync("cast.json").toString("base64")};
const result2 = await freshExchange(req);
const archiveState = saveArchiveCastState(req, result2, voiceOrder);
writeFileSync("archive-state.json", archiveState.bytes, {flag:"wx"});
// Retain archiveState.sha256 and the independently approved OSTFP SHA-256.
~~~

~~~powershell
# Built sdk/typescript/dist and Node. No worker on the playback path.
node examples/sdk/offline-singing/restore_cast.mjs --stored group.ostfp archive-state.json $statePin restored $archivePin
# End-to-end fixture, including synthesis and creation of the two test archives
& $python -I -B -X utf8 examples/sdk/offline-singing/check_cast_recall.py --stored-state
~~~

| offline-cast-state/2 | Input | Verification |
|---|---|---|
| restoreCastState | .ostf + worker + banks | profile, bindings, request IDs, packet hashes |
| playStoredCast | approved .ostfp + Node + TypeScript SDK | score, cast bytes, profile or legacy defaults, stem IDs, mix, packet hashes |

~~~powershell
& $python -I -B -X utf8 examples/sdk/offline-singing/cast_worker.py --pin-profile --smooth-pickup-s --nasal-links --fallback $newProject $approvedSha256 --hybrid --reuse-hybrid --bank alto $bank $bankSha256
~~~

`lead / lower (48 kHz) → full / stored → reused / stored → full / full → full / stored`

[CLAP build](clap/README.md) · [check_stored_state.mjs](../../../../../../examples/sdk/offline-singing/check_stored_state.mjs) · [host.cpp](../../../../../../examples/sdk/offline-singing/clap/host.cpp) · `--recall-rate`

| Hz | Host start | Host frames | 48 kHz source start | Source frames | Peak abs. error |
|---:|---:|---:|---:|---:|---:|
| 44100 | 95092 | 4594 | 103501 | 5001 | 1.94627e-8 |
| 48000 | 103501 | 5000 | 103501 | 5000 | 0 |
| 96000 | 207002 | 10000 | 103501 | 5001 | 0 |

[bake_cast.py](../../../../../../examples/sdk/offline-singing/bake_cast.py) · [read_cast.mjs](../../../../../../examples/sdk/phoneme-window/read_cast.mjs) · [check_cast_recall.py](../../../../../../examples/sdk/offline-singing/check_cast_recall.py)

~~~powershell
& $python -I -B -X utf8 examples/sdk/offline-singing/check_cast_recall.py --profiled-state
& $python -I -B -X utf8 examples/sdk/offline-singing/check_cast_recall.py --profiled-state build/singing-clap-demo
& $python -I -B -X utf8 examples/sdk/offline-singing/bake_cast.py $score $cast $newProject --bank alto $bank $bankSha256 --smooth-pickup-s --nasal-links
~~~

`score + cast + local banks + worker settings → new OSTFP (mix + stems + renderProfile) → /2 + approved SHA-256 → OSTFPCM1`

[inspectCastState](../../../../../../examples/sdk/offline-singing/cast_receiver.mjs) · [--on-missing-bank](../../../../../../examples/sdk/offline-singing/restore_cast.mjs) · [check_stored_state.mjs](../../../../../../examples/sdk/offline-singing/check_stored_state.mjs)

`inspectCastState(bytes, pin, score, hello) → {voices, local, canCheckArchive}`

~~~powershell
node examples/sdk/offline-singing/restore_cast.mjs $python mixed.ostf archive-state.json $statePin restored --on-missing-bank group.ostfp $archivePin --bank alto $bankPath $bankPin
~~~

| voice.lower | voice.lead | local | canCheckArchive · /2 |
|---|---|---|---|
| available | available | true | false |
| missing-bank | available | false | true |
| unregistered | available | false | false |
| binding-mismatch | available | false | false |

## en

On BankDigestMismatch the worker evicts local region entries by the route used at the last successful cache commit. The failed request can assign different voices. The hybrid cache drops the decoded bundle and the affected local stems, including temporarily absent ones. Without a committed assignment it clears all entries. [Persistent recovery](cast-recall.md#en)

`{"code":"bank-digest-mismatch","voiceId":"voice.lower"}` · A readable bank whose bytes differ from the registered SHA-256 raises BankDigestMismatch (ValueError). The worker reports the saved voice IDs using the affected route. [acceptOrKeep](clap/group.md#en)

`{"code":"missing-bank","voiceId":"voice.lower"}` · If registered files alone are missing at route resolution, the error reply lists one diagnostics entry per affected saved voice. The initial greeting can be stale. [acceptOrKeep](clap/group.md#en)

`read_join.py` · Pass the trusted join command’s stdout as DIGEST and repeat the host interval in frames. The standalone Python reader checks the digest, transport, voice order and all packets before creating the output directory. Only after exit 0, use playback.json to place each mono file at startFrame. Each file holds frameCount little-endian float32 samples, no header or leading silence. Linear interpolation uses absolute song time at 44100, 48000 or 96000 Hz and divides signed PCM by 32768. This offline reference does not filter aliases, open an audio device or reapprove a project.

`--join-receipts` · Run Node as an external process. Prepare each local request against the same pinned state. Retain the exact transport arguments, send the JSON line and accept the reply with the same arguments. Acceptance writes receipt.json automatically and prints the new state digest. Use the original state digest to join 1–64 trusted directories in playback order. For stored voices supply --archive and the independent project digest. All joined packets are then compared with the corresponding approved cut. Read voices.json, numbered PCM files and join.json after exit 0. Stdout is the SHA-256 of join.json. Each part records its receipt digest, ticket, interval and modes in voice order. No new state is created by joining.

`joinTransportReceipts` · Join consecutive accepted results or trusted CLI files from the same saved state, in voice order. Supply state bytes and their independent digest. For stored audio also pass the approved OSTFP digest. Receipt hashes alone cannot authenticate untrusted files. The DAW intervals must cover the requested range exactly. Overlapping interpolation samples must agree and are copied once. Gaps, reordered voices, changed bindings or a switch between stored and local audio reject the whole join. The output is 48 kHz source PCM. The two-window example matched the original 72000 frames per voice across the tempo change.

`receipt.transport` · selectTransport(rateHz, first, count) preserves the DAW request in receipt.transport. With --with-receipt, --stored-seek and --hybrid-seek do the same. Plain select and playback without a transport request omit this optional field. The top-level fields still describe 48 kHz packets. Use the requested interval for playback and include interpolation samples only once across adjacent windows. withTransportInterval(receipt, rateHz, first, count) returns a copy and rejects inconsistent packet coordinates. The independent rational test checks 2280 intervals and 6840 mismatches.

`--with-receipt · OSTFP` · Playback also supports --with-receipt. Keep the worker options and registered bank pins for the original render. For archive-only playback ticket is null and each requestId identifies the archived render. Hybrid playback reports the accepted worker ticket and each voice mode. storedProjectSha256 identifies the approved OSTFP when used. These playback commands never write a new state, so writtenStateSha256 is null. The receipt describes the 48 kHz source packets including interpolation samples, even when the DAW requested a different rate.

`offline-cast-receipt/1` · Prefix an acceptance command with --with-receipt to write UTF-8 receipt.json last. Read it only after exit 0. This reference example adds format and writtenStateSha256 to the dispatchWithReceipt fields below. voices[i] describes i.pcm in voices.json order. Compare the score and state digests to your own pins, and each packet digest to the complete file. This record is not an independent approval. Without the flag, file names and stdout are unchanged. The CLI paths here use local synthesis.

`dispatchWithReceipt` · Use dispatchWithReceipt to label the exact packets being played. It takes the same arguments as dispatch and returns both stems and a detached receipt only after group validation. The ticket is the accepted attempt, including retries. The absolute interval is in 48 kHz frames. Voice order follows the saved state. packetSha256 covers the full OSTFPCM1 packet including its header. storedProjectSha256 is null when no stored audio was used. The worker reports full synthesis, partial synthesis, reused local audio or stored archive audio. The receiver checks the source against the allowed route but cannot observe internal engine computation. No selection or cancellation yields null. Invalid replies reject the promise.

`candidate.archive` · To switch from local synthesis to approved fallback without a worker exit, pass hello, exchange and archive together. The original greeting may predate the bank loss. It must advertise the approved hybrid project and a registered bank for this cast. Each switch needs a new selection and increasing ticket. A diagnostic alone never authorizes fallback. In the same process, restoring the exact bank allowed reuse of the local render. A modified file failed and the next local request still had no archive permission. After the second loss, explicit authorization restored stored playback.

`dispatch(ticket, timeoutMs, localCandidate)` · After archive recovery, pass a fully equipped worker as the optional third argument to dispatch. Select a window inside the approved archive and use a ticket newer than those used on both connections. The candidate receives no archive approval. Only a complete, byte-identical match for every stem switches subsequent requests to local synthesis. A missing bank or PCM mismatch rejects the promise. A superseded request returns null. The previous connection remains available on failure. Select again with a fresh ticket. A successful switch releases the archive path, so any later loss requires explicit recovery.

`recover · archive` · For a missing registered bank the host can explicitly return archive with the replacement worker. Open the OSTFP before playback. matchesStoredCast(handle, pin, approved) returns true only for the original handle and its state and project digests. The greeting must register the same approved project and bank. A different singer, missing approval, copied handle or out-of-range seek fails. Both stored and synthesized packets must match the approved cut. The /5 test simulated the initial transport exit and ran real hybrid jobs for the moved consonant and pitch change.

`inspect(hello) → {local, voices, canCheckArchive}` · The second callback argument checks a greeting against the original reviewed state without sending a job. inspect(hello).local is false for unavailable bindings. See voices for details. Incompatible profiles and missing capabilities throw. The selected worker is checked again before dispatch. The /5 test used an external lower bank and edited lead consonant. Four modified greetings omitted the bank, pitch batch, event plan or language policy support. The retry and both subsequent seeks matched the original 72000-frame render slices.

`recover({ticket, start, frames}, inspect)` · Pass an optional sixth argument to connect for one retry after confirmed process exit. Only a rejected exchange with error.code equal to OSTF_WORKER_EXIT triggers recovery. The host supplies a replacement greeting, exchange function and a safe integer ticket higher than the failed ticket and all tickets already used on that worker. The player rechecks the original score, profile, singers and capabilities, then rebuilds the same interval. Later seeks use the replacement. The timeout covers both attempts and recovery together. A new selection or cancellation discards late recovery. Worker replies, including diagnostics, never trigger retries. The host owns cleanup even when a replacement arrives late.

`createReviewedSeekPlayer` · Use one player per playback destination on the control thread. connect replaces the binding even if validation fails. Pass reviewed state and score buffers, the state digest, the worker greeting and an exchange callback returning a promise for one parsed reply. Check error.report.voices for binding differences. select uses absolute 48 kHz frames. Increase tickets per worker, including after reconnection. dispatch resolves to verified stems or null for no pending selection or a retired operation. Current failures reject. cancel retires the result and close permanently detaches the player. The host owns worker shutdown. dispatch(ticket, timeoutMs) optionally limits asynchronous waiting to 1–2147483647 ms. A timeout rejects the promise. Retiring an operation resolves it to null without waiting for the reply. Neither stops computation. Route delayed replies by the original connection and ticket. Two live workers used ticket 1. The host delayed A’s delivery until B completed. Only the lower stem changed.

`createReviewedSeekController` · Create one controller per reviewed take on the control thread. It copies state, score and greeting. select immediately retires any older request, even on invalid input. dispatch returns the latest request or null. Use positive, strictly increasing tickets on the same worker. Route replies back to the originating controller. accept returns verified stems once or null for late, duplicate or cancelled results. Invalid or future tickets throw. A malformed current reply consumes its ticket and throws. cancel drops pending audio without interrupting worker computation. Call close before changing score, singer or worker. The test reordered five recorded worker replies and exercised 1000 selections before dispatch.

`--prepare-seek / --accept-seek` · For a local reviewed take (/4 or /5), send the prepared JSON line to the worker with a fresh ticket. Keep the sent line, reply and original arguments for acceptance. START is an absolute 48 kHz frame, FRAMES is 1–2880000 (11520000 across voices). The original interval checks saved packet digests. Other intervals require local singers and the same reviewed settings and timing, then produce new audio with no prior digest. Preserve the new state.json and store the printed SHA-256 separately. Five seeks from one state matched both stems of an independent render. Missing banks require a separate archive workflow.

`check_pair` · The two-voice test adds a lower /s/ to a temporary copy of mixed.ostf. Both edits together matched separate renders for each voice over [99000, 105000). Reversing edit order and requesting [100500, 103500) reproduced the same slice. At a shared boundary the previous sample requires the left event and the boundary sample requires the right event, only if that sample is in the requested range. Four missing-event replies failed before output. A stale second edit returned no partial review. Retrying in that worker matched a fresh preflight. For both windows, a fresh worker restored both OSTFPCM1 packets byte for byte from each saved state and its separate digest.

`offline-boundary-selection/1` · Use `--event-plan selection.json` throughout the first take. Copy sourceSha256 from the query. For each of 1–256 moves, keep the original fromFrame and requested targetFrame, then set choice (exact, earlier or later) and the displayed toFrame. Optional pitchEdit follows the existing contract. The host recomputes each choice and sends singing-region-events/1 only for a matching unique tick. Missing, ambiguous or inconsistent choices reject the batch. If any score byte changes, query again and confirm the selection. Legacy plans remain accepted.

`--boundary-options` · Query the score clock before dragging a phoneme boundary. Pass a score up to 1 MiB and 1–256 absolute integer frames at 48 kHz within the timeline. Check sourceSha256 against the current bytes. In input order, results give exact and the nearest distinct earlier and later positions. Each includes frame, signed deltaFrames from the request and inclusive firstTick to lastTick. Missing positions are null. In the fractional tempo test at PPQ 960000, frame 84811 spans ticks 2789993–2790019 (ambiguous). Invalid requests fail the whole batch. The query makes no edit. Only unique targets can proceed to event preflight, which checks musical constraints. For the fractional tempo test at PPQ 960, the host requested 84812, set toFrame to 84811 and 84847 in separate plans and ran preflight for each. Only the lead PCM changed across 54000 frames.

For initial synthesis and candidate comparisons, a moved boundary must land on exactly one score tick. The host rejects a target with no exact tick or several ticks at the same frame before dispatch. A pitch edit identifies an authored tick directly. Recheck the returned point frame against the score even for one singer. Windows x64 Node/CPython tested two candidates. Pitch-only PCM matched across both PPQs. At PPQ 960 moving the lead boundary changed only the lead.

With --event-plan each comparison result includes timing.moves and, for pitch edits, timing.pitchEdit. An unresolved notation can yield timing=null. The host checks boundary and pitch frames against the score and compares resolved receipts across candidates. A disagreement rejects the batch. The shared clock supports 1–256 ordered tempo steps with only at and bpm, starting at tick zero, 1–1000 BPM and PPQ 1–960000. It rounds absolute frames to nearest, ties to even. On Windows the edited choice matched two individual stems. Five inconsistent edit cases were rejected.

Compare 2–32 distinct route aliases for one voice with --singer-policies in BASE. Reserve consecutive tickets from PREFLIGHT_TICKET. Send the UTF-8 JSON lines in order and retain both batches (≤32 MiB each, no greeting line). An incomplete or inconsistent batch fails without a partial result. results lists ticket, route, whole-cast supported and per-voice checks. The host chooses a supported entry. Set SELECTION and PREFLIGHT_TICKET to that choice and use its two individual lines as REVIEW for --first-render and --first-accept. Use a render ticket above the batch. The Windows example selected extended with ticket 24 and reproduced both stems. No automatic substitution.

Use --singer-policies with an array of reviewed inventories when changing singers. It is mutually exclusive with --language-policies. Each selected binding must match exactly one entry, including model and bank identities. Multiple voices can select the same entry. Only selected policies enter the request and saved state. Recheck every switch and keep the last accepted take until the new one passes. The table compares two host declarations for the same singer. The lower part only uses Spanish /i/. A blocked switch left both previous stems reproducible.

Optionally pass --language-policies POLICIES.json in every first-take command. The host declares exact language tags and unique IPA tokens for every selected voice, bound to its singer, model and bank. Require ipa-by-language/1 and review the inventory again after changing singers. Without a policy, language support is undeclared. --first-check distinguishes languageStatus from phonemeStatus. A blocked voice prevents the whole render. The five-language test uses authored phones and host declarations, with no automatic pronunciation or listening assessment.

For an edited first take enable --event-plan on the worker and pass the same --event-plan PLAN.json in all four host commands. Use the SHA-256 of the exact score bytes. at is a clip-relative tick at an existing pitch point. Boundary frames are absolute at 48 kHz. --first-check returns moves and pitchEdit receipts when available. Review again after changing inputs. Altered boundary ticks are refused at acceptance. The Windows example verified isolated PCM changes and exact recall without rewriting the score.

For first synthesis, expand BASE, REVIEW and WINDOW as positional arguments. Each selection pair gives a voice ID and an alias in the worker greeting, in output order. Keep current inputs, send each UTF-8 line from --first-preflight and --first-render over the host connection, and retain each request and reply. --first-check returns supported and per-voice checks. Stop on false. Use increasing positive safe integer tickets and absolute 48 kHz frames. On exit 0, --first-accept writes voices.json, numbered OSTFPCM1 files and state.json. Keep its printed SHA-256 separately for recall. The same size limits as recall apply. Windows x64 Node/CPython example, two voices without saved audio. Changing the lower singer left the lead identical. No commercial host or listening test.

For exact offline recall the host retains the trusted state pin, current worker greeting and unique positive safe integer ticket. Send the UTF-8 request line unchanged over your own connection. Before accepting, confirm the ticket is still current and refresh the greeting if the engine changed. The receiver rebuilds the expected request and validates the reply before creating a new directory of OSTFPCM1 packets. Limits in MiB are 1 each for score, state and greeting, 4 for request and 32 for reply. Consume only after exit 0. Windows x64 Node and CPython reproduced three stems exactly. A shifted request, stale ticket, changed PCM, lost route and different bank version were refused. New interpretations with different audio need a new review.

For a DAW that already has an offline-cast-worker/1 greeting, --greeting reads one JSON object (≤1 MiB) without starting a worker. source=snapshot describes only that capture. Refresh it before rendering. source=worker uses a live greeting. If checked is false, ready is absent. code distinguishes worker-unavailable, worker-exit, worker-timeout (30 s), greeting-read, greeting-json, score-read, state-check and compatibility-check. For binding-mismatch check fields and versions.{singer,model,voicebank}.{required,offered} when versions differ. Windows tests used a real bank version change and synthetic model metadata. No model audio or timeout was tested.

Run --inspect off the audio thread. Read the JSON fields even on exit 0. playback.verified checks the approved archive and saved PCM. Without --worker, Python is unnecessary and resynthesis is unchecked. With trusted local arguments the worker sends only its greeting. ready checks the score, profile and bindings, without rendering. A failed check includes error. Missing arguments or unreadable state can stop the command before JSON. In separate processes, two missing banks blocked synthesis while --stored reproduced three stems exactly. After restoration fresh synthesis also matched all three.

renderWindows accepts 1–64 consecutive lengths in host frames within one supported read interval. Use one serial worker and increasing tickets. Partial or complete bank recovery discards the fragments and requests all voices once over the complete range. Set retryOnBankLoss to true for any newly missing bank, even when a different bank returns. Both fragments must use the same approved OSTFP if both rely on stored voices. A second switch, stale revision, changed timing or different PCM rejects the group. Stable windows join without a retry. Only publish the completed group while the same revision remains current.

The optional hybridPreview greeting lists registered file banks, including those missing at startup. Compare the project digest with independent host approval. For /3–/5, prepareSeek can now keep fallback enabled even when all voices start locally. Bank availability is checked per request. A changed file, unregistered route or attempted substitution of a built-in singer fails. Older greetings retain startup-based selection. The /5 file test ran on one Windows x64 worker between offline seeks. It did not measure uninterrupted playback.

For /3–/5, prepareSeek needs the original score bytes, current worker greeting and a fresh increasing ticket. Only a missing registered bank with the expected digest permits a stored substitute. Keep the worker alive with --reuse-hybrid to reuse unchanged audio. accept checks identities, timing and both packets against the requested archive slice. The /5 test matched both fully synthesized voices for seven seeks at 44.1/48/96 kHz, including rewind and the last frame. CLI calls start fresh workers.

On the control thread, openStoredCast verifies the approved project, state and saved packet hashes before returning a handle for repeated seeks. Keep this snapshot only for that revision. Each read returns fresh 48 kHz buffers in saved voice order. Supply absolute host frames at 44100, 48000 or 96000 Hz. Include the interpolation endpoint within [firstFrame, endFrame). Short voices are zero-padded inside the mix. Invalid windows, more than 2880000 source frames or more than 11520000 across voices throw. Windows x64 CLAP compared isolated and whole playback at all three rates.

For reviewed local pitch edits the host saves /5, including the requested points and timing receipt. Without pitch edits it still writes /4. Keep the original score and trusted state digest separately. Restore requires the matching pitch capability, voice bindings and review. Reject changed timing or PCM. For /5, bake_preview.mjs requires the singers and verifies the pitch receipt before writing a new OSTFP. With independently trusted state and project digests, --stored needs only Node and the built TypeScript reader. --on-missing-bank selects the saved pair for a missing registered bank. --hybrid-preview regenerates available voices and checks them against the archive. Each path matched 5000 frames per voice at 48 kHz. A fresh Node host reproduced both 39000-frame packets without changing the score.

Keep /1 for one point. With --pin-profile --event-plan, /2 previews 1–64 distinct authored points across voices against one source digest. Use clip-local ticks and finite cents within ±2400. A stale value, duplicate or tempo-only split rejects the entire batch. Save to a new standalone .ostf via scoreEditRequest and save_cast_events.py, then repeat review with reopenScorePreflight. Both 39000-frame renders matched the preview after reopening. No direct OSTFP edit.

Commit a pitch preview to a new standalone score with scoreEditRequest and save_cast_events.py. An empty moves array saves just the point. For a joint edit both checks must pass before the output is created. Only the selected value and affected phone ticks are replaced. Existing files are never overwritten. On reopen, retain host language policies and obtain a fresh review without applying the edits again. The Windows x64 test reproduced 231480 frames per voice and preserved X-SAMPA and an opaque decimal byte for byte. This does not edit a packaged project.

For a local pitch preview, edit one authored cents point at a clip-local tick. Both values must be finite within ±2400 cents. The old value and score digest must match. Boundary moves may accompany the edit. The worker returns the absolute point frame, song tick and interpolation. The receiver compares the receipt with preflight. Use /5 for pitch recall. Windows x64 CLAP playback matched the directly edited score. Lead rerendered, lower reused. F0 is a normalized autocorrelation estimate over 40 ms around frame 57000. The WAV uses fixed gain, 10 ms edge fades and a 350 ms gap. No listening verdict.

Use /4 to reopen a reviewed local take with its optional language inventories and timing edits. Keep the exact JSON (up to 1 MiB) and its digest separately. Supply the original score, local resources and same worker settings with --pin-profile --preflight. Add --event-plan if the original request used it, even without moves. The worker checks the review again before synthesis. The host checks the returned boundaries, request IDs and packet hashes. Changed policies require a new preflight. For /4, bake_preview.mjs rechecks the inventory and engine review before rendering. The original score and exact state including the language table are in the project. Approve its digest separately. Use --stored for playback without Python or banks, or --on-missing-bank for full-group recall at open. For /4, --hybrid-preview uses approved stems only for missing registered banks. Pass the project digest as approvedPreview. The worker rechecks the language table and negotiation digest using live capabilities and the approved capabilities for missing voices before using cached or fresh synthesis. It compares full live stems to the archive. The host checks state, sources, event timing if requested and both packet hashes. A different event plan fails even with identical PCM. The table measures one Windows x64 test, not a fixed state size.

`await recovery.cancel()` · Cancel pending startup for this recovery and await cleanup. Use open(args, signal) to forward cancellation. A valid new stage or launch supersedes the previous startup. hub.close() also drains pending launches. A late worker is closed. Startup waits only until the deadline. Cleanup failures during the wait reject with AggregateError. The connected worker remains host-owned.

`await recovery.launch(open, timeoutMs = 180000)` · Specify 1–2147483647 ms for asynchronous startup. OSTF_BANK_STARTUP_TIMEOUT aborts the signal and permits retry. The launcher must stop its own child. Observe error.cleanup separately for closed, rejected or close-failed. It can remain pending if the launcher never settles. Synchronous blocking, rendering and shutdown are outside this deadline.

`await recovery.launch(open)` · After ready, open(args, signal) returns a fresh worker with hello, exchange and close. If a staged bank disappears at startup, launch closes the worker and returns missing with remaining. Keep playing the verified take and stage only those files again. Mismatched or superseded workers are closed and rejected. In connected mode the host owns the worker.

`recovery.stage(locations) → {args, remaining, ready}` · Pass one or more digest and path pairs. Each call checks all selected files again. Failure preserves previous choices. args contains all verified registrations so far. While remaining lists unresolved banks, keep the verified OSTFP take. Only reconnect when ready is true.

`hub.bankRecovery(nextHello, stateBytes, statePin, scoreBytes)` · banks groups missing routes by SHA-256. Each uses entry identifies a voice, route and singer. Pass one absolute host path per digest to registrations(locations) outside the audio thread. It checks local formant files up to 16384 bytes and returns --bank arguments only for missing routes. Reconnection or close invalidates the plan.

`await hub.fallback(nextHello, stateBytes, statePin, scoreBytes, archive?)` · For a failed connection, only a missing bank matching the saved digest is eligible. Other greeting changes fail. Without an archive, mode missing lists voiceId, route, singer and voicebank. A verified handle and project digest return mode stored with the complete saved interval, excluding pending changes. Reconnection or close invalidates isCurrent(). Check the selected take separately.

`await hub.reconnect(nextHello, nextExchange)` · After a stream failure, open a fresh worker with an identical greeting and a new exchange callback. Reconnect waits for the failed requests to settle. It keeps open editors and ticket numbering. Nothing is replayed. Submit the current selection explicitly. Changed greetings need a new hub and review. The host owns both processes. Both preflight loss and loss before a render reply were tested.

`openRecoveringReceiver(python, routes)` · Offline RAM only. Never replay a device or durable write. Serialize publish(queue, rateHz, first, count). If the receiver disconnects during transfer or commit, wait for exit. Retry the same packet only while current, at most once across both phases. Without a verified stage receipt the queue head remains available unless invalidated. Check active.planes against each voice. recovered indicates retry. A seek or close cancels recovery. On failure reopen and seek because staging may have consumed the head.

`openReceiver(python, routes)` · Use one persistent process per transport and serialize requests. stage consumes the queue head on success. commit replaces all active voices together. discard drops only the candidate. Both require its single-use ticket. current reports active PCM hashes in routing order. On seek or reconnect, clear both slots before resuming. A seek during commit can briefly precede cleanup. No device output. After a timeout (10 s), reopen and seek again.

`queue.deliver(rateHz, first, count, prepare)` · Offline example. prepare(packet) stages one plane per voice in listed order and returns {id, sha256} over all bytes including LF (lowercase hex). No playback on receipt. Only one delivery per queue position. Failure leaves the head available for retry. Seek, close and reconnect invalidate late replies. The host sets a timeout, commits only current IDs and discards unused copies. The Python probe takes ordered voice IDs as arguments, reads stdin and prints the receipt without retaining audio.

`result.createQueue()` · Use one control-thread queue per transport for stored fallback. seek(rateHz, first[, loopStart, loopEnd]) resets even at the same position after validation. enqueue(count) returns nextFrame. Limit 64 pending blocks and 11520000 samples across voices. take(rateHz, first, count) throws on empty or mismatch without consuming. Check block.isCurrent() before handoff. Seek, close() or reconnect invalidate blocks. The host must flush audio already sent.

`result.readLoop(rateHz, first, count, loopStart, loopEnd)` · Use transport frames at 44100, 48000 or 96000 Hz. Start inside [loopStart, loopEnd). The whole loop including interpolation neighbors must be available. Use nextFrame for the next block. wraps counts returns to the start, including an exact end. pcmF32LE holds count samples per voice. Limit each request to 2880000 frames and 11520000 output samples across voices. Source limits still apply. Hard wraps without crossfades may click.

`result.readTransport(rateHz, first, count)` · Use absolute transport frames at 44100, 48000 or 96000 Hz. pcmF32LE maps each voice ID to count mono float32 samples. source contains 48 kHz start, frames and OSTFPCM1 packets including interpolation neighbors. The archive spans [firstFrame, endFrame) at 48 kHz. Reject out-of-range or stale reads. Check block.isCurrent() before use. Linear interpolation allocates on the control thread.

`editor.runWithFallback(take, order, change, archive, held?)` · Only the editor whose render exceeded the configured deadline may return stored. The verified OSTFP handle must match the previous reviewed state and approved project. The saved cast excludes the pending change. Preflight failures, queued jobs and invalid approvals reject. Reconnection, cancellation or closure invalidates stored playback. Submit the change again for a live result.

`createSharedSingerWorker(hello, exchangeOne, lastTicket = 0, limits?)` · Give the hub exclusive use of one serial worker. Supply its last ticket (default 0). Each editor has run(take, order, change, held?), cancel() and close(). Cancellation skips queued work and drains a sent reply before the next write. Reopen the connection after a transport error or mismatched ticket. await hub.close() waits for outstanding I/O. Optional limits require both integer values in 1–2147483647 ms. Each timer starts at dispatch. exchangeOne(job, signal) receives a deadline signal. OSTF_SINGER_TIMEOUT includes phase, ticket and timeoutMs. Queued requests fail without replay, even if the stalled editor cancelled. Stop the process and reconnect. Omit limits for the original one-argument callback and host-managed timeout. Synchronous blocking cannot be interrupted.

`session.run(take, voiceOrder, hello, change, nextTicket, exchange, held?)` · Reuse one session per editor. After local validation, a new selection supersedes preflight, render or full retry. Use increasing tickets and route replies by ticket or use separate workers. Exchange receives an AbortSignal. Even if ignored, the host discards late replies. Check isCurrent() before applying results. cancel() invalidates the selection. The host owns worker cleanup.

`trial.render(report, nextTicket, exchange, held?)` · Pass a ticket allocator and an exchange callback. If a referenced entry disappears after dispatch, request all voices once with a new ticket and the same edits. Changed bytes, wrong references and transport errors fail. Keep the returned packets for the next switch. held and packets share the same Map.

`trial.prepare(report, renderTicket, held?)` · With --state-reuse and ostfpcm1-sha256/1, the host offers only unchanged voices from the optional held Map. Keep referenced packets through acceptance and save. A missing capability or absent entry requests full data. Stale bytes or eviction after dispatch invalidate references. Retry without held using a fresh render ticket. Two voices, 90000 frames, reserialized JSON replies measured 487549 and 247591 bytes. This measures transfer only.

`prepareSingerAudition(take, voiceOrder, hello, ticket, change)` · Use the same change object as below. prepare(report, renderTicket) retains the previous interval and rejects changed pitch or boundary timing. accept(reply) returns a Map of packets only if every other voice matches byte for byte. Use this comparison for deterministic offline engines. Keep the old take on failure.

`prepareSingerPreflight(take, voiceOrder, hello, ticket, change)` · For a reviewed local take {request, reply, held?}, supply the current selection, new route and binding, and its complete language policy. Returns a score-wide preflight request. Stale tickets, changed routes or mismatched policies throw. Keep the previous take until acceptance. The two-voice test moves the English A to Spanish s boundary to frame 103500 and changes only the lead.

Optional languagePolicies are local host declarations for every selected voice. Use --preflight --pin-profile. Match each singer binding exactly. Tags and IPA tokens must match exactly. No declaration means not-declared. Ambiguous language gives unresolved-language. A successful check covers only the submitted events. Keep the same inventory for prepareReviewedCast. Changed or removed declarations require another check. States /1–/3 cannot retain these policies and saving them is refused. The five tags in the test do not establish singer fluency or listening quality.

With --pin-profile and --preflight a supported report carries castReview. Retain it with the original candidate and send both digests unchanged for each local seek with a new ticket. The worker checks the cast, score digest, profile and event plan, then recomputes the negotiation digest before synthesis. The receiver checks the echo. Repeat preflight after an edit. Neither a signature nor permission to substitute archived audio. Windows x64, two voices, both 4000-frame overlaps matched. Simulated capability drift stopped before cache reuse.

Before switching a singer, negotiate --preflight. Send the entire candidate score and cast without start, frames or cached audio references. Optional eventPlan moves require --event-plan. A notation error stops projection before timing checks. An unchecked voice is not cleared for use. Missing local resources fail without archive fallback. Windows x64 Python measured three capability queries and zero renders across two IPA checks. Node verified the X-SAMPA table above and a subsequent 5000-frame render against a fresh worker. This checks the supplied phones only. It cannot guarantee language coverage, audio quality or future synthesis.

To reopen a timing preview without rewriting the score, save /3 separately with a trusted digest. It records shared boundaries, resolved ticks, request IDs and PCM hashes. Supply the original score, the same banks and profile, and --event-plan. Duplicate moves, changed ticks or changed audio fail. Local synthesis needs the original resources. For explicit /3 playback without banks, run bake_preview.mjs on the equipped host. It verifies resolved timing and reads back the candidate before creating a new file. The project includes the full preview state and original score. Review the printed digest independently. --stored verifies both digests, requests and PCM without Python. At open, --on-missing-bank recalls all /3 voices if a registered bank is missing. --hybrid-preview renders available voices and recalls only missing ones. Pass the approved OSTFP SHA-256 as approvedPreview to restoreCastState for hybrid requests with --pin-profile --event-plan --hybrid --fallback. The previewSha256 echo binds the event plan to the approved state. The X-SAMPA test matched both packets with the alto file missing and after recovery. /1 and /2 are unchanged. The IPA and X-SAMPA M/s cases reproduced both voices after restart.

Pass the directory containing host.exe and voice.clap after --profiled-state to repeat the table. The Windows x64 CLAP probe played two voices from a profiled hybrid seek and again after bank recovery and loss. Whole and isolated output matched exactly at block sizes 1, 257 and 512. Error is against linear interpolation. The extra source sample does not extend playback. A separate two-thread test used the recovered take and a different lower singer to check on-time, late and cancelled switches. Synthesis was offline.

Use bake_cast.py with the same local flags as the worker. Repeat --bank per file. Choose at most one of --smooth-pickup-s and --anchor-pickup-s. Review the new project before trusting its printed digest. assets/edits.json contains only renderProfile (compact UTF-8 JSON with sorted keys). /2 checks it against the saved state. Legacy {} is accepted only for default settings. For --pin-profile with --fallback, use a matching profiled archive and register each missing bank by digest. With --hybrid only missing voices use stored audio. Before returning any slice the worker compares each locally rendered stem in full to approved PCM. --reuse-hybrid retains verified synthesis across seeks. The sequence above shows a seek, recovery and loss. A one-byte change outside the seek failed before caching. Windows x64, two voices at 48 kHz, 231480 and 5001 frames matched. The test checks settings and PCM, not pronunciation quality.

With --pin-profile the greeting lists unavailable registered banks in missingBankPins by alias and expected SHA-256. No paths are sent. inspectCastState checks the state, score and profile before reporting each route. local means the greeting matches. It cannot guarantee a later render. Optional --on-missing-bank writes the report to stderr and uses local synthesis first. Only a missing bank with the matching pin permits checking the approved version 2, 3 or 4 archive. Verify all saved voices together. No automatic retry on render failure, wrong version, digest or unknown route.

Version 2 adds castSha256 and requestIds to the host state. Use the original cast bytes including whitespace. Retain both trusted digests outside the files. On a control thread explicitly choose synthesis or replay. For replay the approved offline-cast OSTFP must contain isolated stems covering the saved interval without additional musical edits. A mix alone or a changed identity fails. Version 1 still supports synthesis only. To opt in, save a verified local render again using the original cast bytes. Neither format modifies the OSTF score or OSTFP.

This optional host example saves one completed local interval without pending edits. Keep exact UTF-8 JSON bytes (up to 1 MiB) and a separate trusted digest. No PCM or worker commands are needed in the state. On restart provide the original score bytes, matching profile and local banks. accept returns the group only when every packet matches its saved digest. A mismatch requires a new approved render. Numbered files are complete OSTFPCM1 packets in voices.json order. Use a new output directory. No OSTF schema or SDK ABI change.

Optional --pin-profile requires the same renderProfile on every local request and echoes it on success. Save it alongside job.cast. On reconnect, compare the saved value with the new greeting before rendering. Keep the saved value in requests. The four fields are format, engineId, engineSha256 (continuous.py bytes) and settingsId (pickup clock and nasal links). IDs are opaque. The example excludes runtime and dependency versions, so a match alone cannot guarantee identical audio. Without this flag the old exchange remains unchanged.

Use --smooth-pickup-s alone on a local worker for linked pre-note IPA /s/ with incoming voiced gain above 0.9. This variant fixes the pulse and noise clocks at the note and gradually reduces residual voicing, resonances and power memory over the first 40 ms of possible durations. The earlier 80 ms mode and default remain available. The four excerpts above use fixed gain with 10 ms edge fades. One tick at 60 BPM changed the consonant but left the entire following vowel identical in the new mode. No perceptual rating.

Optional local --anchor-pickup-s uses a distinct reference engine ID. For an IPA /s/ with incoming voiced gain above 0.9, at least 80 ms long and ending at its note onset, restart excitation at that onset. The power follower uses an 80 ms decay reference. In this example only the edited gate changed and the lower stem was identical. Use the same flag on reopen. Shorter gates keep the original path. Crossing the threshold can change later audio. No listening verdict.

The optional directory receives three lead captures from CLAP at unity gain and measurements.json. The edits accumulate. The table gives the first through last differing song sample as a half-open interval. A timing change can affect later notes. Both comparison files use [84000,156000), 10 ms edge fades and 350 ms gaps. comparison.wav keeps gain fixed. matched.wav attenuates to the lowest excerpt RMS (within 0.001 dB after quantization). This does not establish equal perceived loudness or naturalness. The lower voice was unchanged.

Use --event-plan and request eventPlan.format for a local preview. Omit moves to inspect the original. A move adjusts an adjacent pair on one voice using absolute 48 kHz frames. The original boundary must match and the new boundary must fall exactly on a tick. The host sends the original score bytes and cast digest on every preview. The worker does not save edits. Keep the same moves on every joined window. If any local route is missing, request stored playback separately without an event plan.

On the control thread, save shared boundaries only. The writer checks sourceSha256 and exact 48 kHz frames, then creates a new standalone score (1 MiB per file). Only changed start and duration tokens are replaced. Stale edits, inexact ticks and existing outputs fail. Verify resultSha256 from stdout against the new bytes, bind a fresh cast to that digest and omit moves on reopen. Recheck any saved audio separately. No OSTFP rewrite.

Use reopenCast while the host still holds the preview. It checks both digests, all moves and the new worker’s full route bindings before returning a clean request for the same interval. Missing or changed voices stop the operation. The host can persist job.cast alongside the new score. The receipt must come from the trusted local writer.

Join events to lyricUnits by unitId for display text, pronunciation and phonetics. alphabet and symbol preserve the original notation, requestedIPA is the engine input. language can be null for an unmatched manual vowel. startFrame/endFrame are absolute, offsetFrames/frameCount describe the intersection with the packet. A negative noteOffsetFrames marks a pickup. scorePitchSegments are clipped score targets in cents, not measured pitch. Read actualFrame and toTick from eventPlan.moves. A changed boundary may affect PCM beyond the edited phone.

With negotiated patchRanges, the worker can omit up to 63 unchanged gaps of at least 64 frames, longest first. Only a smaller reply uses ranges. When present, 2–64 strictly separated absolute [start,end) pairs in ascending order cover the outer endpoints of the patch. Decode pcm once, consume two bytes per frame in order and fill gaps from the verified base. The receiver checks the expanded stem-patch/1 and packet digests before returning any voices. Without ranges, use the single span below. The two-edit fixture included a rest and a tempo change. Both voices matched a separate cold render.

For local edits, set patchBases before sending. It maps a subset of knownStates voice IDs to their previous request IDs. A matching previous render allows one span from the first changed frame through the last, including any unchanged frames between them. Coordinates are absolute and the end is exclusive. The header hashes raw PCM. packetSha256 covers the entire reconstructed OSTFPCM1. Each voice returns exactly one of state, stateSha256 or statePatch. Missing or stale bases, spans over 32 s or a patch no smaller than a full packet use full delivery for changed voices. Reject corrupt results as a group and retry with a new ticket without either hint.

Enable --state-reuse and check the greeting before sending knownStates. Each entry maps a voice ID to 64 lowercase hexadecimal SHA-256 digits over the entire binary OSTFPCM1 packet including its header. For local synthesis a match replaces state with stateSha256. A miss sends state. This is independent of engine cache mode. The receiver checks the retained bytes again and returns a copy. Keep the old group on failure and retry with a new ticket and no knownStates if the buffers expired. Stored and hybrid replies always send full packets. The table counts response bytes excluding the line ending. No synthesis speedup measured.

Join adjacent synthesized regions at 48 kHz on the control thread before converting to host rate. Independent playback interpolates the last sample toward zero at the cut. The diagram compares the summed split outputs and the joined output with one full CLAP take. Both voices matched the full PCM. The playback comparison used the lead. Pass the original host requests in increasing ticket order from one worker with the same score, cast and per-voice request IDs. Supply the absolute start and total length in frames. Gaps, overlaps, incomplete coverage, unapproved recall and source changes throw. Keep the previous group on error. Limits are 60 s and 11,520,000 frames across voices.

An external host can change a single singer without restarting the worker. Run a trusted Python interpreter with `-I -B -X utf8 examples/sdk/offline-singing/cast_worker.py`. Optionally repeat `--bank ALIAS PATH SHA256` for local formant files. The host supplies the reviewed digest separately. Never execute a command or resolve a path from score data. The example registry has two built-in profiles and supports the example formant bank format. No installation or stable SDK ABI change.

Use one serialized worker per session, off the audio callback. Read its initial UTF-8 JSON line with protocol and routes (alias → offline-singer/1 identity). Match these against saved identities when reopening. Send one JSON line per edit and read its response before sending the next. The following object is constructed from a Node Buffer score, a positive increasing safe integer ticket and the registered routes.

~~~js
const select = route => ({route,binding:routes[route]});
const message = {
  protocol:"offline-cast-worker/1", ticket, score:score.toString("base64"),
  start:21000, frames:231480,
  cast:{format:"offline-cast/1",sourceSha256:createHash("sha256").update(score).digest("hex"),
    voices:{"voice.lead":select("extended"),"voice.lower":select("alto")}}
};
~~~

Use the exact original score bytes (UTF-8, ≤1 MiB). A complete request including LF is limited to 4 MiB. The half-open absolute 48 kHz interval must fit the mix. Maximum 2,880,000 frames per packet and 11,520,000 frames across voices. Limits of the selected engine still apply. Use the exact set of voice IDs. Never reuse a ticket, including after refusal. On invalid framing restart the worker. EOF closes the session.

A successful line echoes protocol, ticket and sourceSha256. By default each voices[id] includes selection, requestId, reuse.mode and state (base64 OSTFPCM1). Compare the latest ticket, digest, complete cast, coordinates and byte lengths before handing off the group. Without knownStates, complete packets are sent even when synthesis was reused. An error line contains error and may include diagnostics. Keep the last accepted set on errors or stale responses. Failed pronunciation is not substituted. A packet alone cannot restore the score or its cast.

Windows x64, Node 24.19.0 and CPython 3.12.14. Verified the table, five refusals and a two-instance C++17 CLAP 0.2.0 stopped-load test including rollback on truncated or shifted lower packets. Reuse is measured from the renderer reports and PCM equality. No commercial DAW, arbitrary soundfont, listening or real-time test.

## ja

BankDigestMismatch が発生すると、ワーカーは前回キャッシュを確定したときの配役に基づき、該当する登録名の区間キャッシュを破棄します。失敗した要求の配役と異なる場合があります。保存音声との併用時は、読み込み済みの保存音声と該当する全声部のローカル合成結果を破棄します。一時的に音源がない声部も対象です。確定した配役がなければ全件を消去します。[接続維持時の復旧](cast-recall.md#ja)

`{"code":"bank-digest-mismatch","voiceId":"voice.lower"}` · 読み取った音源の内容が登録済み SHA-256 と異なると BankDigestMismatch（ValueError）が発生します。ワーカーは該当する音源の割り当てを使う保存声部IDを返します。 [acceptOrKeep](clap/group.md#ja)

`{"code":"missing-bank","voiceId":"voice.lower"}` · 音源の割り当て確認時に登録済みファイルの不足だけが判明した場合、エラー応答の diagnostics に該当する保存声部ごとの項目を返します。起動時の応答だけでは現在の有無を判断できません。 [acceptOrKeep](clap/group.md#ja)

`read_join.py` · 信頼できる結合コマンドの標準出力を DIGEST に指定し、ホストが要求した開始フレームと長さを再指定します。独立した Python 受信例は照合値、再生区間、声部順、全パケットを検証してから出力先を作ります。終了コード 0 の場合だけ playback.json に従い、各モノラルファイルを startFrame に配置します。各ファイルはヘッダーも先頭の埋め草もなく、リトルエンディアンの float32 が frameCount 個です。曲頭基準で 44100、48000、96000 Hz に線形補間し、符号付き PCM を 32768 で割ります。オフライン例で、折り返し防止フィルター、機器出力、プロジェクトの再承認は含みません。

`--join-receipts` · Node は外部プロセスとして呼び出します。ローカル合成では各区間に同じ元の保存状態と照合値を使います。ホストは指定した区間を保持して要求JSONを1行送り、同じ引数で応答を受け取ります。受け取り時に receipt.json を自動で書き、新しい状態の照合値を表示します。結合時は元の状態の照合値を使い、信頼できる出力ディレクトリを再生順に1〜64個渡します。保存音声を含む場合は --archive と別に保管したプロジェクトの照合値が必須です。結合後の全声部を承認済み区間のPCMと直接比較します。終了コード0を確認し、voices.json、番号付きPCM、join.json を読みます。標準出力は join.json のSHA-256です。各区間の記録には元の記録の照合値、要求番号、区間、声部順の生成方法が入ります。結合時に新しい合成状態は作りません。

`joinTransportReceipts` · 同じ保存状態で受理した連続区間、または信頼できるCLI出力を、保存時の声部順で渡します。状態のバイト列と別に保管した照合値が必要です。保存音声を含む場合は承認済みのOSTFPの照合値も渡します。記録内の照合値だけでファイルの出所は証明できません。DAWの要求範囲を過不足なく覆い、重なる補間サンプルは値の一致を確認して1回だけ使います。区間の欠落、声部順や歌手の変更、保存音声とローカル合成の切り替わりがある場合は結合全体を拒否します。出力は48 kHzのPCMです。例ではテンポ変更点で分けた2区間を結合し、各声部とも元の72000フレームと一致しました。

`receipt.transport` · selectTransport(rateHz, first, count) は DAW の要求区間を receipt.transport に保持します。--stored-seek と --hybrid-seek も --with-receipt の指定時に同じ情報を返します。通常の select や区間指定のない再生ではこの任意項目を省きます。最上位の値は従来どおり48 kHzのPCMを表します。再生には要求区間を使い、隣り合う区間で補間用のサンプルを二重に再生しないでください。withTransportInterval(receipt, rateHz, first, count) は記録のコピーを返し、PCMの位置や長さが合わなければ拒否します。独立した有理数計算で2280区間と不一致6840件を確認しました。

`--with-receipt · OSTFP` · 再生コマンドにも --with-receipt を指定できます。ワーカーのオプションと登録音源の照合値は元の合成時と揃えます。保存音声だけを再生した場合、ticket は null で、requestId は各声部の保存時の合成を識別します。併用時は受理したワーカーの番号と声部別の mode を返します。保存音声を使用した場合の storedProjectSha256 は承認済みの OSTFP の照合値です。再生では新しい状態を書かないため writtenStateSha256 は null です。DAW の指定レートにかかわらず、記録する区間は補間に必要なサンプルを含む48 kHzの出力PCMに対応します。

`offline-cast-receipt/1` · 受け取りコマンドの前に --with-receipt を付けると、最後に UTF-8 の receipt.json を出力します。終了コード0を確認してから読みます。この参照例は下記 dispatchWithReceipt の項目に format と writtenStateSha256 を加えます。voices[i] は voices.json 順の i.pcm に対応します。スコアと状態の照合値をホストが別に保管した値と比較し、各PCMはファイル全体で照合してください。この記録だけで音声の使用を承認することはできません。指定しない場合のファイル構成と標準出力は従来どおりです。この3経路はローカル合成用です。

`dispatchWithReceipt` · 再生する音声に歌手と生成方法を表示するときは dispatch と同じ引数で dispatchWithReceipt を呼びます。全声部の検査後、PCMと独立した記録を一緒に返します。ticket は再送を含め実際に受理した要求番号です。開始位置と長さは48 kHzの絶対フレーム基準、声部順は保存状態に従います。packetSha256 はヘッダーを含む OSTFPCM1 全体の照合値です。保存音声を使わなければ storedProjectSha256 は null です。mode はワーカー申告の full（全合成）、partial（部分合成）、reused（合成済み音声の再利用）、stored（保存音声）です。受信側は許可された経路との整合性を確認します。エンジン内部の計算自体は観測できません。未選択・取消時は null、不正な応答は例外です。

`candidate.archive` · ワーカーが稼働中でも、通常合成から保存音声へ切り替える場合は hello、exchange、archive を一緒に渡せます。音源消失前の接続情報も使えますが、承認したプロジェクトと対象音源が登録済みであることが条件です。切り替えごとに区間を選択し、新しい番号を使います。診断だけでは保存音声の使用を許可しません。同一プロセスで正しい音源を戻すと、以前に合成した区間が再利用されました。内容の異なるファイルは拒否され、次の通常要求にも保存音声の使用許可は残りませんでした。再消失後に明示的に許可すると保存音声に戻りました。

`dispatch(ticket, timeoutMs, localCandidate)` · 保存音声を使った復旧後は、全音源が揃ったワーカーを dispatch の第3引数に指定できます。承認済みの保存範囲内を選び、両接続で使用した番号より大きいチケットを使います。候補には保存音声の利用許可を渡しません。全声部のPCMがヘッダーを含めて一致したときだけ、以後の送信先を通常合成に切り替えます。音源不足やPCM不一致なら例外、位置変更で取り消された場合は null です。失敗時は元の接続が残るので、区間を選び直し新しい番号で送信します。切り替え成功後に音源が再び失われた場合は、改めて復旧操作が必要です。

`recover · archive` · 登録音源が不足した場合、ホストは復旧先とともに archive を明示できます。再生前に OSTFP を開きます。matchesStoredCast(handle, pin, approved) は元のハンドル、保存状態とプロジェクトの照合値がすべて一致したときだけ true を返します。復旧先にも同じプロジェクトと音源の登録が必要です。歌手の不一致、未承認、ハンドルのコピー、保存範囲外の指定は拒否します。保存音声と再合成音声の両方が承認済み区間のPCMと一致することを確認します。/5 の試験では最初の通信終了を模擬し、子音移動とピッチ変更の区間を実ワーカーで処理しました。

`inspect(hello) → {local, voices, canCheckArchive}` · 復旧関数の第2引数 inspect は、合成を送信せずに元の検査済み状態と候補の接続情報を照合します。音源が利用できない場合は inspect(hello).local が false になり、voices で声部別の理由を確認できます。合成設定の不一致や機能不足は例外です。送信直前にも再検査します。/5 の試験は下声部に外部音源を使い、主声部の子音を移動しました。音源、ピッチ一括編集、音素編集、言語別の発音設定を1つずつ除いた接続情報4例を候補から外しました。再送とその後の2回のシークは、元の72000フレームの対応区間と一致しました。

`recover({ticket, start, frames}, inspect)` · connect の第6引数に復旧関数を指定すると、ホストがプロセス終了を確認し、exchange が error.code を OSTF_WORKER_EXIT として失敗した場合に限り1回再送します。ホストは代替先の接続情報、送信関数、失敗した番号と代替先で使用済みの全番号を上回る安全な整数チケットを返します。元のスコア、合成設定、歌手、対応機能を再照合し、同じ区間を再構築します。以後のシークも代替先を使います。待機上限は初回送信・復旧・再送の合計に適用されます。位置変更や取消後に届いた復旧結果は破棄します。ワーカーが返した診断を理由に再送することはありません。遅れて準備できた代替先を含め、プロセスの後始末はホストが担当します。

`createReviewedSeekPlayer` · 制御スレッドで再生先ごとに1つ作ります。connect には検査済みの状態とスコアのバイト列、状態の照合値、接続情報、送信した要求に対する解析済み応答を Promise で返す関数を渡します。接続に失敗しても以前の接続は無効です。歌手などの不一致は error.report.voices で確認できます。select は48 kHzの絶対位置と長さを使います。再接続時もワーカーごとにチケットを増やします。dispatch は検査済みの全声部を返し、未選択または取消済みなら null、現在の処理が失敗した場合は Promise を拒否します。cancel は結果を破棄し、close は再接続も無効にします。プロセスの終了はホストが管理します。dispatch(ticket, timeoutMs) の第2引数は省略可能で、非同期の応答待ちを1〜2147483647ミリ秒に制限します。時間切れは例外、取消時は応答を待たず null になります。どちらも合成計算は停止しません。遅延応答は送信元の接続とチケットに対応付けてください。実ワーカー2つで同じ番号1を使い、Aの応答をホストでBの完了まで保留しました。変更されたのは下声部だけです。

`createReviewedSeekController` · 検査済みのテイクごとに制御スレッドで作成し、保存状態・スコア・接続時の情報をコピーします。select は入力が不正でも前の要求を無効にします。dispatch は最後の要求だけを返し、未送信の位置がなければ null です。同じワーカー内で単調増加する正のチケットを使い、送信元のコントローラーに応答を戻します。accept は検査済みの全声部を1回だけ返します。遅延・重複・取消済みなら null、不正・未来のチケットなら例外です。最新の応答が不正な場合もチケットを消費して例外を返します。cancel は受信を取り消し、ワーカーの計算は続きます。スコア・歌手・ワーカーの変更前は close を呼びます。実際の応答5件の到着順を試験側で入れ替え、送信前の位置変更1000回も確認しました。

`--prepare-seek / --accept-seek` · ローカルで検査済みの状態（/4・/5）から、新しいチケットで要求JSONを1行送ります。受け取り時は同じ引数、送信した行、応答を使います。START は48 kHzの絶対フレーム、FRAMES は1〜288万（全声部合計1152万まで）です。元の区間では保存済みPCMの照合値も確認します。別区間は同じ歌手・設定・編集時刻を検査して新たに合成するため、事前のPCM照合値はありません。新しい state.json と標準出力のSHA-256を別々に保管してください。1状態から5回シークし、独立に合成した2声と一致しました。音源がない場合は別途アーカイブ再生を使います。

`check_pair` · 2声の試験では mixed.ostf の一時コピーで下声部にも /s/ を加えました。2声同時に編集した区間 [99000, 105000) は声部ごとの個別合成と一致しました。編集順を逆にした [100500, 103500) も同じ区間の切り出しと一致しました。受信側は境界の直前のサンプルが区間内なら左の音素を、境界のサンプルが区間内なら右の音素を必須とします。音素欠落4例は出力前に拒否しました。2件目の元時刻が古い場合、部分的な検査結果は返らず、同じワーカーでの再検査は新規ワーカーと一致しました。 各区間の保存状態と別に保管したダイジェストを使って新規ワーカーで復元し、両声部のOSTFPCM1がヘッダーを含めて一致しました。

`offline-boundary-selection/1` · 初回合成の各操作に `--event-plan selection.json` を渡します。照会結果の sourceSha256 を使い、1〜256件の移動ごとに元の位置 fromFrame、要求位置 targetFrame、選択した候補 choice（exact・earlier・later）と表示された位置 toFrame を記録します。従来の pitchEdit も併用できます。ホストは各候補を再計算し、選択と一致するティックが一意の場合に singing-region-events/1 を送ります。候補の欠落・重複・不一致があれば一括処理を中止します。スコアのバイト列が変わったら再照会し、選択を確認し直してください。従来の編集案も引き続き使えます。

`--boundary-options` · 音素境界をドラッグする前に、1 MiB以下のスコアと曲内の絶対フレーム番号（48 kHzの整数、1〜256件）を渡します。sourceSha256 が現在のスコアのバイト列と一致することを確認してください。results は入力順で、指定位置 exact と、その前後で最も近い別の位置 earlier・later を返します。各位置には frame、指定位置からの符号付き差 deltaFrames、両端を含む firstTick〜lastTick が入り、候補がなければ null です。小数テンポの試験ではPPQ 960000の84811フレームに2789993〜2790019ティックが重なります（ambiguous）。不正な入力があれば一括照会全体が失敗します。照会でスコアは変わりません。unique の位置だけを編集前の事前検査に渡し、音素の順序などを別途確認します。 小数テンポの試験ではPPQ 960で84812を照会し、ホストが前後の84811と84847を別々の編集案の toFrame に指定しました。それぞれ事前検査後に54000フレームを合成し、主声部のPCMだけが変わりました。

初回合成と候補比較では、移動先の音素境界に対応するティックが1つだけ必要です。該当するティックがない場合や複数ある場合、ホストは送信前に拒否します。ピッチ点はスコア上のティックを直接指定します。候補が1人でも返されたピッチ点のフレームをスコアと照合します。Windows x64のNode・CPythonで2候補を試験しました。音程のみ編集した2声は両PPQで一致し、PPQ 960で主旋律の音素境界を移すと主旋律だけが変化しました。

--event-plan を使った比較では各候補の timing.moves と、音程編集時の timing.pitchEdit を返します。表記を解決できない場合は timing が null になることがあります。ホストは音素境界とピッチ点のフレームをスコアから計算し、候補間でも適用結果を照合します。不一致なら一括で拒否します。共通の時刻計算は0ティックから始まる昇順のテンポ指定1～256件（at と bpm のみ）、1～1000 BPM、PPQ 1～960000に対応します。絶対フレームを最も近い整数に丸め、ちょうど半分は偶数側に丸めます。Windowsで選択した2声が個別合成と一致し、編集内容が一致しない5条件を拒否しました。

BASE に --singer-policies を含め、1声部について異なる音源名を2～32件指定します。PREFLIGHT_TICKET から連番を確保し、UTF-8のJSON行を順番に送ります。要求と応答は初期応答を除いて各32 MiBまで保存できます。不足や不一致があれば部分結果は返しません。results は ticket、route、全声部の合成可否 supported、声部別の checks を返します。ホストが対応可能な候補を選び、SELECTION と PREFLIGHT_TICKET をその候補に合わせ、該当する要求と応答の各1行を REVIEW として --first-render と --first-accept に渡します。合成チケットは比較に使った最大値より大きくします。Windowsの例では extended を選び、チケット24で2声の一致を確認しました。自動で別の歌手には変更しません。

歌手を切り替える場合は、確認済みの対応表を配列にした --singer-policies を使えます。--language-policies との併用はできません。歌手・モデル・音源の識別情報が完全一致する項目を各声部につき1件選びます。複数の声部が同じ項目を使えます。要求と保存状態に入るのは選択した項目だけです。切り替えごとに事前確認し、新しい歌唱を受け取るまで前のテイクを保持してください。表のA・Bは同じ歌手に対する2通りのホスト申告です。下声で使うスペイン語の音素は /i/ だけです。切り替えが拒否された後も前の2声を再合成できました。

初回合成の4コマンドに任意で --language-policies POLICIES.json を指定できます。全声部について、歌手・モデル・音源に対応する言語タグと対応するIPA音素の一覧をホストが宣言します。タグは完全一致で照合します。ipa-by-language/1 に対応するワーカーを使い、歌手変更後は対応表を再確認してください。省略時は言語対応が未申告です。--first-check では言語別の対応判定 languageStatus とエンジンの音素対応判定 phonemeStatus を分けます。1声部でも未対応なら全声部の合成を止めます。5言語の試験対象は入力済み音素とホストの対応表です。自動発音と聴感は未検証です。

初回の歌唱を編集する場合は、ワーカーで --event-plan を有効にし、ホスト側の4コマンドすべてに同じ --event-plan PLAN.json を渡します。sourceSha256 は実際に使うスコアのバイト列から計算してください。at は既存のピッチ点を示すクリップ内のティック位置、音素境界は48 kHzの絶対フレームです。--first-check で moves と pitchEdit の適用結果を確認できます。入力変更後は再度確認します。合成結果の境界ティックが確認時と異なる場合は拒否します。Windowsの例でスコアを変更せず、指定した声部だけのPCM変化と再合成の一致を確認しました。

初回合成では BASE・REVIEW・WINDOW を上記の引数列に展開します。選択ファイルに声部IDとワーカーの初期応答にある音源名を出力順で並べます。ホストが入力を保持し、--first-preflight と --first-render の出力各1行をUTF-8で送り、要求と応答をそれぞれ残します。--first-check の supported が false なら checks で声部別の診断を確認し、合成を止めます。チケットは正の安全な整数で単調増加、時間は48 kHzの絶対フレームです。--first-accept が正常終了すると voices.json、番号付きのOSTFPCM1、state.json を取得できます。表示された状態ファイルのSHA-256は再合成用に別途保管します。容量制限は再合成と共通です。Windows x64のNode・CPythonで保存音声なしの2声を試験し、下声の歌手変更後も主旋律は一致しました。市販DAWと聴感は未検証です。

確認済みテイクのオフライン再合成用です。ホストは信頼済みの状態ファイルの照合値、最新の初期応答、重複しない正の安全な整数のチケットを管理し、UTF-8の要求1行をそのまま送信します。受信時もチケットが現行か確認し、エンジン変更時は初期応答を更新してください。受信側は要求を再構成して応答を検証し、新規フォルダーに声部別OSTFPCM1を書きます。スコア・状態・初期応答は各1 MiB、要求4 MiB、応答32 MiBまでです。終了コード0のときだけ使用します。Windows x64のNodeとCPythonで3声が完全一致し、開始位置の変更、古いチケット、PCM改変、配役の消失、音源の版違いを拒否しました。音が変わる新しい歌唱には改めて確認が必要です。

DAWが取得済みの offline-cast-worker/1 初期応答は --greeting で渡せます。1 MiB以下のJSONオブジェクトを1個読み込み、ワーカーを起動しません。source=snapshot は取得時点の情報なので、合成前に更新してください。source=worker は今回の初期応答です。checked が false の場合、ready はありません。code で起動不可 worker-unavailable、異常終了 worker-exit、30秒の制限 worker-timeout、読取・照合エラーを区別します。binding-mismatch の fields と versions の singer・model・voicebank から、異なる版の required（必要）と offered（提示）を確認できます。Windowsで声フォントは実ファイルの版変更、モデルは模擬データで検証しました。モデル音声とタイムアウトは未検証です。

--inspect は音声処理スレッドの外で実行し、終了コードが0でもJSONの各項目を確認します。playback.verified は承認済みOSTFPと保存PCMの照合結果です。--worker を省くとPythonは不要で、再合成は未確認です。実行ファイルと引数はホストが信頼するローカル設定から渡します。ready は合成を行わず、ワーカーの初期応答とスコア・プロファイル・配役の一致を調べます。検査エラーは error に入り、引数不足や状態ファイルの読取失敗ではJSON出力前に終了する場合があります。別プロセスで外部音源2個の不足時に再合成が拒否され、--stored の3声が元のPCMと一致しました。音源を戻した後の再合成も3声すべて一致しました。

renderWindows には1回の read で扱える範囲を1〜64区間に分け、ホストのフレーム数で各区間の長さを渡します。同じワーカーに要求番号を増やしながら順番に送信します。途中で一部または全部の音源が復旧すると、分割結果を破棄し、全声部の対象範囲をまとめて1回だけ再要求します。別の音源の復旧と同時でも、新たに音源が欠けた場合の再要求には retryOnBankLoss を true にします。両区間で保存音声を使う場合は同じ承認済みOSTFPが必要です。再度の切り替え、編集の更新、時刻やPCMの不一致があれば全体を拒否します。切り替えがなければ再要求はありません。再生に渡す直前にも編集が変わっていないことを確認してください。

任意の初期応答 hybridPreview は起動時に見つからない音源も含め、登録したファイル音源を列挙します。OSTFPの照合値はホストが別途承認した値と比較します。/3〜/5 の prepareSeek は起動時に全音源がそろっていても、要求ごとに音源の有無を確認し、欠けた声部を保存音声に切り替えられます。内容が違うファイル、未登録の音源、内蔵歌手の代替指定は拒否します。従来の初期応答では起動時の判定を維持します。Windows x64の /5 試験は同一ワーカーへのオフライン要求の間に音源を変更しました。連続再生中の無音や音切れは未検証です。

/3〜/5 の prepareSeek には元スコアのバイト列、現在のワーカーの初期応答、単調増加する要求番号を渡します。登録済みでハッシュが一致する音源が見つからない場合に、その声部の保存音声を使います。--reuse-hybrid で同じワーカーを維持すると変更のない声部を再利用できます。accept は声部の識別情報、時刻、指定区間の音声を照合します。/5 の試験では44.1・48・96 kHzで巻き戻しと最終フレームを含む7回の移動を行い、全体再合成と両声部が一致しました。CLIは呼び出しごとにワーカーを起動します。

制御スレッドで openStoredCast を呼び、承認済みOSTFP、保存状態、試聴音声のハッシュを照合します。編集や差し替えの後は開き直します。read には44100・48000・96000 Hzのホスト上の絶対フレーム位置と長さを指定します。毎回、保存時の声部順で48 kHzの新しいバッファを返します。補間に必要な末尾サンプルまで [firstFrame, endFrame) に収めてください。短い声部の末尾はミックス内で無音にします。範囲外、元音声288万フレーム超、全声部合計1152万フレーム超は拒否します。Windows x64のCLAP参照ホストで3レートとも区間再生と全体再生が一致しました。

試聴を確認したピッチ編集は、指定値と時刻の応答を /5 で保存します。ピッチ編集がなければ従来の /4 です。ホストは元スコアと信頼できる状態ハッシュを別途保持します。復元には同じ編集機能、歌手の割り当て、事前確認結果が必要です。時刻やPCMが変われば拒否します。/5 を新しいOSTFPに保存する際は全歌手の音源を用意し、bake_preview.mjs でピッチ時刻を照合します。状態とOSTFPのハッシュは別途承認します。--stored はNodeとビルド済みTypeScriptリーダーで再生できます。登録済み音源が欠けた場合、--on-missing-bank は両声部の保存音声を使います。--hybrid-preview は手元の音源で再合成した声部を保存音声と照合します。3経路とも48 kHzで各声部5000フレームが一致しました。別のNodeホストで元スコアを変更せず、2声部各39000フレームが一致しました。

1点編集は /1 を継続利用できます。--pin-profile --event-plan で /2 を確認したら、同じスコアのハッシュに対し、声部をまたいで既存の1〜64点を試聴できます。時刻はクリップ内のtick、音程は±2400セント以内の有限値です。変更前の値の不一致、重複、テンポ境界にだけ生じる補間点があれば全件を拒否します。scoreEditRequest と save_cast_events.py で新規の単体 .ostf に保存し、reopenScorePreflight で再確認します。再合成は両声部とも各39000フレームが試聴と一致しました。OSTFPの直接編集は対象外です。

試聴したピッチを確定するには scoreEditRequest と save_cast_events.py で新しい単体スコアを作ります。moves が空ならピッチ点だけを変更します。音素境界も動かす場合は両方の検査に通ってから、対象の値と音素の開始位置・長さだけを書き換えます。既存ファイルは上書きしません。再読込時はホストの言語別対応表を引き継ぎ、変更を二重に適用せずに再検査します。Windows x64で2声各231480フレームが一致し、別の例でX-SAMPA表記と未知の小数値のバイト列を保持しました。OSTFP内の直接編集は対象外です。

ローカル試聴では、クリップ内のティックで指定した既存のピッチ点を1つ変更できます。変更前後とも±2400セント以内の有限値を使い、変更前の値と元のスコアの照合値を一致させます。音素境界の調整も併用できます。曲の先頭からのフレーム位置、ティック、補間方式が返り、受け側で事前検査結果と照合します。ピッチ編集の復元には /5 を使います。Windows x64で主旋律を再合成し、下声を再利用しました。CLAP出力は直接編集したスコアの合成結果と一致しました。表の基本周波数は57000フレーム付近の40ミリ秒から正規化自己相関で推定した値です。比較WAVは固定ゲイン、両端10ミリ秒のフェード、間隔350ミリ秒です。聴感は未評価です。

検査済みの配役と言語別IPA対応表、音素時刻の調整をまとめて再開するには /4 を使います。最大1 MiBのJSON原本と照合値を別々に保持します。再合成には元のスコア、音源、同じ合成設定と --pin-profile --preflight が必要です。保存時にイベント情報を要求した場合は時刻変更がなくても --event-plan を付けます。合成前に再照合し、返された境界時刻、合成要求ID、PCMの照合値をホスト側で確認します。対応表を変更した場合は再検査します。/4 の書き出しには bake_preview.mjs を使います。合成前に対応表とエンジンの検査結果を再照合します。元のスコアと対応表を含む作業状態全体が入るため、内容を確認してからOSTFPの照合値を別途承認します。--stored はPython・音源なしで再生でき、--on-missing-bank は起動時に登録済み音源が欠けていると全声部を復元します。/4 で --hybrid-preview を選ぶと登録済み音源の欠けた声部だけを保存音声から復元します。approvedPreview には承認済みOSTFPの照合値を渡します。使用可能な声部は現在のエンジンの対応情報、不足した声部は承認済みの対応情報を使い、再合成やキャッシュ再利用の前に言語別対応表と検査結果を再照合します。再合成した声部は全長で保存音声と比較します。ホストは作業状態、声部ごとの取得元、要求した音素時刻、両声部のPCM照合値を検査します。PCMが同じでもイベント情報の指定が違う保存音声は拒否します。表の容量はWindows x64での一例です。

`await recovery.cancel()` · この復元で起動中の処理に中止を通知し、終了処理を待ちます。open(args, signal) から中止通知を起動処理に渡します。新しい登録が検証を通ったときや再起動時にも前の処理を中止します。hub.close() は全復元の終了処理を待ちます。遅れて届いたワーカーは閉じます。起動待ちは期限までです。待機中の終了処理の失敗は AggregateError で通知します。接続済みワーカーはホストが管理します。

`await recovery.launch(open, timeoutMs = 180000)` · 非同期の起動待ちに1～2147483647ミリ秒を指定できます。期限を超えると OSTF_BANK_STARTUP_TIMEOUT を返して中止を通知し、再試行できます。子プロセスは起動側で停止してください。error.cleanup で closed、rejected、close-failed を別途確認できます。起動処理が応答しない場合、この通知は完了しません。同期処理による停止、合成、終了処理は対象外です。

`await recovery.launch(open)` · ready になったら、open(args, signal) で hello、exchange、close を備えた新規ワーカーを返します。起動時に音源が消えていた場合はワーカーを閉じ、missing モードで remaining を返します。確認済みの保存音声を維持し、不足分だけを再指定します。情報が一致しない場合や起動中に指定が変わった場合もワーカーを閉じて拒否します。connected になったワーカーの終了はホストが管理します。

`recovery.stage(locations) → {args, remaining, ready}` · ハッシュとパスの組を1件以上渡します。毎回、以前の選択も含めて全ファイルを再確認し、失敗時は直前の選択を保ちます。args は確認済みの登録引数全体です。remaining に不足音源がある間は確認済みの OSTFP 音声を使い、ready が true になってから再接続します。

`hub.bankRecovery(nextHello, stateBytes, statePin, scoreBytes)` · banks は不足音源を SHA-256 ごとにまとめます。uses で声部、接続先、歌手を確認できます。オーディオスレッドの外で registrations(locations) にハッシュごとに1つの絶対パスを渡します。ホスト指定のローカル音源（フォルマント形式、最大16384バイト）を照合し、不足している接続先だけの --bank 引数を返します。再接続や終了でこの復元計画は無効になります。

`await hub.fallback(nextHello, stateBytes, statePin, scoreBytes, archive?)` · 通信障害後、保存時のハッシュと一致する音源の欠落だけを扱います。起動情報にほかの変更があれば拒否します。archive を省くと missing モードで声部、接続先、歌手、音源の情報を返します。検証済みのハンドルとプロジェクトのハッシュを渡すと stored モードで保存区間の全声部を返します。未確定の変更は含みません。再接続や終了で isCurrent() は無効になります。選択中のテイクかどうかは別途確認してください。

`await hub.reconnect(nextHello, nextExchange)` · 通信障害の後、新しいワーカーの起動情報と新しい通信関数を渡します。起動情報は全項目が以前と一致する必要があります。失敗した要求の処理が終わるのを待ち、開いている編集画面と要求番号の続きから再開します。自動再送はありません。現在の選択を明示的に送ってください。起動情報が変わった場合は新しい接続を作り、再確認します。新旧プロセスの管理はホストが行います。事前確認中と合成応答前の両方で切断を試験しました。

`openRecoveringReceiver(python, routes)` · メモリ内だけで動くオフライン受信例です。機器への出力や永続保存には再送を使えません。publish(queue, rateHz, first, count) を順番に呼びます。転送中または確定中に切断したら終了を待ち、区間が有効な場合だけ同じパケットを再送します。再送は両段階を通じて最大1回です。受領確認が取れなければ、無効化されない限りキューの先頭は残ります。active.planes で各声部を照合し、再送時は recovered が true になります。シークや終了で復旧を中止します。失敗時は先頭を消費済みの可能性があるため、開き直して再度シークしてください。

`openReceiver(python, routes)` · 再生系ごとに常駐プロセスを1つ使い、指示を順番に送ります。stage 成功時にキューの先頭を消費します。commit は全声部をまとめて切り替え、discard は候補だけを破棄します。どちらも候補専用の使い切りチケットが必要です。current は確定した各声部の PCM ハッシュを指定順に返します。シークや再接続時は再開前に clear で両方を消してください。確定中のシークでは消去まで一時的に旧データが残り得ます。デバイス出力はありません。10秒でタイムアウトしたらプロセスを開き直し、再度シークします。

`queue.deliver(rateHz, first, count, prepare)` · オフライン例です。prepare(packet) は voices 順に声部単位で音声を仮置きし、改行を含む全バイトから {id, sha256}（小文字の16進数）を返します。受領時は再生しません。同じキュー位置での並行転送は不可です。失敗時は先頭を再送できます。シーク、終了、再接続後の応答は無効です。ホストが期限を設け、有効な ID だけを採用し、残りは破棄します。Python 検証例は引数に声部 ID を順番に取り、標準入力を検査して受領結果を出力し、音声は保持しません。

`result.createQueue()` · 保存音声の代替再生では再生系ごとに制御スレッドで作成します。seek(rateHz, first[, loopStart, loopEnd]) は検証成功時に同じ位置でも先読みを破棄します。enqueue(count) は nextFrame を返します。待機上限は64ブロック、全声部合計11520000サンプルです。take(rateHz, first, count) は空または先頭と不一致なら消費せず例外を返します。シーク、close()、再接続で取得済みブロックも無効になるため、転送直前に block.isCurrent() を確認してください。転送済みの音声はホスト側で破棄します。

`result.readLoop(rateHz, first, count, loopStart, loopEnd)` · 44100、48000、96000 Hz の再生フレームで指定し、[loopStart, loopEnd) 内から開始します。補間に使う隣接サンプルを含む全区間が必要です。次の読み出しには nextFrame を使います。wraps は終端ちょうどでの折り返しも数えます。pcmF32LE は声部ごとに count サンプルです。1回につき最大2880000フレーム、全声部合計11520000出力サンプルで、元音声の制限も適用されます。クロスフェードは行わないため境界でクリック音が出る可能性があります。

`result.readTransport(rateHz, first, count)` · 44100、48000、96000 Hz の再生位置を絶対フレームで指定します。pcmF32LE は声部ID別に count 個のモノラル float32 サンプルを返す Map です。source には補間に必要な隣接サンプルを含む48 kHzの start、frames、OSTFPCM1 パケットが入ります。保存範囲は48 kHzの [firstFrame, endFrame) です。範囲外と無効化後の読み出しは拒否します。使用直前に block.isCurrent() を確認してください。メモリ確保と線形補間は制御スレッドで行います。

`editor.runWithFallback(take, order, change, archive, held?)` · 設定した合成期限を超えた画面だけが stored を受け取れます。検証済みの OSTFP ハンドルは直前の確認済み状態と承認したプロジェクトに一致する必要があります。保存時の歌手構成には未確定の変更を含めません。事前確認の失敗、待機中の要求、承認情報の不一致はエラーになります。再接続・中止・終了で保存再生は無効になります。再合成には変更を改めて送信してください。

`createSharedSingerWorker(hello, exchangeOne, lastTicket = 0, limits?)` · 1つのワーカーの通信をこのオブジェクトに集約し、最後に使った要求番号（初期値0）を渡します。各画面は editor() で作り、run(take, order, change, held?)、cancel()、close() を使います。中止した未送信の要求は飛ばし、送信済みなら応答を読み捨ててから次を送ります。通信障害や番号の不一致があれば再接続してください。await hub.close() は処理中の通信完了を待ちます。任意の limits には両方の時間を1～2147483647ミリ秒の整数で指定します。送信時から計測し、期限を超えると exchangeOne(job, signal) に中止を通知します。OSTF_SINGER_TIMEOUT は phase、ticket、timeoutMs を返します。送信元の画面が中止済みでも、待機中の要求は再送せず失敗します。ホストがプロセスを終了し、再接続してください。省略時は従来の1引数呼び出しで、期限はホストが管理します。同期処理による停止は中断できません。

`session.run(take, voiceOrder, hello, change, nextTicket, exchange, held?)` · 編集画面ごとに同じセッションを使います。新しい指定がホスト側の検証を通ると、前の事前確認・合成・全量再取得に中止を通知します。要求番号は単調増加とし、番号別に応答を振り分けるか、別のワーカーを使います。通信関数が AbortSignal を無視しても遅延応答は破棄します。反映直前に isCurrent() を確認してください。cancel() は選択を無効にします。ワーカーの終了はホストが管理します。

`trial.render(report, nextTicket, exchange, held?)` · 新しい要求番号を発行する関数と通信関数を渡します。送信後に参照先が消えた場合だけ、同じ編集内容と新しい番号で全声部を1回再取得します。内容の変化、参照の不一致、通信エラーは失敗として返します。次の切替用に戻り値の packets を保持してください。held と packets は同じ Map です。

`trial.prepare(report, renderTicket, held?)` · --state-reuse で ostfpcm1-sha256/1 が使えるとき、任意の Map から変更対象外の声部だけを再利用します。参照元のパケットは受け入れと保存が終わるまで保持してください。機能や該当データがなければ全量を要求します。送信後に参照元が消失・変化した場合は受け入れず、新しい要求番号で held を省いて再試行します。2声・90000フレームで再シリアライズした応答JSONは487549バイトから247591バイトになりました。合成時間は未計測です。

`prepareSingerAudition(take, voiceOrder, hello, ticket, change)` · 下記と同じ change を渡します。prepare(report, renderTicket) は元の区間を使い、ピッチや音素境界の時刻が変わると拒否します。accept(reply) は変更対象外の全声部がバイト単位で一致した場合にだけ声部別パケットの Map を返します。同じ入力で同じ音声を再現できるオフライン音源向けです。失敗時は元のテイクを残します。

`prepareSingerPreflight(take, voiceOrder, hello, ticket, change)` · 確認済みのローカル合成結果 {request, reply, held?} に、現在の選択、新しい接続先と歌手・音源の識別情報、その歌手の言語別対応表を渡します。戻り値はスコア全体の事前確認要求です。古い要求番号、接続先の変更、対応表の不一致は例外になります。新しい結果を受け入れるまで元の合成結果を残してください。2声の例では英語の A とスペイン語の s の境界を103500フレームに移し、主声部だけを切り替えます。

任意の languagePolicies は、ホストが声部ごとに指定する言語別のIPA対応表です。--preflight --pin-profile を指定し、全声部の歌手・音源情報を一致させます。言語タグと音素は完全一致で照合します。未申告は not-declared、言語を一意に決められない場合は unresolved-language です。検査対象は入力した音素だけです。prepareReviewedCast に同じ表を渡し、変更・削除後は再検査します。/1〜/3 の作業状態には対応表を保持できないため、表付きの保存は拒否します。試験の5言語タグは、各言語での歌唱能力や聴感品質を保証しません。

--pin-profile と --preflight を併用すると、対応可能な場合に castReview が返ります。候補の要求と一緒に保持し、区間ごとに新しいチケットを使って2つの照合値をそのまま送ります。ワーカーは配役、スコアの照合値、合成設定、音素境界を確認し、合成前にエンジンとのやり取りから照合値を再計算します。受け側は返された値も照合します。編集後は再検査してください。署名や保存音声の代替承認には使えません。Windows x64で両声部の重複4000フレームが一致し、エンジン情報を変えた試験ではキャッシュ再利用前に停止しました。

歌手を切り替える前に --preflight の対応を確認し、候補の配役とスコア全体を送ります。start、frames、音声キャッシュ参照は指定しません。任意の音素境界調整には --event-plan が必要です。表記の変換に失敗すると時刻の検査前に止まり、未検査の声部は unchecked になります。音源不足時は保存音声に切り替えずエラーを返します。Windows x64 のPythonでIPAの配役2通りを調べ、能力照会3回、合成0回を計測しました。Nodeでは表のX-SAMPAの例と、候補却下後の5000フレームの2声が新規ワーカーと一致することを確認しました。入力済みの音素が対象です。言語全体への対応、音質、次の合成の成功は保証しません。

スコアに書き込む前の音素時刻を再試聴するには、/3 の作業状態と信頼できる照合値を別々に保存します。隣接音素の境界、対応するティック、合成要求ID、PCMの照合値を保持します。再合成には元のスコア、同じ音源と合成設定、--event-plan が必要です。音源なしで再生するには、音源のある環境で bake_preview.mjs を実行します。ティックを再計算し、試聴音声との一致を読み戻して確認した後に新規作成します。元のスコアと作業状態全体を含むので、内容を確認してから出力された照合値を別途承認します。受け側は --stored で両方の照合値、合成要求ID、PCMを確認し、Pythonなしで再生できます。/3 では起動時に登録済みの音源が欠けると、--on-missing-bank は全声部を保存音声から復元し、--hybrid-preview は不足した声部だけを保存音声に切り替えます。混合時は --pin-profile --event-plan --hybrid --fallback を指定したワーカーと接続し、restoreCastState の approvedPreview に承認済みOSTFPのSHA-256を渡します。previewSha256 の応答で試聴状態と音素時刻の対応を照合します。X-SAMPAの例で下声の音源が欠けたときと復旧後に2声のPCMが一致しました。/1 と /2 は変更ありません。IPAとX-SAMPAのM・sを用いた例で再起動後も2声が一致しました。

表の試験を再現するには --profiled-state の後に host.exe と voice.clap のあるディレクトリを指定します。Windows x64 のCLAP参照ホストで、設定付きの混合2声を途中から再生し、音源復旧後の再欠落でも確認しました。全体からの再生と切り出し再生はブロック長1・257・512ですべて一致しました。表の誤差は線形補間の計算値との差です。補間用の末尾1サンプルは再生時間に加えません。復旧した音声と下声の歌手を替えた比較音声を使い、別途2スレッドで切り替え成功・遅延・取消を検証しました。合成はオフラインです。

bake_cast.py にワーカーと同じ設定を渡します。ファイルごとに --bank を指定し、--smooth-pickup-s と --anchor-pickup-s は併用できません。新規のOSTFPを確認してから出力されたSHA-256を承認します。assets/edits.json は renderProfile のみを含む、キー順に並べた空白なしのUTF-8 JSONです。第2版の状態と照合します。従来の {} は既定設定に限ります。--pin-profile と --fallback の併用時は設定付きの同じ音源構成のOSTFPを使い、欠けた音源も照合値付きで登録します。--hybrid では不足した声部だけ保存音声を使い、再合成した各声部を全長にわたって承認済みPCMと照合してから区間を返します。--reuse-hybrid は照合済みの合成結果を次の区間でも使います。上図は途中移動、音源復旧、再欠落の順です。区間外の1バイトの差もキャッシュ保存前に拒否しました。Windows x64・48 kHzの2声で231480フレームと途中5001フレームが一致しました。発音の聴感は未評価です。

--pin-profileでは、登録した音源ファイルがない場合にmissingBankPinsで別名と指定済みSHA-256を通知します。パスは送りません。inspectCastStateは状態、スコア、合成設定を照合してから声部ごとに判定します。localは接続時の一致を示し、合成の成功までは保証しません。--on-missing-bankを指定すると診断を標準エラーに出し、再合成を優先します。第2〜4版の状態で指定済みの音源だけが欠け、照合値が一致した場合に限り、確認済みOSTFPを検査して全声部を保存音声で復元します。合成失敗、版違い、ハッシュ不一致、未登録時は自動切り替えしません。

ホスト用の第2版ではcastSha256とrequestIdsを追加します。配役JSONは空白も含め原本を使い、状態とOSTFPの確認値を別途保持します。制御スレッドで再合成か保存再生かを明示的に選びます。保存再生には、対象区間を含み、追加編集のない確認済みoffline-castのOSTFPと声部別音声が必要です。ミックスだけの場合や合成IDが異なる場合は拒否します。第1版は引き続き再合成専用です。第2版に移行するには配役原本を付けて確認済みのローカル合成結果を保存し直します。スコアやOSTFPは変更しません。

ホスト側の保存例です。未反映の編集がないローカル合成済みの1区間を保存します。UTF-8のJSON（最大1 MiB）はそのまま保持し、照合用のSHA-256はホスト側で別に管理します。PCM本体や起動コマンドの保存は不要です。再起動時は同じスコアのバイト列、合成設定、音源を用意します。acceptは全声部のパケットが保存時の照合値と一致した場合だけ返します。不一致なら再合成結果を改めて確認します。新規出力フォルダーの番号付きファイルはvoices.json順のヘッダー付きOSTFPCM1です。OSTFスキーマとSDK ABIの変更はありません。

ローカル合成の--pin-profileでは、各要求にrenderProfileを付け、成功応答でも一致を確認します。job.castと対で別途保存し、再接続時は保存値と新しい接続先の提示値を照合してから、保存値を要求に使います。4項目はformat、engineId、engineSha256（continuous.pyのバイト列のSHA-256）、settingsId（先行子音と鼻音接続の設定）です。IDは解釈せず比較します。実行環境や依存ライブラリの版は対象外で、一致だけでは同一波形を保証できません。指定しなければ従来の通信を維持します。

ローカル合成で--smooth-pickup-sを単独指定すると、直前の有声ゲインが0.9を超え、ノート開始位置で終わるIPAの/s/に適用します。振動とノイズの基準をノート開始にそろえ、子音が短いほど直前の声や共鳴、音量の状態を残します。40ミリ秒以上では持ち越しません。従来の80ミリ秒方式と既定動作も選べます。表の4区間は固定ゲインで両端10ミリ秒だけフェードします。60 BPMで1 tick動かしたとき、新方式では子音だけが変わり、続く母音は全サンプル一致しました。聴感は未評価です。

ローカル合成の試験設定--anchor-pickup-sは別のエンジンIDを使います。直前の有声ゲインが0.9を超え、80ミリ秒以上続くIPAの/s/が担当ノートの開始位置で終わる場合、その位置から声帯振動とノイズを再開します。音量追従には80ミリ秒分の減衰を反映します。今回の編集で変化したのは子音を含む区間だけで、下声は不変でした。再読込時も同じ設定を使います。80ミリ秒未満は従来処理のため、しきい値をまたぐ編集では後続音が変わり得ます。聴感は未評価です。

出力先を指定すると、CLAPから取得した主声3本とmeasurements.jsonを保存します。2番目は子音を遅らせ、3番目はその状態から母音も変更しています。表の差分は曲頭から数えた最初の変化から最後の変化の直後までです。子音の編集は後続音にも影響しました。下声は不変です。比較用の2本は[84000,156000)を切り出し、両端10ミリ秒をフェードして350ミリ秒の間隔で並べます。comparison.wavは固定ゲイン、matched.wavは最も小さい抜粋のRMSに合わせて減衰し、量子化後の差を0.001 dB以内に収めます。知覚音量や自然さの評価は別途必要です。

--event-plan で起動し、eventPlan.format を指定するとローカル音源で試聴できます。元の発音を調べるときは moves を省きます。同じ声部で隣り合う2音素の境界を曲頭基準の48 kHzフレームで指定します。元の位置が一致し、移動先が正確にティックに対応する必要があります。試聴ごとに元のスコアのバイト列と対応する配役の照合値を送り、結合する全区間に同じ編集を指定します。ワーカーは編集を保存しません。音源が不足する場合は eventPlan を外して保存歌声の再生を別に要求します。

制御スレッドで隣接音素の境界だけを保存します。元のバイト列のsourceSha256と48 kHzの位置を照合し、変更したstartとdurationだけを置換して単体スコアを新規作成します（各ファイル1 MiBまで）。古い編集、tickに一致しない位置、既存ファイルへの上書きは拒否します。標準出力のresultSha256を保存後のバイト列と照合し、新しいcastをその値に結び直します。再読込時はmovesを外し、保存音声は別途再確認してください。OSTFPは更新しません。

試聴データを保持している間にreopenCastを呼びます。信頼するローカル保存処理の出力と照合し、新旧スコアのハッシュ、全編集、接続先が提示した声部ごとの音源情報を確認します。音源の欠落や版違いがあれば停止します。戻り値は同じ区間を再合成する要求で、古いPCMや差分参照を含みません。次回起動用にjob.castを新スコアと対で保存できます。

unitId で lyricUnits と結び、表示歌詞、発音歌詞、音素表記を参照します。alphabet と symbol は元表記、requestedIPA は合成入力です。手動で替えた母音に対応する言語情報がなければ language は null になります。startFrame と endFrame は絶対位置、offsetFrames と frameCount は返却区間内の位置と長さです。負の noteOffsetFrames は先行発音を表します。scorePitchSegments は区間内のスコア上の目標値（セント）で、歌声の実測音程とは区別します。移動結果は eventPlan.moves の actualFrame と toTick にあります。波形の変化は編集した音素の外にも及びます。

patchRanges を双方で確認した場合、ワーカーは連続して64フレーム以上一致する箇所を長い順に最大63か所省きます。応答が小さくなる場合だけ ranges を付けます。絶対位置の半開区間 [開始, 終了) を2〜64件、間隔を空けて昇順に並べ、両端は差分全体に合わせます。pcm を一度復号し、1フレーム2バイトずつ順に割り当て、省略箇所は確認済みの元音声で補います。展開後の stem-patch/1 とパケット全体を照合してから全声部を返します。ranges がなければ下記の単一区間です。休符とテンポ変更を含む2か所の編集試験で、別プロセスの全体合成と2声とも一致しました。

ローカル合成の編集時は送信前に patchBases を設定します。knownStates に含めた声部のうち、差分を受け取る声部だけに前回の要求IDを指定します。前回の合成結果が一致すれば、最初の差から最後の差までを途中の一致部分も含めて1区間で送ります。位置は曲頭からの絶対フレームで終端は含みません。ヘッダーは生PCM、packetSha256 は復元したOSTFPCM1全体を照合します。声部ごとに state、stateSha256、statePatch のいずれか1つを返します。元音声の欠落・不一致、要求区間が32秒超、差分が全転送以上の大きさの場合は変更声部を全転送します。破損時は声部群全体を採用せず、新しいticketで両指定を省いて再要求します。

--state-reuse を有効にして起動応答を確認した場合のみ knownStates を送ります。声部IDごとに、ヘッダーを含むOSTFPCM1のバイナリ全体のSHA-256を小文字の16進数64桁で指定します。ローカル合成時は一致した声部だけ state の代わりに stateSha256 が返ります。合成キャッシュの判定とは独立です。受信側は保持した音声を再照合してコピーを返します。失敗時は前の声部群を維持し、保持期限が切れたら新しいticketで knownStates を省いて再要求します。保存音声・混合の応答では全声部の音声を転送します。表は改行を除いた応答のバイト数です。合成速度は測っていません。

制御スレッドで隣接する合成区間を48 kHzのまま結合し、その後で再生レートを変換します。個別再生では区間末尾の補間相手がゼロになります。図は分割再生の和と結合再生を、それぞれ全体再生と比較した結果です。2声のPCMが全体合成と一致し、CLAP再生の比較には主旋律を使いました。同じワーカーでスコア、配役、各声部のrequestIdを固定し、ホストが保持した要求と応答をticket昇順で渡します。開始位置は曲頭からの絶対フレーム、長さは区間の合計です。欠落、重複、長さ不足、未承認の保存音声、取得元や識別情報の変更は例外になります。失敗時は元の声部群を維持してください。上限は60秒、全声部で計11,520,000フレームです。

外部ホストが声部ごとに歌手や声フォントを指定します。起動時に信頼済みの音源を --bank で登録し、最初の応答 routes から候補を取得します。スコアに実行コマンドや音源パスを持たせません。保存済みの配役を開く際は識別子・版・ダイジェストを照合してください。

音声処理の外で1セッションにつき1プロセスを使い、上の形式で編集ごとに1行ずつ送受信します。全声部の指定、元のUTF-8バイト列とそのSHA-256、毎回増加するチケットが必要です。48 kHz、曲頭からの開始位置と長さをフレームで指定します。スコア上限1 MiB、要求上限4 MiB。既定では再利用分も含めて全声部の指定区間を返します。古い結果やエラーは採用せず、前の音声を維持します。

表は Windows x64 での実測です。下声の音源変更と主声の歌手変更はそれぞれ変更声部だけを再合成しました。未対応の「ɬ」は voice.lead の s.lead として診断しました。途中9,600フレームは両声とも全体出力の該当部分と一致しました。CLAP参照例は停止中に切り替えました。市販DAW、任意の声フォント形式、実時間合成、聴感品質は未検証です。

## es

Ante BankDigestMismatch se descartan las entradas locales de la ruta según el último reparto guardado en caché. La solicitud fallida puede usar otras voces. La caché híbrida descarta el paquete decodificado y las voces afectadas, incluidas las ausentes. Sin asignación confirmada se vacía por completo. [Recuperación](cast-recall.md#es)

`{"code":"bank-digest-mismatch","voiceId":"voice.lower"}` · Si los bytes del banco leído difieren del SHA-256 registrado se lanza BankDigestMismatch (ValueError). El motor indica las voces guardadas de esa ruta. [acceptOrKeep](clap/group.md#es)

`{"code":"missing-bank","voiceId":"voice.lower"}` · Si al resolver las rutas solo faltan archivos registrados, el error contiene una entrada diagnostics por voz guardada afectada. El saludo inicial puede estar desactualizado. [acceptOrKeep](clap/group.md#es)

`read_join.py` · Use como DIGEST la salida del comando de unión de confianza y repita el intervalo solicitado en fotogramas. El lector Python comprueba el resumen, intervalo, orden de voces y todos los paquetes antes de crear el directorio. Solo si termina con código 0, coloque cada archivo mono en startFrame según playback.json. Contiene frameCount muestras float32 little-endian sin cabecera ni relleno. La interpolación lineal usa el tiempo absoluto a 44100, 48000 o 96000 Hz y divide el PCM por 32768. Ejemplo sin conexión, sin filtro antialias, salida a dispositivo ni nueva aprobación del proyecto.

`--join-receipts` · Ejecute Node como proceso externo. Prepare las solicitudes locales con el mismo estado original y su resumen. Conserve los argumentos de transporte, envíe la línea JSON y acepte la respuesta con los mismos argumentos. La aceptación escribe receipt.json e imprime el resumen del nuevo estado. Para unir de 1 a 64 directorios de confianza en orden de reproducción use el resumen original. Si hay audio guardado, indique --archive y el resumen independiente del proyecto. Se comparan todas las voces con el corte aprobado. Tras la salida 0 lea voices.json, los paquetes numerados y join.json. La salida estándar da el SHA-256 de join.json. Cada parte conserva el resumen del registro, ticket, intervalo y modos por voz. La unión no crea un nuevo estado.

`joinTransportReceipts` · Una resultados consecutivos aceptados o archivos CLI de confianza del mismo estado en el orden de las voces. Proporcione los bytes y el resumen independiente del estado. Para audio guardado añada el resumen aprobado del OSTFP. Los resúmenes del registro por sí solos no autentican archivos. Los intervalos deben cubrir exactamente la solicitud. Las muestras de interpolación compartidas deben coincidir y se copian una vez. Huecos, voces reordenadas, cambios de cantante o de origen local a guardado invalidan la unión. El ejemplo reprodujo las 72000 muestras por voz a 48 kHz al unir dos partes en el cambio de tempo.

`receipt.transport` · selectTransport(rateHz, first, count) conserva el intervalo de la DAW en receipt.transport. --stored-seek y --hybrid-seek también lo incluyen con --with-receipt. select y la reproducción sin intervalo de transporte omiten este campo opcional. Los campos principales describen el PCM a 48 kHz. Reproduzca el intervalo solicitado sin duplicar muestras de interpolación contiguas. withTransportInterval(receipt, rateHz, first, count) devuelve una copia y rechaza coordenadas incompatibles. El cálculo racional independiente comprobó 2280 intervalos y 6840 discrepancias.

`--with-receipt · OSTFP` · La reproducción también admite --with-receipt. Conserve las opciones del proceso y los resúmenes de bancos originales. Si solo se reproduce audio guardado, ticket es null y requestId identifica la síntesis archivada de cada voz. En modo híbrido se registran el ticket aceptado y el modo de cada voz. storedProjectSha256 identifica el OSTFP aprobado cuando se usa. La reproducción no crea un estado nuevo y writtenStateSha256 es null. El intervalo corresponde a los paquetes de 48 kHz con las muestras de interpolación, incluso si la DAW usa otra frecuencia.

`offline-cast-receipt/1` · Anteponer --with-receipt al comando de aceptación escribe receipt.json en UTF-8 al final. Léalo solo tras la salida 0. El ejemplo añade format y writtenStateSha256 a los campos de dispatchWithReceipt. voices[i] corresponde a i.pcm en el orden de voices.json. Compare los resúmenes del archivo y del estado con los que guardó por separado y calcule el de cada paquete completo. El registro no otorga autorización por sí mismo. Sin la opción se conservan los archivos y la salida habituales. Estas tres rutas usan síntesis local.

`dispatchWithReceipt` · Para identificar el audio reproducido, use dispatchWithReceipt con los argumentos de dispatch. Devuelve los paquetes junto con un registro independiente tras validar todas las voces. ticket identifica el intento aceptado, incluso tras un reintento. La posición absoluta y la longitud se expresan en fotogramas a 48 kHz. Se conserva el orden guardado. packetSha256 incluye la cabecera OSTFPCM1. storedProjectSha256 vale null si no se usó audio guardado. El proceso declara síntesis completa (full), parcial (partial), reutilización local (reused) o archivo (stored). El receptor comprueba la ruta permitida, sin observar el cálculo interno. Sin selección o al cancelar devuelve null. Las respuestas inválidas rechazan la promesa.

`candidate.archive` · Para pasar de síntesis local a audio aprobado sin cerrar el proceso, envíe hello, exchange y archive juntos. El saludo inicial puede ser anterior a la pérdida si registra el proyecto aprobado y el banco correspondiente. Seleccione el intervalo y aumente el ticket en cada cambio. Un diagnóstico por sí solo no autoriza la sustitución. Al restaurar el banco exacto, el proceso reutilizó la síntesis local. Un archivo modificado fue rechazado y la solicitud local siguiente seguía sin autorización de archivo. Tras la segunda pérdida, la autorización explícita recuperó el audio guardado.

`dispatch(ticket, timeoutMs, localCandidate)` · Tras recuperar el audio guardado, pase un proceso con todas las voces como tercer argumento opcional de dispatch. Seleccione un intervalo aprobado y un ticket mayor que los usados en ambas conexiones. El candidato no recibe autorización de archivo. Solo se cambia a síntesis local si coinciden todos los paquetes byte por byte. Un banco ausente o PCM distinto produce un error. Una selección posterior devuelve null para la anterior. Si falla, se conserva la conexión previa. Vuelva a seleccionar con otro ticket. Tras el cambio, una nueva pérdida requiere recuperación explícita.

`recover · archive` · Si falta un banco registrado, el anfitrión puede devolver archive con el proceso de reemplazo. Abra el OSTFP antes de reproducir. matchesStoredCast(handle, pin, approved) solo devuelve true para el objeto original y los resúmenes del estado y del proyecto. El proceso debe registrar el mismo proyecto y banco. Se rechazan voces distintas, aprobaciones ausentes, copias del objeto e intervalos fuera del archivo. El PCM guardado y el sintetizado deben coincidir con el corte aprobado. La prueba /5 simuló el cierre inicial y ejecutó trabajos híbridos reales en los cambios de consonante y tono.

`inspect(hello) → {local, voices, canCheckArchive}` · El segundo argumento comprueba el saludo con el estado revisado sin enviar trabajos. Si falta una voz, inspect(hello).local devuelve false y voices explica la causa. Los perfiles incompatibles y las capacidades ausentes producen un error. El destino se verifica de nuevo antes del envío. La prueba /5 usó un banco externo en la voz inferior y desplazó la consonante principal. Cuatro saludos modificados omitieron el banco, la edición de tono por lotes, los eventos o las políticas de idioma. El reintento y los dos saltos coincidieron con los cortes originales de 72000 fotogramas.

`recover({ticket, start, frames}, inspect)` · El sexto argumento opcional de connect permite un reintento cuando el anfitrión confirma que el proceso terminó y exchange falla con error.code igual a OSTF_WORKER_EXIT. El anfitrión entrega el saludo, la función de envío y un ticket entero seguro superior al fallido y a todos los usados en el proceso de reemplazo. Se verifican de nuevo archivo, perfil, voces y capacidades. Se reconstruye el mismo intervalo y se conserva la nueva conexión. El plazo cubre ambos intentos y la recuperación. Una selección nueva o una cancelación descarta la recuperación tardía. Las respuestas de diagnóstico no provocan reintentos. El anfitrión gestiona también los procesos que llegan tarde.

`createReviewedSeekPlayer` · Use un reproductor por destino en el hilo de control. connect retira la conexión previa aunque falle. Pase los bytes del estado revisado y del archivo, el resumen del estado, el saludo y una función que devuelva una promesa con la respuesta analizada. Consulte error.report.voices si cambia la voz. select usa posiciones absolutas a 48 kHz. Aumente los tickets por proceso incluso al reconectar. dispatch entrega las voces verificadas o null si no hay selección pendiente o si se retiró la operación. Los errores actuales rechazan la promesa. cancel descarta el resultado y close impide reconectar. El anfitrión gestiona los procesos. dispatch(ticket, timeoutMs) limita opcionalmente la espera asíncrona a 1–2147483647 ms. El vencimiento rechaza la promesa. La cancelación devuelve null sin esperar respuesta. El cálculo continúa y las respuestas tardías conservan su conexión y ticket originales. Ambos procesos usaron el ticket 1. El anfitrión retuvo la respuesta de A hasta terminar B. Solo cambió la voz inferior.

`createReviewedSeekController` · Cree un controlador por toma revisada en el hilo de control. Copia el estado, el archivo y el saludo. select invalida la solicitud anterior incluso con datos inválidos. dispatch devuelve la última solicitud o null. Use números positivos crecientes por proceso y devuelva las respuestas al controlador original. accept entrega todas las voces verificadas una sola vez o null para respuestas tardías, duplicadas o canceladas. Los tickets inválidos o futuros generan un error. Una respuesta actual defectuosa consume su ticket y genera un error. cancel descarta el resultado sin interrumpir el cálculo. Llame a close antes de cambiar de archivo, cantante o proceso. La prueba reordenó cinco respuestas reales y simuló 1000 selecciones antes del envío.

`--prepare-seek / --accept-seek` · Para una toma local revisada (/4 o /5), envíe al proceso la línea JSON con un ticket nuevo. Conserve los argumentos, la línea enviada y la respuesta para la aceptación. START es una posición absoluta a 48 kHz y FRAMES admite 1–2880000 (11520000 entre todas las voces). El intervalo original verifica los resúmenes del PCM guardado. Otro intervalo requiere los mismos cantantes locales, ajustes y tiempos y genera audio sin resumen previo. Guarde el nuevo state.json y su SHA-256 impreso por separado. Cinco saltos coincidieron con ambas voces de una síntesis independiente. Si falta un banco, use la reproducción desde archivo.

`check_pair` · La prueba añade una /s/ a la voz inferior en una copia temporal de mixed.ostf. Las dos ediciones juntas coincidieron con las síntesis individuales en [99000, 105000). Al invertir el orden se obtuvo el mismo recorte en [100500, 103500). Si la muestra anterior al límite está en el intervalo, se exige el evento izquierdo. Si se incluye la muestra del límite, se exige el derecho. Se rechazaron cuatro omisiones antes de escribir. Una segunda edición desactualizada no produjo un informe parcial. El reintento coincidió con la comprobación en un proceso nuevo. En ambos intervalos, un proceso nuevo recuperó los dos paquetes OSTFPCM1 byte por byte con cada estado y su resumen separado.

`offline-boundary-selection/1` · Use `--event-plan selection.json` en cada paso de la primera toma. Copie sourceSha256 de la consulta. Para cada uno de los 1–256 movimientos conserve fromFrame y targetFrame, elija exact, earlier o later en choice e indique el toFrame mostrado. Puede incluir el pitchEdit habitual. El host recalcula la selección y envía singing-region-events/1 solo si coincide con un tick único. Una opción ausente, ambigua o incoherente invalida el lote. Si cambia cualquier byte del archivo, vuelva a consultar y confirmar. Se admiten los planes anteriores.

`--boundary-options` · Antes de mover un límite de fonema, pase un archivo de hasta 1 MiB y de 1 a 256 posiciones absolutas enteras dentro de la canción a 48 kHz. Compruebe sourceSha256 con los bytes actuales. En orden de entrada, results devuelve exact y las posiciones distintas más cercanas earlier y later. Cada una incluye frame, la diferencia con signo deltaFrames y el intervalo inclusivo firstTick–lastTick. Si falta, vale null. Con tempo fraccionario y PPQ 960000, la posición 84811 abarca los ticks 2789993–2790019 (ambiguous). Un dato inválido invalida el lote. La consulta no edita el archivo. Solo las posiciones unique pasan a la comprobación musical previa. Con tempo fraccionario y PPQ 960, el host consultó 84812 y eligió 84811 y 84847 en dos planes con comprobaciones independientes. Solo cambió el PCM principal en 54000 fotogramas de audio.

En la primera síntesis y al comparar candidatos, el destino de un límite debe corresponder a un solo tick. El host rechaza antes del envío los destinos sin tick exacto o con varios ticks. La edición de tono señala directamente un tick escrito. Se verifica su muestra incluso con un cantante. Se probaron dos candidatos en Windows x64 con Node y CPython. Con solo el tono editado el PCM coincidió en ambas resoluciones. A PPQ 960 mover el límite de la voz principal solo modificó esa voz.

Con --event-plan cada resultado incluye timing.moves y, si se edita el tono, timing.pitchEdit. Una notación sin resolver puede dar timing=null. El host contrasta las muestras con el score y los resultados entre candidatos. Una discrepancia invalida el lote. El reloj admite 1–256 cambios ordenados desde el tick cero con solo at y bpm, 1–1000 BPM y PPQ 1–960000. Redondea la posición absoluta al entero más cercano y los empates al par. En Windows coincidieron las dos voces elegidas con las individuales y se rechazaron cinco casos incoherentes.

Compare de 2 a 32 alias distintos para una voz usando --singer-policies en BASE. Reserve tickets consecutivos desde PREFLIGHT_TICKET. Envíe en orden las líneas JSON UTF-8 y guarde solicitudes y respuestas sin el saludo (hasta 32 MiB por lote). Un lote incompleto o incoherente no produce resultados parciales. results incluye ticket, route, supported del conjunto y checks por voz. El host elige una opción compatible, ajusta SELECTION y PREFLIGHT_TICKET y usa las dos líneas elegidas como REVIEW en --first-render y --first-accept. Use un ticket superior al último del lote. En Windows se eligió extended con ticket de síntesis 24 y coincidieron ambas voces. No hay sustitución automática.

Para cambiar de cantante use --singer-policies con una lista de inventarios revisados. No se combina con --language-policies. Cada voz debe coincidir con una sola entrada, incluidos el modelo y el banco. Varias voces pueden compartirla. Solo se envían y guardan las seleccionadas. Revise cada cambio y conserve la toma previa hasta aceptar la nueva. A y B son dos declaraciones del host para el mismo cantante. La voz inferior solo usa /i/ en español. Tras el rechazo se reprodujeron exactamente ambas voces anteriores.

Puede pasar --language-policies POLICIES.json en los cuatro comandos. El host declara etiquetas exactas e inventarios IPA sin duplicados para cada voz, ligados al cantante, modelo y banco. Exija ipa-by-language/1 y revise el inventario al cambiar de cantante. Si se omite, no se declara compatibilidad lingüística. --first-check separa languageStatus y phonemeStatus. Una voz bloqueada impide sintetizar el grupo. Se probaron fonemas escritos y declaraciones del host en cinco idiomas, sin generación automática ni evaluación auditiva.

Active --event-plan en el motor y pase el mismo --event-plan PLAN.json en los cuatro comandos. Calcule sourceSha256 sobre los bytes reales del score. at indica un punto existente en ticks del clip. Los límites usan muestras absolutas a 48 kHz. --first-check devuelve los resultados de moves y pitchEdit cuando están disponibles. Repita la revisión si cambia la entrada. Se rechazan límites en ticks distintos de los revisados. En Windows solo cambió la voz editada y la restauración coincidió sin modificar el score.

Para la primera síntesis sustituya BASE, REVIEW y WINDOW por los argumentos indicados. Cada par contiene el ID de voz y el alias del saludo en orden de salida. Conserve las entradas y envíe por su conexión cada línea UTF-8 de --first-preflight y --first-render. Guarde solicitudes y respuestas. Si supported es false en --first-check, consulte checks y deténgase. Use tickets enteros positivos seguros crecientes y muestras absolutas a 48 kHz. Con salida 0, --first-accept escribe voices.json, archivos OSTFPCM1 numerados y state.json. Guarde el SHA-256 impreso por separado. Rigen los límites de tamaño de la restauración. Windows x64 Node/CPython, dos voces sin audio previo. Cambiar la voz inferior conservó la melodía principal. Sin prueba comercial ni auditiva.

Para reproducir exactamente una toma, el host conserva el resumen de confianza del estado, el saludo actual y un entero positivo seguro único por solicitud. Envíe la línea UTF-8 sin cambios. Compruebe la vigencia del ticket al recibir la respuesta y actualice el saludo si cambia el motor. El receptor reconstruye la solicitud y valida la respuesta antes de crear el directorio OSTFPCM1. Límites de 1 MiB por score, estado y saludo, 4 por solicitud y 32 por respuesta. Use solo tras salida 0. Windows x64 con Node y CPython reprodujo tres voces idénticas. Se rechazaron cambios de inicio, ticket antiguo, PCM alterado, ruta perdida y versión distinta del banco. Una interpretación distinta exige nueva revisión.

Si la DAW ya recibió el saludo offline-cast-worker/1, --greeting lee un objeto JSON de hasta 1 MiB sin iniciar el motor. source=snapshot representa el momento de captura. Actualícelo antes de sintetizar. source=worker consulta el motor. Si checked es false se omite ready. code diferencia worker-unavailable, worker-exit, worker-timeout (30 s) y errores de lectura o compatibilidad. Ante binding-mismatch examine fields y las versiones required y offered de singer, model o voicebank en versions. En Windows se cambió un banco real y se simularon los metadatos del modelo. No se evaluaron audio de modelo ni tiempo de espera.

Ejecute --inspect fuera del hilo de audio y lea el JSON incluso con código 0. playback.verified comprueba el archivo aprobado y el PCM. Sin --worker no se necesita Python y la síntesis queda sin evaluar. Use argumentos locales de confianza. ready compara el saludo del motor con el score, el perfil y las asignaciones sin sintetizar. Los errores de comprobación se indican en error. Si faltan argumentos o no se lee el estado puede no haber JSON. En procesos separados, sin dos bancos se rechazó la síntesis y --stored reprodujo tres voces exactas. Al restaurarlos la síntesis también coincidió.

renderWindows recibe de 1 a 64 duraciones consecutivas en cuadros del anfitrión dentro de una lectura válida. Use un solo proceso con solicitudes secuenciales y números crecientes. Si se recuperan uno o varios bancos, se descartan los tramos y se pide una vez el intervalo completo de todas las voces. Active retryOnBankLoss si falta un nuevo banco, incluso si vuelve otro. Use el mismo OSTFP aprobado en ambos tramos con voces guardadas. Un segundo cambio, una revisión obsoleta o diferencias de tiempo o PCM invalidan el grupo. Sin cambios se unen los tramos sin repetir. Publique el grupo completo solo si la revisión sigue vigente.

El saludo opcional hybridPreview enumera los bancos de archivo registrados, incluso los ausentes al inicio. Compare el resumen del proyecto con la aprobación independiente del anfitrión. En /3–/5, prepareSeek permite respaldo aunque todas las voces estén disponibles al inicio. Cada solicitud comprueba los archivos. Se rechazan archivos distintos, rutas no registradas y sustituciones de voces internas. Sin la extensión se conserva la selección inicial. Se probó /5 en un proceso Windows x64 entre solicitudes sin conexión. No se midió la continuidad durante la reproducción.

Para /3–/5, pase a prepareSeek los bytes originales, el saludo actual del proceso y un número de solicitud creciente. Solo se sustituye un banco registrado ausente con el resumen esperado. Mantenga el proceso con --reuse-hybrid para reutilizar audio sin cambios. accept coteja identidades, tiempos y audio con el tramo archivado. Con /5 ambas voces coincidieron con la síntesis completa en siete saltos a 44,1/48/96 kHz, incluido el retroceso y el último cuadro. La CLI inicia un proceso por llamada.

En el hilo de control, openStoredCast verifica el OSTFP aprobado, el estado y los paquetes guardados. Abra de nuevo tras cada cambio. read recibe posiciones absolutas y duración en cuadros a 44100, 48000 o 96000 Hz y entrega nuevos búferes a 48 kHz en el orden guardado. Incluya la muestra de interpolación en [firstFrame, endFrame). Las voces cortas terminan en silencio dentro de la mezcla. Se rechazan intervalos inválidos o superiores a 2880000 cuadros de origen o 11520000 entre voces. En Windows x64 CLAP coincidieron el tramo y la mezcla por voz a las tres frecuencias.

El anfitrión guarda en /5 los puntos de tono revisados y los tiempos devueltos. Sin cambios de tono sigue usando /4. Conserve aparte el original y el resumen fiable del estado. La recuperación exige las mismas capacidades, voces y revisión. Rechaza cambios de tiempo o PCM. Para /5, bake_preview.mjs requiere todas las voces y comprueba los tiempos de tono antes de crear el OSTFP. Apruebe por separado los resúmenes de estado y proyecto. --stored solo requiere Node y el lector TypeScript compilado. Si falta un banco registrado, --on-missing-bank usa ambas pistas guardadas. --hybrid-preview regenera las voces disponibles y coteja el audio. Las tres rutas coincidieron en 5000 cuadros por voz a 48 kHz. Otro proceso Node reprodujo ambas voces de 39000 cuadros sin modificar el original.

Se conserva /1 para un punto. Con --pin-profile --event-plan, /2 permite probar de 1 a 64 puntos escritos distintos de varias voces con el mismo resumen del archivo. Use ticks locales del clip y valores finitos de ±2400 cents como máximo. Un valor anterior incorrecto, un duplicado o una división generada por el tempo invalida el lote. Guarde un .ostf nuevo con scoreEditRequest y save_cast_events.py y revise con reopenScorePreflight. Coincidieron los 39000 cuadros de cada voz al reabrir. Sin edición directa de OSTFP.

Use scoreEditRequest y save_cast_events.py para guardar la prueba de tono en un nuevo archivo independiente. Con moves vacío solo se modifica el punto. Si se ajustan límites, ambas comprobaciones deben pasar antes de crear el archivo. Solo se sustituyen el valor y los tiempos afectados. No se sobrescriben archivos. Al abrir, conserve las tablas de idiomas y repita la comprobación sin aplicar dos veces los cambios. En Windows x64 coincidieron 231480 cuadros por voz y se conservaron los bytes X-SAMPA y de un decimal desconocido. Sin edición directa de OSTFP.

Para la prueba local, cambie un punto existente en cents en un tick del clip. Use valores finitos de ±2400 cents como máximo. Deben coincidir el valor anterior y el resumen del original. Se pueden mover límites a la vez. Se verifican el cuadro absoluto, el tick de canción y la interpolación frente a la prueba previa. Use /5 para recuperar el tono. En Windows x64 la melodía se regeneró y la voz grave se reutilizó. La salida CLAP coincidió con la edición directa. F0 se estimó por autocorrelación normalizada en 40 ms alrededor del cuadro 57000. WAV con ganancia fija, fundidos de 10 ms y pausa de 350 ms. Sin evaluación auditiva.

Use /4 para reabrir una toma local revisada con sus tablas opcionales de idiomas y ajustes de tiempo. Conserve por separado el JSON exacto de hasta 1 MiB y su resumen. Use el original, recursos y ajustes idénticos con --pin-profile --preflight. Añada --event-plan si se usó antes, incluso sin cambios. El motor comprueba la revisión antes de sintetizar y el anfitrión verifica límites, identificadores y resúmenes PCM. Si cambia la tabla repita la prueba. Para /4, bake_preview.mjs verifica la tabla y la revisión del motor antes de sintetizar. El proyecto incluye el original y el estado exacto con la tabla. Apruebe su resumen por separado. Use --stored sin Python ni bancos o --on-missing-bank para recuperar el grupo al abrir. En /4, --hybrid-preview recupera solo las voces con bancos registrados ausentes. Pase el resumen aprobado del proyecto como approvedPreview. Antes de sintetizar o reutilizar la caché, se comprueban la tabla de idiomas y la negociación con las capacidades actuales y las archivadas de las voces ausentes. Se comparan las pistas completas. El anfitrión verifica estado, fuentes, tiempos solicitados y resúmenes PCM. Un plan distinto se rechaza incluso con PCM idéntico. La tabla muestra un caso en Windows x64.

`await recovery.cancel()` · Cancela el inicio pendiente de esta recuperación y espera el cierre. Propague la señal mediante open(args, signal). Una selección válida o un nuevo inicio sustituye al anterior. hub.close() espera todos los inicios pendientes. Los procesos tardíos se cierran. La espera de inicio tiene un límite. Los fallos de cierre se notifican con AggregateError. El anfitrión gestiona el proceso conectado.

`await recovery.launch(open, timeoutMs = 180000)` · Indique entre 1 y 2147483647 ms para el inicio asíncrono. OSTF_BANK_STARTUP_TIMEOUT cancela la señal y permite reintentar. El lanzador debe detener su proceso. Consulte error.cleanup por separado para closed, rejected o close-failed. Puede quedar pendiente si el lanzador no responde. El límite excluye bloqueos síncronos, síntesis y cierre.

`await recovery.launch(open)` · Tras ready, open(args, signal) devuelve un proceso nuevo con hello, exchange y close. Si falta un banco al iniciar, launch cierra el proceso y devuelve missing con remaining. Conserve la toma verificada y vuelva a seleccionar solo los archivos pendientes. Los procesos incompatibles o sustituidos se cierran y rechazan. En modo connected el anfitrión gestiona el proceso.

`recovery.stage(locations) → {args, remaining, ready}` · Pase uno o más pares de resumen y ruta. Cada llamada verifica de nuevo todos los archivos elegidos. Si falla, conserva las elecciones anteriores. args reúne todos los registros verificados. Mientras remaining indique bancos pendientes, mantenga la toma OSTFP verificada. Reconecte solo cuando ready sea true.

`hub.bankRecovery(nextHello, stateBytes, statePin, scoreBytes)` · banks agrupa los bancos ausentes por SHA-256. Cada elemento de uses indica voz, ruta y cantante. Fuera del hilo de audio, pase una ruta absoluta local por resumen a registrations(locations). Verifica bancos de formantes de hasta 16384 bytes y devuelve argumentos --bank solo para las rutas ausentes. Reconectar o cerrar invalida el plan.

`await hub.fallback(nextHello, stateBytes, statePin, scoreBytes, archive?)` · Solo se admite la ausencia de bancos cuyo resumen coincide con el guardado. Otros cambios se rechazan. Sin archivo, el modo missing indica voz, ruta, cantante y banco. Con el identificador verificado y el resumen del proyecto, stored devuelve todo el intervalo guardado sin cambios pendientes. Al reconectar o cerrar, isCurrent() devuelve falso. Compruebe también la toma seleccionada.

`await hub.reconnect(nextHello, nextExchange)` · Tras un fallo de transporte, abra otro proceso con idéntico saludo y una nueva función de intercambio. La reconexión espera a que terminen las solicitudes fallidas y conserva los editores abiertos y la numeración. Envíe explícitamente la selección actual. Si cambia el saludo, cree otra conexión y repita la comprobación. El anfitrión administra ambos procesos. Se probó la desconexión durante la comprobación y antes de recibir el audio.

`openRecoveringReceiver(python, routes)` · Solo para memoria volátil sin conexión. No repita salidas a dispositivos ni escrituras persistentes. Serialice publish(queue, rateHz, first, count). Si se desconecta durante la transferencia o la confirmación, espere la salida y reenvíe el paquete vigente como máximo una vez entre ambas fases. Sin acuse de recepción verificado se conserva la cabecera salvo invalidación. Se comprueba active.planes por voz. recovered indica reintento. Un salto o cierre cancela la recuperación. Tras un fallo vuelva a abrir y posicionar porque la cabecera puede haberse consumido.

`openReceiver(python, routes)` · Use un proceso persistente por transporte y envíe órdenes en serie. stage consume la cabecera al completarse. commit cambia todas las voces juntas y discard descarta solo la propuesta. Ambos requieren su ticket de un solo uso. current devuelve los hashes PCM en orden. Al saltar o reconectar, use clear antes de reanudar. Un salto durante commit puede preceder brevemente al borrado. Sin salida de dispositivo. Tras 10 s sin respuesta, vuelva a abrir y posicionar.

`queue.deliver(rateHz, first, count, prepare)` · Ejemplo sin conexión. prepare(packet) prepara un plano por voz en orden y devuelve {id, sha256} de todos los bytes incluido LF (hexadecimal minúsculo). No reproduce al recibir. Un envío por posición. Un fallo permite reintentar. Saltar, cerrar o reconectar invalida respuestas tardías. El anfitrión fija el plazo, acepta solo ID vigentes y descarta el resto. La prueba Python recibe los ID en orden como argumentos, lee la entrada estándar e imprime el recibo sin guardar audio.

`result.createQueue()` · Cree una cola por transporte en el hilo de control para audio guardado. seek(rateHz, first[, loopStart, loopEnd]) reinicia tras validar incluso en la misma posición. enqueue(count) devuelve nextFrame. Máximo de 64 bloques pendientes y 11520000 muestras entre todas las voces. take(rateHz, first, count) lanza una excepción sin consumir si está vacía o no coincide la cabecera. Compruebe block.isCurrent() antes del envío. Un salto, close() o una reconexión invalidan los bloques. El anfitrión descarta el audio ya enviado.

`result.readLoop(rateHz, first, count, loopStart, loopEnd)` · Use fotogramas a 44100, 48000 o 96000 Hz. Empiece dentro de [loopStart, loopEnd). Se requiere todo el bucle con las muestras vecinas de interpolación. Continúe en nextFrame. wraps incluye el retorno al terminar justo en el límite. pcmF32LE contiene count muestras por voz. Máximo de 2880000 fotogramas y 11520000 muestras de salida totales por solicitud. Se aplican los límites de origen. Sin fundido cruzado puede haber clics.

`result.readTransport(rateHz, first, count)` · Use posiciones absolutas a 44100, 48000 o 96000 Hz. pcmF32LE asocia cada voz a count muestras mono float32. source contiene start, frames y paquetes OSTFPCM1 a 48 kHz con las muestras vecinas para interpolar. El intervalo guardado es [firstFrame, endFrame) a 48 kHz. Se rechazan lecturas caducadas o fuera de rango. Compruebe block.isCurrent() antes del uso. La interpolación lineal y la reserva de memoria se realizan en el hilo de control.

`editor.runWithFallback(take, order, change, archive, held?)` · Solo el editor cuya síntesis agotó el plazo puede recibir stored. El identificador OSTFP verificado debe coincidir con el estado revisado anterior y el proyecto aprobado. El reparto guardado excluye el cambio pendiente. Los fallos de comprobación, solicitudes en cola y aprobaciones incorrectas producen errores. Reconectar, cancelar o cerrar invalida la reproducción. Vuelva a enviar el cambio para sintetizarlo.

`createSharedSingerWorker(hello, exchangeOne, lastTicket = 0, limits?)` · Reserve un proceso en serie para esta conexión e indique el último número usado (0 por defecto). Cada editor ofrece run(take, order, change, held?), cancel() y close(). Al cancelar, se omiten solicitudes en cola y se lee la respuesta pendiente antes del siguiente envío. Reconecte si falla el transporte o cambia el número. await hub.close() espera la comunicación pendiente. Si usa limits, indique ambos valores enteros de 1 a 2147483647 ms. El plazo empieza al enviar. exchangeOne(job, signal) recibe la cancelación. OSTF_SINGER_TIMEOUT incluye phase, ticket y timeoutMs. Las solicitudes en cola fallan sin reenvío aunque el editor haya cancelado. Cierre el proceso y reconecte. Sin limits se conserva la función de un argumento y el anfitrión controla el plazo. No se interrumpe el bloqueo síncrono.

`session.run(take, voiceOrder, hello, change, nextTicket, exchange, held?)` · Use una sesión por editor. Una selección validada localmente sustituye la comprobación, la síntesis o el reintento anterior. Use números crecientes y separe respuestas por número o proceso. Aunque el transporte ignore AbortSignal, se descartan respuestas tardías. Compruebe isCurrent() antes de aplicar. cancel() invalida la selección. El anfitrión cierra los procesos.

`trial.render(report, nextTicket, exchange, held?)` · Pase un generador de números y una función de intercambio. Si desaparece una entrada referenciada tras el envío, se solicitan todas las voces una sola vez con otro número y las mismas ediciones. Los datos alterados, referencias incorrectas o errores de transporte fallan. Conserve los paquetes devueltos para el siguiente cambio. held y packets comparten el mismo Map.

`trial.prepare(report, renderTicket, held?)` · Con --state-reuse y ostfpcm1-sha256/1 solo se ofrecen las voces sin cambios del Map opcional. Conserve los paquetes hasta aceptar y guardar. Sin capacidad o entrada se solicitan datos completos. Si cambia o se pierde un paquete referenciado, repita sin held con otro número. Dos voces y 90000 fotogramas dieron respuestas JSON reserializadas de 487549 y 247591 bytes. Solo se mide la transferencia.

`prepareSingerAudition(take, voiceOrder, hello, ticket, change)` · Use el mismo objeto change que se describe abajo. prepare(report, renderTicket) conserva el intervalo y rechaza cambios de tiempo en el tono y los límites fonéticos. accept(reply) devuelve un Map solo si las demás voces coinciden byte a byte. Use motores sin conexión deterministas. Si falla, conserve la toma original.

`prepareSingerPreflight(take, voiceOrder, hello, ticket, change)` · Para una toma local revisada {request, reply, held?}, pase la selección actual, la ruta nueva con su identidad y la tabla de idiomas del cantante. Devuelve una solicitud de comprobación de toda la partitura. Rechaza números antiguos, rutas cambiadas y tablas incompatibles. Conserve la toma anterior hasta aceptar la nueva. La prueba mueve el límite entre A inglesa y s española al fotograma 103500 y solo cambia la voz principal.

Con --preflight --pin-profile el anfitrión puede declarar languagePolicies para todas las voces. Deben coincidir exactamente las identidades, etiquetas e IPA. Sin declaración se indica not-declared y una lengua ambigua da unresolved-language. Solo se comprueban los eventos enviados. Conserve la tabla para prepareReviewedCast y repita la prueba si la cambia o elimina. Los estados /1–/3 no guardan estas tablas y se rechaza el guardado. Las cinco etiquetas no acreditan dominio del idioma ni calidad auditiva.

Con --pin-profile y --preflight, un resultado compatible incluye castReview. Conserve la solicitud original y envíe ambos resúmenes sin cambios con un nuevo ticket por intervalo local. Se comprueban reparto, resumen del archivo, perfil y límites, y se repite la negociación antes de sintetizar. El receptor verifica los valores devueltos. Repita la comprobación tras editar. No sirve de firma ni autoriza usar audio guardado. En Windows x64 coincidieron 4000 cuadros comunes en ambas voces. Un cambio simulado del motor impidió reutilizar la caché.

Antes de cambiar de cantante, negocie --preflight. Envíe el reparto y el archivo completo sin start, frames ni referencias de audio. Los ajustes opcionales requieren --event-plan. Si falla la notación, no se resuelven los tiempos y unchecked indica que falta comprobar la voz. Un banco ausente produce un error sin recurrir al archivo. En Windows x64 Python midió tres consultas y cero síntesis en dos pruebas IPA. Node verificó la tabla X-SAMPA y dos voces de 5000 cuadros frente a un proceso nuevo tras rechazar al candidato. Solo se comprueban los fonemas enviados. No se garantiza cobertura lingüística, calidad ni síntesis posterior.

Para volver a escuchar un ajuste sin escribirlo en el archivo original, guarde el estado /3 y su resumen de confianza por separado. Registra límites compartidos, ticks, identificadores de solicitud y resúmenes PCM. Requiere el original, los mismos bancos y perfil y --event-plan. Rechaza límites duplicados, ticks o audio diferentes. Para reproducir /3 sin bancos, ejecute bake_preview.mjs en el equipo con los recursos. Verifica los tiempos y vuelve a leer el resultado antes de crear el archivo. Incluye el original y el estado completo. Apruebe el resumen impreso por separado. --stored verifica ambos resúmenes, solicitudes y PCM sin Python. Al abrir /3, si falta un banco registrado, --on-missing-bank recupera todas las voces y --hybrid-preview solo las ausentes. Para el modo híbrido use --pin-profile --event-plan --hybrid --fallback y pase el SHA-256 aprobado del OSTFP como approvedPreview a restoreCastState. La respuesta confirma previewSha256. Con X-SAMPA ambas voces coincidieron al perder y recuperar el banco grave. /1 y /2 no cambian. Las dos voces coincidieron al reiniciar con IPA y con M/s en X-SAMPA.

Tras --profiled-state indique el directorio de host.exe y voice.clap. El anfitrión CLAP de prueba en Windows x64 reprodujo dos voces en modo híbrido tras un salto y otra vez tras recuperar y perder el banco. Coincidieron la reproducción completa y la aislada en bloques de 1, 257 y 512. El error se mide respecto a la interpolación lineal. La muestra adicional no alarga la reproducción. Con la toma recuperada y otra voz grave se probaron cambios puntuales, tardíos y cancelados en dos hilos. La síntesis se realizó fuera de línea.

Use bake_cast.py con las mismas opciones locales del motor. Repita --bank por archivo y elija como máximo una opción entre --smooth-pickup-s y --anchor-pickup-s. Revise el nuevo OSTFP antes de aprobar el SHA-256 impreso. assets/edits.json solo contiene renderProfile (JSON UTF-8 compacto con claves ordenadas). Se compara con el estado /2. El antiguo {} solo admite ajustes predeterminados. Con --pin-profile y --fallback se necesita un archivo con el mismo perfil y el resumen de cada banco registrado ausente. --hybrid reproduce solo las voces ausentes y compara las pistas sintetizadas completas con el PCM aprobado. --reuse-hybrid conserva la síntesis verificada. La secuencia muestra un salto, recuperación y pérdida. Un byte distinto fuera del intervalo impidió guardar la caché. Coincidieron dos voces a 48 kHz en Windows x64, 231480 y 5001 cuadros. Sin evaluación auditiva.

Con --pin-profile, missingBankPins indica los alias y SHA-256 previstos de bancos registrados ausentes sin enviar rutas de archivo. inspectCastState comprueba estado, partitura y perfil antes de informar por voz. local describe el saludo y no garantiza la síntesis. --on-missing-bank informa por stderr y prioriza la síntesis. Solo si falta un banco con resumen coincidente y el estado es de versión 2, 3 o 4 se comprueba el OSTFP aprobado para todo el grupo. No hay sustitución automática por fallo de síntesis, versión o resumen distintos, ni rutas desconocidas.

La versión 2 añade castSha256 y requestIds al estado del anfitrión. Use el JSON de reparto original con sus espacios y guarde ambos resúmenes de confianza por separado. Elija en el hilo de control entre síntesis y reproducción. Esta requiere un OSTFP offline-cast aprobado, sin ediciones adicionales y con pistas aisladas para el intervalo. Se rechazan mezclas sin pistas o identificadores distintos. La versión 1 sigue permitiendo síntesis. Para migrar, guarde la síntesis local verificada con los bytes originales del reparto. No se modifica el OSTF ni el OSTFP.

Este ejemplo guarda un intervalo local ya sintetizado sin ediciones pendientes. Conserve el JSON UTF-8 exacto (máximo 1 MiB) y el resumen de confianza por separado. No requiere guardar PCM ni comandos. Al reiniciar, aporte los mismos bytes de la partitura, perfil y bancos. accept entrega el grupo solo si cada paquete coincide con su resumen guardado. Si difiere, verifique una nueva síntesis. Los archivos numerados del directorio nuevo son paquetes OSTFPCM1 completos en el orden de voices.json. No cambia el esquema OSTF ni la ABI del SDK.

Con --pin-profile cada solicitud local incluye renderProfile y cada respuesta correcta lo confirma. Guárdelo junto a job.cast. Al reconectar, compare el valor guardado con el saludo y envíe el valor guardado. Los campos son format, engineId, engineSha256 (bytes de continuous.py) y settingsId (reloj de consonantes y enlaces nasales). Compare los identificadores sin interpretarlos. No se incluyen versiones del entorno ni dependencias, por lo que la coincidencia no garantiza audio idéntico. Sin la opción se conserva el intercambio anterior.

Use solo --smooth-pickup-s en el proceso local para /s/ en IPA que termine al inicio de la nota con ganancia sonora previa superior a 0,9. Fija los relojes del pulso y del ruido en la nota y reduce gradualmente la memoria de la voz, la resonancia y la potencia hasta 40 ms. Siguen disponibles el modo de 80 ms y el predeterminado. Los cuatro fragmentos mantienen la ganancia con fundidos de 10 ms. Al mover un tick a 60 BPM cambió la consonante y la vocal siguiente quedó idéntica. Sin valoración auditiva.

La opción local --anchor-pickup-s tiene un identificador de motor distinto. Reinicia la excitación al inicio de la nota cuando /s/ en IPA termina allí, dura al menos 80 ms y la ganancia sonora de entrada supera 0,9. Se usa una referencia de decaimiento de 80 ms. Solo cambió el intervalo editado y no la voz inferior. Mantenga la opción al reabrir. Cruzar el umbral puede cambiar las notas posteriores. Sin evaluación auditiva.

El directorio opcional recibe tres tomas de la voz principal desde CLAP a ganancia unitaria y measurements.json. Las ediciones se acumulan. El intervalo incluye desde la primera hasta la última muestra distinta y excluye el extremo derecho. El cambio de tiempo afectó notas posteriores. La voz inferior no cambió. Ambos archivos comparan [84000,156000) con fundidos de 10 ms y pausas de 350 ms. comparison.wav conserva la ganancia y matched.wav atenúa al menor RMS de los fragmentos con un error inferior a 0,001 dB. No se evaluaron la sonoridad percibida ni la naturalidad.

Inicie con --event-plan y solicite eventPlan.format para preescuchar con fuentes locales. Omita moves para consultar el original. Desplace el límite entre dos fonemas contiguos de la misma voz en cuadros absolutos a 48 kHz. El origen debe coincidir y el destino debe corresponder exactamente a un tick. Envíe los bytes originales y el resumen de la selección en cada solicitud, con los mismos cambios en cada tramo unido. El proceso no guarda la edición. Si falta una fuente, solicite el audio guardado aparte sin eventPlan.

Guarde solo límites compartidos en el hilo de control. Se comprueban sourceSha256 y las posiciones exactas a 48 kHz. Se crea una partitura independiente (1 MiB por archivo) cambiando solo start y duration. Se rechazan ediciones obsoletas, posiciones entre ticks y destinos existentes. Compare resultSha256 de la salida estándar con los bytes nuevos, vincule un nuevo cast a ese valor y omita moves al abrir. Verifique el audio guardado por separado. No se modifica OSTFP.

Use reopenCast mientras el anfitrión conserva la preescucha. Verifica ambos resúmenes, todos los movimientos y las vinculaciones completas del nuevo proceso. Si falta una voz o cambia su identidad, se detiene. Devuelve una solicitud limpia para el mismo intervalo. Guarde job.cast junto a la partitura nueva. El comprobante debe proceder del escritor local de confianza.

Vincule unitId con lyricUnits para leer texto, pronunciación y fonética. alphabet y symbol conservan la notación original. requestedIPA indica la entrada del motor. language puede ser null para una vocal manual sin correspondencia. startFrame y endFrame son absolutos. offsetFrames y frameCount describen la parte incluida en el paquete. Un noteOffsetFrames negativo indica anticipación. scorePitchSegments son objetivos en cents del intervalo, no mediciones. Consulte actualFrame y toTick en eventPlan.moves. La onda puede cambiar fuera del fonema editado.

Con patchRanges negociado se omiten hasta 63 huecos sin cambios de al menos 64 cuadros, empezando por los mayores, solo si se reduce la respuesta. ranges contiene de 2 a 64 intervalos absolutos [inicio,fin) ascendentes y separados, con los extremos del parche. Decodifique pcm una vez, consuma dos bytes por cuadro en orden y rellene los huecos desde la base verificada. Se comprueban stem-patch/1 y el paquete reconstruido antes de devolver las voces. Sin ranges se usa el tramo único. Ambas voces coincidieron con una síntesis independiente tras dos cambios con silencio y cambio de tempo.

Antes de enviar, indique en patchBases los identificadores de petición anteriores para las voces de knownStates que admitan parches. En síntesis local se envía un solo tramo absoluto desde la primera diferencia hasta la última, incluidas las coincidencias intermedias y con final exclusivo. La cabecera verifica PCM y packetSha256 el OSTFPCM1 reconstruido. Cada voz devuelve solo state, stateSha256 o statePatch. Si falta la base, no coincide, se piden más de 32 s o el parche no ahorra bytes, se envía la voz modificada completa. Ante corrupción rechace el grupo y repita con otro ticket sin ambos campos.

Active --state-reuse y compruebe el saludo antes de enviar knownStates. Para cada voz indique el SHA-256 del paquete binario OSTFPCM1 completo con cabecera, en 64 dígitos hexadecimales minúsculos. En síntesis local una coincidencia sustituye state por stateSha256, independientemente de la caché del motor. El receptor verifica de nuevo los bytes y devuelve una copia. Si falla conserve el grupo anterior. Si caducaron los datos repita con otro ticket sin knownStates. Las respuestas guardadas e híbridas envían paquetes completos. La tabla excluye el salto de línea. No se midió la velocidad de síntesis.

Una las regiones sintetizadas contiguas a 48 kHz en el hilo de control antes de convertir la frecuencia. Por separado se interpola hacia cero al final. La figura compara la suma de las partes y la unión con la toma completa. Ambas voces coincidieron en PCM y se midió la principal en CLAP. Pase las peticiones originales y respuestas de un proceso en orden creciente de ticket, con la misma partitura, reparto y requestId por voz. Use inicio absoluto y longitud total en cuadros. Los huecos, solapamientos, cobertura incompleta, audio guardado sin aprobar y cambios de fuente o identidad producen una excepción. Conserve el grupo anterior si falla. Máximo 60 s y 11 520 000 cuadros entre voces.

El anfitrión registra bancos locales verificados y elige una ruta por voz. Use un proceso por sesión fuera de la llamada de audio. Envíe una línea JSON por edición con el archivo original en base64, su SHA-256, el reparto completo y un ticket creciente. Compruebe las identidades y el intervalo absoluto a 48 kHz antes de aplicar todos los paquetes. Conserve el audio anterior ante errores. En Windows x64 solo se recalculó la voz modificada. Se verificaron 9600 muestras intermedias por voz, cinco rechazos y la sustitución con CLAP detenido. Sin DAW comercial, evaluación auditiva ni síntesis en tiempo real.

## zh

出现 BankDigestMismatch 时，进程按上次成功提交缓存时的声部分配清除对应路由的本地区间缓存。失败请求的声部分配可能不同。混合缓存丢弃已解码的音频包以及相关声部的本地合成结果，包括暂时缺失的声部。没有已确认的分配时清空全部缓存。[连接恢复](cast-recall.md#zh)

`{"code":"bank-digest-mismatch","voiceId":"voice.lower"}` · 当读取的音源内容与注册的 SHA-256 不符时抛出 BankDigestMismatch（ValueError）。工作进程报告使用该路由的已保存声部 ID。 [acceptOrKeep](clap/group.md#zh)

`{"code":"missing-bank","voiceId":"voice.lower"}` · 若解析路由时仅缺少已注册文件，错误回复的 diagnostics 为每个受影响的已保存声部提供一项。初始响应可能已经过时。 [acceptOrKeep](clap/group.md#zh)

`read_join.py` · 将可信拼接命令的标准输出作为 DIGEST，并重复宿主请求的起始帧和帧数。独立 Python 接收端先验证摘要、区间、声部顺序和全部数据包，再创建输出目录。仅在退出码为 0 时按 playback.json 将每个单声道文件放在 startFrame。文件含 frameCount 个小端 float32 样本，无文件头或前置填充。按歌曲绝对时间线性插值至 44100、48000 或 96000 Hz，有符号 PCM 除以 32768。离线示例不含抗混叠滤波、设备输出或项目重新审批。

`--join-receipts` · 将 Node 作为外部进程运行。各本地请求使用同一原始保存状态和摘要。宿主保留播放参数，发送一行 JSON，并用相同参数接收回复。接收时自动写入 receipt.json，输出新状态摘要。拼接时用原始状态摘要，按播放顺序传入 1–64 个可信目录。如有归档音频，必须提供 --archive 和独立保管的项目摘要，所有声部将与已批准区间直接比较。退出码为 0 后读取 voices.json、编号 PCM 文件和 join.json。标准输出为 join.json 的 SHA-256。每段记录包含原记录摘要、票号、区间及按声部排列的生成方式。拼接不生成新合成状态。

`joinTransportReceipts` · 按保存的声部顺序传入同一状态下已接受的连续区间或可信 CLI 输出。传入状态字节和独立保存的摘要，使用归档音频时还需提供已批准的 OSTFP 摘要。记录内的摘要本身不能验证文件来源。各区间必须恰好覆盖 DAW 请求范围。重叠的插值采样必须一致，只复制一次。区间缺失、声部顺序或歌手改变、归档和本地合成之间切换都会拒绝整组。输出为 48 kHz PCM。示例在速度变化处合并两段，每声部均与原始 72000 帧一致。

`receipt.transport` · selectTransport(rateHz, first, count) 将 DAW 请求区间保存在 receipt.transport。--stored-seek 和 --hybrid-seek 配合 --with-receipt 也返回此项。普通 select 和未指定播放区间的操作省略该可选字段。顶层仍描述 48 kHz PCM。请按原请求区间播放，避免重复播放相邻区间共用的插值采样。withTransportInterval(receipt, rateHz, first, count) 返回副本，坐标与 PCM 不符时拒绝。独立有理数计算验证了 2280 个区间及 6840 项不匹配。

`--with-receipt · OSTFP` · 播放命令也支持 --with-receipt。请保留原合成的进程选项和已注册音源摘要。仅播放保存音频时 ticket 为 null，requestId 标识各声部的归档合成。混合播放记录已接受的票号和每个声部的 mode。使用保存音频时 storedProjectSha256 标识已批准的 OSTFP。播放不写新状态，因此 writtenStateSha256 为 null。即使 DAW 使用不同采样率，记录的区间也对应包含插值采样的 48 kHz 输出 PCM。

`offline-cast-receipt/1` · 在接收命令前加 --with-receipt，最后写出 UTF-8 格式的 receipt.json。仅在退出码为 0 后读取。本示例在下列 dispatchWithReceipt 字段上增加 format 和 writtenStateSha256。voices[i] 按 voices.json 的顺序对应 i.pcm。用宿主单独保存的摘要核对文件和状态，并核对整个 PCM 包的摘要。记录本身不能作为独立授权。不加选项时原有文件及标准输出不变。这三条路径使用本地合成。

`dispatchWithReceipt` · 要标注正在播放的音频，请使用与 dispatch 相同的参数调用 dispatchWithReceipt。所有声部验证通过后，返回音频包及独立记录。ticket 是最终接受的请求编号，包括重试。起点与长度以 48 kHz 帧计，声部按保存顺序排列。packetSha256 包含 OSTFPCM1 包头。未用保存音频时 storedProjectSha256 为 null。mode 由工作进程报告，full 为完整合成，partial 为部分合成，reused 为复用本地音频，stored 为保存音频。接收端核对允许的来源，无法直接观察引擎内部计算。未选位或取消时返回 null，回复无效时拒绝 Promise。

`candidate.archive` · 进程持续运行时，可同时传入 hello、exchange 和 archive，从本地合成切换至已批准的保存音频。初始握手可早于音源丢失，但必须注册已批准项目及对应音源。每次切换都要重新选位并递增票号。仅收到诊断不会授权替代播放。同一进程恢复正确音源后复用了本地合成缓存。内容被修改的文件遭拒，下一次本地请求仍无归档授权。再次丢失后明确授权才恢复保存音频。

`dispatch(ticket, timeoutMs, localCandidate)` · 使用归档恢复后，可将音源齐全的进程作为 dispatch 的第三个可选参数。选择已批准的存储范围内的区间，票号须大于两个连接已用的票号。候选进程不会获得归档授权。仅当全部声部的 PCM 包逐字节一致时，后续请求才切换为本地合成。缺少音源或 PCM 不符会报错。重新定位会使旧请求返回 null。失败时保留原连接，可重新选位并使用新票号。切换成功后若再次丢失音源，需要明确重新恢复。

`recover · archive` · 缺少已注册音源时，宿主可明确返回 archive 和替代进程。播放前打开 OSTFP。matchesStoredCast(handle, pin, approved) 仅在原始句柄、状态摘要和项目摘要均匹配时返回 true。替代进程必须注册同一项目和音源。歌手不符、缺少批准、复制句柄或区间越界均被拒绝。保存与重新合成的音频都须与已确认片段的 PCM 一致。/5 测试模拟初始通信退出，并由真实进程处理辅音移动和音高修改区间。

`inspect(hello) → {local, voices, canCheckArchive}` · 恢复函数的第二个参数 inspect 会对照原预检状态检查握手信息，无需发送合成请求。音源不可用时 inspect(hello).local 为 false，voices 给出各声部原因。配置不符或能力缺失时抛出异常。发送前会再次检查。/5 测试在低声部使用外部音源，并移动主声部辅音。四份修改后的握手信息分别缺少音源、批量音高编辑、音素事件或语言策略支持。重试和随后两次定位均与原 72000 帧的对应片段一致。

`recover({ticket, start, frames}, inspect)` · connect 的第六个可选参数用于恢复。仅当宿主确认进程退出且 exchange 以 error.code 为 OSTF_WORKER_EXIT 的错误失败时重试一次。宿主提供新握手信息、发送函数和安全整数票号，须高于失败票号及替代进程已用的所有票号。重新检查原文件、配置、歌手和能力后重建同一区间，后续定位沿用新连接。等待上限覆盖首次发送、恢复和重试。重新选位或取消后忽略迟到的恢复结果。进程返回的诊断不会触发重试。宿主负责清理进程，包括迟到的替代进程。

`createReviewedSeekPlayer` · 在控制线程为每个播放目标建立一个播放器。connect 即使失败也会停用旧连接。传入已预检状态和文件的字节、状态摘要、握手信息及返回已解析回复 Promise 的函数。绑定差异可查 error.report.voices。select 使用 48 kHz 绝对位置和长度。每个进程的票号在重连后仍须递增。dispatch 返回验证后的全部声部，未选位或操作已取消则返回 null，当前操作失败则拒绝 Promise。cancel 丢弃结果，close 后无法重连。进程由宿主管理。dispatch(ticket, timeoutMs) 可选填 1–2147483647 毫秒限制异步等待。超时会拒绝 Promise，取消则无需等待回复即可返回 null。两者均不终止计算，延迟回复须按原连接和票号分发。两个真实进程均使用票号 1，宿主将 A 的回复延迟到 B 完成后交付。仅低声部改变。

`createReviewedSeekController` · 每个已预检的录制状态在控制线程创建一个控制器，复制状态、文件和握手信息。select 即使输入无效也会立即使旧请求失效。dispatch 只返回最后一个请求，无待发位置时返回 null。同一进程使用严格递增的正票号，将回复交回原控制器。accept 只返回一次全部验证通过的声部。延迟、重复或已取消的回复返回 null。无效或未来票号抛出异常。当前回复有误也会消耗票号并抛出异常。cancel 取消接收，工作进程仍继续计算。更换文件、歌手或进程前调用 close。测试重排了 5 条真实回复，并验证了发送前连续 1000 次选位。

`--prepare-seek / --accept-seek` · 本地已预检状态（/4、/5）可用新票号向工作进程发送一行请求 JSON。接收时使用相同参数、原请求行和回复。START 为 48 kHz 绝对帧，FRAMES 为 1–2880000（所有声部合计最多 11520000）。原区间还核对已保存的 PCM 摘要。其他区间检查相同的本地歌手、设置和编辑时间，再合成没有旧摘要的新音频。请将新 state.json 和输出的 SHA-256 分开保存。从同一状态跳转 5 次，两个声部均与独立合成一致。缺少音源时需另用归档播放流程。

`check_pair` · 双声部测试在 mixed.ostf 临时副本的低声部加入 /s/。同时编辑两声部后，[99000, 105000) 与分别合成一致。颠倒编辑顺序后，[100500, 103500) 也与原区间切片一致。若边界前一个采样在区间内，必须返回左侧音素。若边界采样在区间内，必须返回右侧音素。4 种缺失均在写出前被拒绝。第二项原始时间过期时不返回部分结果，原进程重试与新进程预检一致。 两段分别使用保存的状态和单独保管的摘要在新进程中恢复，两个声部的 OSTFPCM1 均逐字节一致。

`offline-boundary-selection/1` · 首次合成的各步均传入 `--event-plan selection.json`。从查询结果复制 sourceSha256。每批 1–256 项移动，记录原位置 fromFrame、请求位置 targetFrame、选择 choice（exact、earlier 或 later）及对应的 toFrame。可附加原有 pitchEdit。主机重新计算，仅在候选匹配且 tick 唯一时发送 singing-region-events/1。候选缺失、歧义或不符会使整批失败。文件字节变化后请重新查询并确认选择。仍支持旧编辑方案。

`--boundary-options` · 移动音素边界前，传入不超过 1 MiB 的文件和曲内 1–256 个 48 kHz 绝对整数帧号。请用当前文件字节核对 sourceSha256。results 按输入顺序返回 exact 和前后最近的不同位置 earlier、later。每项含 frame、相对请求的有符号差值 deltaFrames 和含两端的 firstTick–lastTick。没有候选时为 null。小数速度测试中，PPQ 960000 的第 84811 帧对应 2789993–2790019 tick（ambiguous）。无效输入会使整批失败。查询不会编辑文件。只有 unique 位置可提交音乐事件预检。 小数速度测试中，PPQ 960 下主机查询 84812，分别选择 84811 和 84847 作为 toFrame 并单独预检。合成的 54000 帧中只有主声部 PCM 改变。

首次合成和候选比较时，音素边界的目标帧必须只对应一个 tick。没有精确对应的 tick 或有多个时，宿主在发送前拒绝。音高点直接指定歌曲中已有的 tick。即使只有一名歌手也核对返回的音高点帧位。Windows x64 的 Node 与 CPython 测试了两个候选。只编辑音高时两种 PPQ 的 PCM 一致。PPQ 960 下移动主旋律音素边界仅改变主旋律。

使用 --event-plan 比较时，每个结果包含 timing.moves，编辑音高时还包含 timing.pitchEdit。记号无法解析时可能返回 timing=null。宿主按歌曲核对音素边界和音高点帧位，并比较各候选结果。不一致则拒绝整批。共用时钟支持从零开始、按时间递增的 1–256 个速度项，仅含 at 和 bpm，范围为 1–1000 BPM、PPQ 1–960000。绝对帧取最近整数，正好一半取偶数。Windows 测试中所选两个声部与单独合成一致，并拒绝了五种不一致情况。

在 BASE 中使用 --singer-policies，为一个声部比较 2 至 32 个不同音源别名。从 PREFLIGHT_TICKET 起预留连续票号。按顺序发送 UTF-8 JSON 行，保存请求和回复两批数据，每批不超过 32 MiB，不含初始响应。不完整或不一致时不输出部分结果。results 包含 ticket、route、全部声部的 supported 和各声部的 checks。宿主选定可用项后更新 SELECTION 和 PREFLIGHT_TICKET，将选中的请求和回复各一行作为 REVIEW 交给 --first-render 和 --first-accept。合成票号应大于批次的最大票号。Windows 示例选择 extended，使用票号 24 合成，两声部均一致。不会自动替换歌手。

更换歌手时可通过 --singer-policies 传入已确认的清单数组，与 --language-policies 互斥。每个声部必须精确匹配一项歌手、模型和音库标识。多个声部可共用一项。请求与保存状态仅包含选中项。每次切换均需重新检查，并保留上一次演唱直至接受新结果。表中 A 和 B 为同一歌手的两种宿主声明。下声部西班牙语只用 /i/。切换被拒绝后仍可精确重合成之前两个声部。

初次合成的四个命令均可指定 --language-policies POLICIES.json。宿主为每个声部声明精确匹配的语言标签及无重复的 IPA 音素清单，并绑定歌手、模型和音库。要求工作进程支持 ipa-by-language/1，更换歌手后重新确认清单。省略该选项表示未声明语言支持。--first-check 区分 languageStatus 与 phonemeStatus。任一声部不受支持时停止整组合成。五种语言的测试使用已输入的音素和宿主声明，未测试自动发音或听感。

首次编辑时在工作进程启用 --event-plan，并在四个宿主命令中传入同一份 --event-plan PLAN.json。sourceSha256 按实际歌曲文件字节计算。at 是已有音高点相对于片段的 tick 位置，音素边界为 48 kHz 绝对帧。--first-check 提供可用的 moves 和 pitchEdit 结果。输入有变时重新检查。边界 tick 与检查时不符则拒绝接收。Windows 示例确认仅指定声部的 PCM 改变，重合成完全一致，歌曲文件保持原样。

首次合成时将 BASE、REVIEW、WINDOW 展开为上述位置参数。按输出顺序列出声部 ID 与初始响应中的音源别名。宿主保留输入，通过自己的连接发送 --first-preflight 和 --first-render 输出的单行 UTF-8 数据，并保存各次请求和回复。若 --first-check 返回的 supported 为 false，请查看 checks 并停止合成。票号使用递增的正安全整数，位置使用 48 kHz 绝对帧。--first-accept 正常退出后生成 voices.json、编号的 OSTFPCM1 和 state.json。另存输出的 SHA-256 用于重合成。容量限制与重合成相同。Windows x64 Node/CPython 测试无需已存音频，替换下声部歌手后主旋律完全一致。未验证商业宿主或听感。

用于离线精确还原已确认的演唱。宿主保管可信状态摘要、最新初始响应和唯一的正安全整数票号，通过自己的连接原样发送一行 UTF-8 请求。接收时确认票号仍有效，若引擎变化请更新初始响应。接收端重建请求并验证回复后，才创建目录写入分声部 OSTFPCM1。歌曲、状态和初始响应各限 1 MiB，请求 4 MiB，回复 32 MiB。仅退出码为 0 时使用结果。Windows x64 的 Node 与 CPython 精确还原三个声部，拒绝起点变化、旧票号、PCM 改动、路由消失与音库版本不符。不同演唱需重新确认。

若 DAW 已取得 offline-cast-worker/1 初始响应，--greeting 可读取一个不超过 1 MiB 的 JSON 对象，无需启动工作进程。source=snapshot 仅代表采集时刻，合成前应刷新。source=worker 使用当前响应。checked 为 false 时不返回 ready。code 区分 worker-unavailable、worker-exit、worker-timeout（30 秒）以及读取或兼容性错误。发生 binding-mismatch 时检查 fields 和 versions 中 singer、model、voicebank 的 required 与 offered。Windows 测试使用实际音库文件版本变更和模拟模型元数据。未测试模型音频或超时。

在音频线程外运行 --inspect，即使退出码为 0 也要检查 JSON 各字段。playback.verified 核对已批准的归档和保存的 PCM。不指定 --worker 时无需 Python，未检查重合成。仅使用可信的本地参数。ready 根据工作进程初始响应核对歌曲、配置及声部分配，不执行合成。检查异常记录在 error，参数缺失或状态文件无法读取时可能没有 JSON。独立进程测试中，缺少两个音库时拒绝重合成，--stored 读取的三个声部完全一致。恢复音库后重合成也完全一致。

renderWindows 接受一次 read 范围内的 1 至 64 个连续区间长度，单位为宿主帧。使用同一工作进程和递增请求号串行发送。部分或全部音源恢复时丢弃分段结果，对整个范围的所有声部仅重试一次。若有新的音源缺失，即使同时恢复其他音源，也需将 retryOnBankLoss 设为 true 才能重试。两段使用存档时须来自同一个已确认的 OSTFP。再次切换、编辑版本过期、时间或 PCM 不符都会拒绝整组。稳定时直接拼接。提交整组播放前也请确认编辑版本未变。

可选初始应答 hybridPreview 列出已注册的文件音源，包括启动时缺失的音源。项目摘要须与宿主独立确认的值匹配。/3 至 /5 的 prepareSeek 即使启动时音源齐全，也能逐次检查并切换到缺失声部的存档。拒绝内容不符的文件、未注册音源或替换内置歌手。旧版初始应答沿用启动时的判断。Windows x64 的 /5 测试在同一进程的离线请求之间更换音源，未验证连续播放是否中断。

/3 至 /5 的 prepareSeek 需要原始文件字节、当前工作进程的初始应答和递增请求号。仅在已注册且摘要匹配的音源缺失时使用对应声部的存档。保持同一工作进程并启用 --reuse-hybrid 可复用未变的音频。accept 对照存档区间核对身份、时间和音频。/5 在 44.1、48、96 kHz 下跳转七次，包括回退和最后一帧，双声部均与完整合成一致。命令行每次启动新进程。

在控制线程中用 openStoredCast 核对已确认的 OSTFP、状态和原试听音频摘要。修改后请重新打开。read 按 44100、48000 或 96000 Hz 的宿主绝对帧位置和长度读取，每次按保存的声部顺序返回新的 48 kHz 缓冲区。插值所需的末尾采样也须在 [firstFrame, endFrame) 内。较短声部在混音范围内补零。拒绝越界、源音频超过 2880000 帧或各声部合计超过 11520000 帧的请求。Windows x64 CLAP 在三种采样率下的分段与完整播放均一致。

已复核的音高编辑以 /5 保存控制点和时间回执。未编辑音高时仍使用 /4。宿主另存原始文件和可信状态摘要。恢复时要求相同的编辑能力、歌手绑定和预检结果。时间或 PCM 不符时拒绝。用 bake_preview.mjs 将 /5 写入新 OSTFP 时需备齐音源并核对音高时间。分别确认状态和项目摘要后，--stored 仅需 Node 和编译好的 TypeScript 读取器。已注册音源缺失时，--on-missing-bank 使用双声部存档。--hybrid-preview 重新合成可用声部并与存档核对。三条路径在 48 kHz 下每个声部均匹配 5000 帧。独立 Node 进程复现了两个声部各 39000 帧，原文件未变。

单点编辑保留 /1。使用 --pin-profile --event-plan 确认 /2 后，可基于同一源文件摘要跨声部试听 1 至 64 个不同的已有控制点。使用片段内 tick 和 ±2400 音分以内的有限值。旧值不符、重复点或仅因速度变化生成的插值点都会导致整批拒绝。用 scoreEditRequest 和 save_cast_events.py 另存为独立 .ostf，再用 reopenScorePreflight 复核。重新合成的两个声部各 39000 帧均与试听一致。不直接编辑 OSTFP。

使用 scoreEditRequest 和 save_cast_events.py 将试听的音高写入新的独立文件。moves 为空时仅修改音高点。同时移动音素边界时，两项检查都通过才创建文件，只替换目标值与相关音素的起点和时长。不覆盖现有文件。重新打开时保留宿主语言表并再次预检，不重复应用编辑。Windows x64 上两个声部各 231480 帧一致，另一个示例保留了 X-SAMPA 和未知小数字段的原始字节。不直接修改 OSTFP。

本地试听可按片段内 tick 修改一个已有的音高点。新旧值均为 ±2400 音分以内的有限数，原值及文件摘要必须匹配。可同时调整音素边界。接收端对照预检结果核对绝对帧位置、歌曲 tick 和插值方式。使用 /5 恢复音高编辑。Windows x64 上重新合成主声部并复用低声部，CLAP 输出与直接编辑后合成一致。基频通过第 57000 帧附近 40 毫秒的归一化自相关估算。对比 WAV 使用固定增益、两端 10 毫秒淡化及 350 毫秒间隔。未评价听感。

使用 /4 恢复已预检的本地合成、可选的语言表和音素时刻编辑。请分别保留不超过 1 MiB 的 JSON 原始字节与摘要。需要原文件、本地音源、相同设置及 --pin-profile --preflight。若原请求使用 --event-plan，即使未移动边界也要保留此选项。合成前会重新核对，宿主验证返回的边界、请求标识和 PCM 摘要。更改语言表后需重新预检。导出 /4 时，bake_preview.mjs 会在合成前核对语言表及引擎预检结果。项目包含原文件及带语言表的完整状态，请单独批准项目摘要。--stored 无需 Python 或音源，--on-missing-bank 在打开时若缺少已注册音源则恢复全部声部。/4 的 --hybrid-preview 仅回放已注册但音源缺失的声部。将批准的项目摘要作为 approvedPreview 传入。重新合成或使用缓存前，结合现有音源的实时查询结果和缺失音源已批准的能力信息，核对语言表与协商摘要。完整比对重新合成的声部。宿主校验状态、来源、请求的音素时刻及两个 PCM 摘要。即便 PCM 相同，事件计划不同也会被拒绝。表中容量来自 Windows x64 的单个测试。

`await recovery.cancel()` · 取消本次恢复中正在启动的进程并等待清理。通过 open(args, signal) 传递取消信号。新选择通过验证或再次启动时会取消上次启动。hub.close() 等待所有待处理启动完成清理。迟到进程将被关闭。启动等待受时限约束。等待期间的关闭错误通过 AggregateError 报告。已连接的进程仍由主机管理。

`await recovery.launch(open, timeoutMs = 180000)` · 异步启动时限为1至2147483647毫秒。超时返回 OSTF_BANK_STARTUP_TIMEOUT 并发出取消信号，可重试。启动器负责停止子进程。通过 error.cleanup 单独查看 closed、rejected 或 close-failed。若启动器一直未响应，该通知会一直等待。同步阻塞、合成和关闭不在时限内。

`await recovery.launch(open)` · 就绪后 open(args, signal) 返回具备 hello、exchange 和 close 的新进程。启动时音源消失会关闭进程并以 missing 模式返回 remaining。保留验证过的音频，只重新指定缺失文件。不匹配或被新选择取代的进程会被关闭并拒绝。connected 模式下主机负责关闭进程。

`recovery.stage(locations) → {args, remaining, ready}` · 传入一组或多组摘要及路径。每次重新检查所有已选文件，失败时保留上次选择。args 包含全部已核验注册参数。remaining 仍有缺失音源时使用已核验的 OSTFP 音频，ready 为 true 后再重连。

`hub.bankRecovery(nextHello, stateBytes, statePin, scoreBytes)` · banks 按 SHA-256 合并缺失音源。uses 列出声部、路由和歌手。在音频线程外调用 registrations(locations)，为每个摘要提供一个主机绝对路径。核验本地共振峰音源（最多16384字节）后仅返回缺失路由的 --bank 参数。重连或关闭后计划失效。

`await hub.fallback(nextHello, stateBytes, statePin, scoreBytes, archive?)` · 只接受与保存摘要匹配的音源缺失，拒绝其他启动信息变化。省略 archive 时以 missing 模式列出声部、路由、歌手和音源。提供验证过的句柄和项目摘要后，stored 模式返回已保存区间的全部声部，不包含待确认修改。重连或关闭后 isCurrent() 失效。请另行检查当前所选版本。

`await hub.reconnect(nextHello, nextExchange)` · 通信故障后传入新进程的启动信息和新的通信函数。启动信息必须完全相同。等待失败的请求结束后，保留已打开的编辑器并延续票号。不会自动重发，请明确提交当前选择。启动信息变化时需新建连接并重新预检。主机管理新旧两个进程。已测试预检期间和合成响应前的断线。

`openRecoveringReceiver(python, routes)` · 仅限离线内存接收，不能重放设备输出或持久写入。串行调用 publish(queue, rateHz, first, count)。传输或提交中断开后等待进程退出，仅在区间仍有效时重发原包。两个阶段合计最多重试一次。暂存回执未经验证时，队首保留至失效。按声部核对 active.planes，recovered 表示已重试。跳转或关闭会取消恢复。失败时队首可能已消耗，请重新打开并定位。

`openReceiver(python, routes)` · 每个播放端使用一个常驻进程，串行发送指令。stage 成功后消耗队首。commit 同时切换全部声部，discard 只丢弃候选，两者都需要一次性凭据。current 按声部顺序返回已确认的 PCM 哈希。跳转或重连后，恢复前用 clear 清空两者。提交中跳转时旧数据可能短暂保留到清除完成。无设备输出。超时10秒后重新启动并定位。

`queue.deliver(rateHz, first, count, prepare)` · 离线示例。prepare(packet) 按 voices 顺序逐声部暂存，返回包含换行符在内的全部字节的 {id, sha256}（小写十六进制）。收到时不播放。同一队列位置仅允许一次在途传输。失败时可重试。跳转、关闭或重连后旧响应失效。宿主设置时限，仅采用有效 ID 并丢弃其余副本。Python 示例按参数中的声部 ID 顺序检查标准输入，输出回执且不保留音频。

`result.createQueue()` · 使用保存音频时，在控制线程为每个播放端创建独立队列。seek(rateHz, first[, loopStart, loopEnd]) 验证成功后即使位置相同也会重置。enqueue(count) 返回 nextFrame。最多缓存64块，所有声部合计11520000个采样。take(rateHz, first, count) 在队列为空或队首不匹配时抛出异常且不出队。跳转、close() 或重连会使已取出的块失效，传送前请检查 block.isCurrent()。已传送的音频由宿主清除。

`result.readLoop(rateHz, first, count, loopStart, loopEnd)` · 按44100、48000或96000 Hz的播放帧指定，从 [loopStart, loopEnd) 内开始。整个循环及插值所需的相邻采样都必须可用。下次从 nextFrame 继续。wraps 包含恰好到达终点时的折返。pcmF32LE 每个声部含 count 个采样。每次最多2880000帧、所有声部合计11520000个输出采样，仍受源音频限制。未做交叉淡化，边界可能有咔嗒声。

`result.readTransport(rateHz, first, count)` · 以44100、48000或96000 Hz的绝对帧指定播放位置。pcmF32LE 按声部ID返回 count 个单声道 float32 采样。source 包含48 kHz的 start、frames 和插值所需相邻采样的 OSTFPCM1 数据包。保存范围为48 kHz的 [firstFrame, endFrame)。越界或失效后拒绝读取。使用前检查 block.isCurrent()。内存分配与线性插值在控制线程执行。

`editor.runWithFallback(take, order, change, archive, held?)` · 只有合成超过设定时限的编辑器可收到 stored。已验证的 OSTFP 句柄必须与上一确认状态和批准的项目一致。保存的歌手配置不含待确认修改。预检失败、排队请求和批准信息不符都会报错。重连、取消或关闭会使保存播放失效。重新合成需再次提交修改。

`createSharedSingerWorker(hello, exchangeOne, lastTicket = 0, limits?)` · 独占一个串行进程的通信，传入最后使用的票号（默认0）。每个编辑器提供 run(take, order, change, held?)、cancel() 和 close()。取消时跳过尚未发送的请求，已发送的请求先读完响应再继续。通信失败或票号不符时需重新连接。await hub.close() 等待未完成的通信。可选 limits 必须提供两个1至2147483647毫秒的整数。发送时开始计时。超时会向 exchangeOne(job, signal) 发出取消信号。OSTF_SINGER_TIMEOUT 包含 phase、ticket 和 timeoutMs。即使原编辑器已取消，排队请求也会失败且不自动重发。主机应结束进程并重连。省略时沿用单参数调用，由主机负责超时。无法中断同步阻塞。

`session.run(take, voiceOrder, hello, change, nextTicket, exchange, held?)` · 每个编辑器复用一个会话。新选择通过本地验证后会取消上一次预检、合成或全量重试。使用递增票号，按票号分发响应或使用独立进程。即使通信函数忽略 AbortSignal，迟到响应也会被丢弃。应用前检查 isCurrent()。cancel() 使选择失效。主机负责关闭进程。

`trial.render(report, nextTicket, exchange, held?)` · 传入票号分配函数和通信函数。仅在发送后引用条目丢失时用新票号和原编辑内容重新请求全部声部一次。内容变化、引用错误或通信故障会报错。保留返回的数据包供下次切换使用。held 和 packets 共用同一 Map。

`trial.prepare(report, renderTicket, held?)` · 启用 --state-reuse 且支持 ostfpcm1-sha256/1 时，只复用可选 Map 中未变的声部。保留引用的包直到验收和保存结束。不支持或无对应条目时请求完整数据。发送后引用包丢失或变化会被拒绝，请换新票号并省略 held 重试。双声部90000帧的响应重新序列化为 JSON 后从487549字节降至247591字节。未测合成耗时。

`prepareSingerAudition(take, voiceOrder, hello, ticket, change)` · 使用下述相同的 change。prepare(report, renderTicket) 保留原区间并拒绝音高点和音素边界的时间变化。仅当其他声部逐字节一致时，accept(reply) 才返回声部数据包 Map。用于输出可重复的离线引擎。失败时保留原结果。

`prepareSingerPreflight(take, voiceOrder, hello, ticket, change)` · 对已确认的本地结果 {request, reply, held?}，传入当前选择、新路由及绑定和新歌手的语言表。返回整个曲谱的预检请求。过期票号、路由变化或绑定不符会抛出异常。接受新结果前保留原结果。双声部测试把英语 A 与西班牙语 s 的边界移至第103500帧，仅切换主声部。

使用 --preflight --pin-profile 时，宿主可以通过 languagePolicies 为全部声部声明各语言的 IPA 表。歌手绑定、语言标签和音素均需完全匹配。未声明时为 not-declared，语言不明确时返回 unresolved-language。只检查已提交的事件。prepareReviewedCast 需保留原表，修改或移除后需重新检查。/1–/3 无法保留此表，因此拒绝保存带表状态。测试的五个标签不代表已验证歌手语言能力或听感。

同时启用 --pin-profile 与 --preflight 后，检查通过时会返回 castReview。保留候选请求，按区间使用新票号并原样发送两个摘要。工作进程核对配声、文件摘要、合成配置和音素边界，在合成前重新计算协商摘要。接收方核对回传值。编辑后需重新检查。该信息不能用作签名或授权替换为存档音频。Windows x64 上两个声部重叠的 4000 帧均一致。模拟引擎信息变更后，在复用缓存前停止。

切换歌手前协商 --preflight，发送候选配声和整个文件，不传 start、frames 或音频缓存引用。可选的音素边界调整需 --event-plan。标记转换失败时不检查时刻，unchecked 表示尚未检查。缺少本地音源时返回错误，不改用存档。Windows x64 上 Python 的两次 IPA 检查共查询能力三次、合成零次。Node 验证了表中 X-SAMPA 示例，拒绝候选歌手后合成的双声部 5000 帧与新进程一致。仅检查提交的音素，不保证整种语言的支持、音质或后续合成成功。

要在不改写原文件的情况下重听音素时刻调整，请分别保存 /3 工作状态和可信摘要。它记录相邻音素边界、对应的 tick、合成请求标识和 PCM 摘要。需要原文件、相同音源与配置及 --event-plan。重复边界、tick 或音频不一致都会被拒绝。若要在缺少音源时播放 /3，请先在有音源的主机运行 bake_preview.mjs。它核对时刻并回读验证后才创建新文件，其中含原文件及完整试听状态。请独立批准输出的摘要。接收端用 --stored 核对两个摘要、请求标识及 PCM，无需 Python。打开 /3 时若已注册音源缺失，--on-missing-bank 恢复所有声部，--hybrid-preview 仅回放缺失声部。混合模式使用 --pin-profile --event-plan --hybrid --fallback，并将已批准的 OSTFP SHA-256 作为 approvedPreview 传给 restoreCastState。回传的 previewSha256 用于核对试听状态。X-SAMPA 示例中低声部音源缺失与恢复后双声部 PCM 均一致。/1 和 /2 不变。IPA 和 X-SAMPA M/s 两例重启后双声部均一致。

在 --profiled-state 后指定 host.exe 和 voice.clap 所在目录可复现上表。Windows x64 的 CLAP 参考宿主在跳转后及音源恢复又丢失后播放带配置的混合双声部。以 1、257、512 帧为块，全曲定位与单独区间的输出完全一致。误差以线性插值为基准。额外的插值采样不增加播放时长。另用恢复的音频和换过低声部歌手的音频进行双线程测试，验证按时、延迟和取消切换。合成为离线操作。

bake_cast.py 使用与工作进程相同的本地参数。每个文件指定一次 --bank。--smooth-pickup-s 和 --anchor-pickup-s 至多选一项。检查新 OSTFP 后再批准输出的 SHA-256。assets/edits.json 仅含 renderProfile（按键排序的紧凑 UTF-8 JSON），与第 2 版状态核对。旧版 {} 仅适用于默认设置。同时使用 --pin-profile 和 --fallback 时，存档配置必须一致，并用摘要注册缺失的音源。--hybrid 仅回放缺失声部，逐一比对重新合成的完整声部与已批准的 PCM。--reuse-hybrid 在跳转后复用已验证的合成结果。上图依次为跳转、音源恢复及再次缺失。区间外一个字节的变化也会在写入缓存前被拒绝。Windows x64 上 48 kHz 双声部的 231480 帧和中间 5001 帧一致。未评价听感。

使用 --pin-profile 时，missingBankPins 仅报告缺失的已注册音源别名和预期 SHA-256，不发送文件路径。inspectCastState 核对状态、文件和配置后逐声部诊断。local 表示连接时匹配，不保证合成成功。--on-missing-bank 将诊断写入标准错误，优先重新合成。仅当第 2 至 4 版状态中已注册音源缺失且摘要匹配时，才验证已确认的 OSTFP 并整组恢复。合成失败、版本或摘要不符、未注册时不自动切换。

主机状态第 2 版新增 castSha256 和 requestIds。使用含原始空白的配声 JSON，并单独保留两份可信摘要。在控制线程明确选择重新合成或播放。播放需已确认的 offline-cast OSTFP，含覆盖所存区间的独立声部且无额外编辑。只有混音或合成标识不符时拒绝。第 1 版仍仅支持重新合成。升级时用原配声字节重新保存已核验的本地合成结果。不会修改 OSTF 或 OSTFP。

主机示例保存一个已完成且无待处理编辑的本地合成区间。保留 UTF-8 JSON 原始字节（最大 1 MiB），可信摘要由主机另存。无需保存 PCM 或启动命令。重启时提供相同的原始文件、合成配置和音源。仅当全部声部的数据包摘要一致时，accept 才返回整组，否则需重新核实合成结果。新目录下的编号文件是按 voices.json 排序的完整 OSTFPCM1 数据包。OSTF 模式及 SDK ABI 不变。

本地 --pin-profile 要求每次请求携带 renderProfile，成功响应原样返回。与 job.cast 配对另存，重连时先与新进程的声明核对，再使用已保存的值发送请求。四个字段为 format、engineId、engineSha256（continuous.py 原始字节的 SHA-256）和 settingsId（先行辅音与鼻音连接设置）。标识只做比较。未涵盖运行环境及依赖版本，匹配本身不能保证音频完全相同。省略此选项时保留原通信方式。

本地单独指定 --smooth-pickup-s，适用于前段有声增益大于 0.9 且结束于音符起点的 IPA /s/。脉冲和噪声以音符起点为基准，辅音越短保留的前音、共鸣和功率状态越多，达到 40 毫秒后不再保留。原 80 毫秒模式和默认行为仍可选。四个片段固定增益，两端淡化 10 毫秒。60 BPM 下移动一 tick 后新模式仅辅音改变，后续元音完全一致。未评价听感。

本地试验选项 --anchor-pickup-s 使用独立引擎标识。若 IPA 的 /s/ 进入时有声增益大于 0.9、持续至少 80 毫秒且在所属音符起点结束，则在该处重新启动激励，按 80 毫秒的衰减计算功率参考。本例仅编辑区间变化，下声部不变。重开时使用相同选项。短于阈值时沿用原处理，跨阈值编辑可能影响后续声音。未评价听感。

可选目录保存 CLAP 输出的三份单位增益主声部及 measurements.json。第二段延后辅音，第三段在此基础上修改元音。表中为从首个差异到最后一个差异之后的左闭右开区间。辅音时间变化影响后续音符，下声部不变。两份对比文件均截取 [84000,156000)，两端淡化 10 毫秒，间隔 350 毫秒。comparison.wav 使用固定增益，matched.wav 衰减到最低片段 RMS，量化后误差小于 0.001 dB。未评估感知响度或自然度。

启动时启用 --event-plan，并指定 eventPlan.format 进行本地试听。省略 moves 可查看原始发音。同一声部相邻音素的边界使用从曲首计算的 48 kHz 绝对帧。原位置须匹配，目标须精确对应一个 tick。每次发送原始文件字节与对应的配音校验值，拼接的各区间需使用相同修改。进程不保存编辑。音源缺失时另行请求保存的歌声，并省略 eventPlan。

在控制线程上仅保存相邻音素的共同边界。核对原始字节的 sourceSha256 和 48 kHz 精确位置后，创建独立新文件（每个文件最多 1 MiB），只替换有变动的 start 和 duration。拒绝过期编辑、无法精确对应 tick 的位置和已有目标。将标准输出的 resultSha256 与新文件核对后重新绑定 cast。重开时移除 moves，另行验证已存音频。不会改写 OSTFP。

主机保留试听数据时调用 reopenCast。它根据可信本地写入程序的回执核对新旧摘要、全部移动和新进程提供的完整音源绑定。音源缺失或变化时停止。返回同一区间的新请求，不携带旧 PCM 或差分引用。可将 job.cast 与新文件一起保存。

按 unitId 关联 lyricUnits 中的显示歌词、发音歌词和音素表记。alphabet 和 symbol 保留原始表记，requestedIPA 为合成输入。手动修改的元音没有匹配语言时 language 为 null。startFrame 和 endFrame 为绝对位置，offsetFrames 和 frameCount 为返回区间内的偏移和长度。noteOffsetFrames 为负表示提前发音。scorePitchSegments 为区间内的目标音高（音分），并非实测值。eventPlan.moves 提供 actualFrame 和 toTick。波形变化可延伸到所编辑音素之外。

双方协商 patchRanges 后，可按长度从大到小省略最多 63 个连续相同且至少 64 帧的间隔，仅在响应变小时附加 ranges。它包含按升序排列、彼此留有间隔的 2 至 64 个绝对半开区间，首尾与补丁边界一致。pcm 只解码一次，按顺序每帧读取两个字节，空隙用已验证的原音频填充。验证展开后的 stem-patch/1 和完整数据包后才返回所有声部。没有 ranges 时仍用单段。含休止和变速的两处编辑测试中，两个声部均与独立完整合成一致。

本地合成编辑时，在发送前用 patchBases 为 knownStates 中需要差分的声部提供上次请求 ID。匹配后从首个差异至最后一个差异发送单段数据，包含中间相同部分。按绝对帧定位，终点不含在内。头部校验原始 PCM，packetSha256 校验重建的完整 OSTFPCM1。每个声部只返回 state、stateSha256 或 statePatch 之一。基准缺失、不匹配、请求超过 32 秒或差分不节省字节时，完整发送已改变的声部。若数据损坏则拒绝整组，换新 ticket 并省略这两个字段重试。

启用 --state-reuse 并检查启动响应后才发送 knownStates。按声部 ID 提供包含头部的完整 OSTFPCM1 二进制包的 SHA-256，使用 64 位小写十六进制。本地合成时仅匹配的声部用 stateSha256 替代 state，与合成缓存模式无关。接收端重新核对保留的字节并返回副本。失败时保留原声部组。缓存过期时更换 ticket 并省略 knownStates 重试。保存和混合响应始终发送完整包。表中响应字节数不含换行符，未测合成速度。

在控制线程按 48 kHz 拼接相邻合成区间，再转换播放采样率。分开播放会在末端向零插值。图中分别将分段播放之和及拼接播放与完整播放比较。两个声部的 PCM 均一致，CLAP 播放比较使用主旋律。按 ticket 递增顺序传入主机保留的原始请求和响应，使用同一进程、乐谱、配音及每声部的 requestId。提供绝对起始帧与总帧数。缺口、重叠、覆盖不足、未批准的保存音频、来源或身份变化均抛出异常。失败时保留原声部组。最多 60 秒，所有声部合计不超过 11,520,000 帧。

宿主注册已核验的本地音源，为每个声部选择路由。每个会话使用一个后台进程。每次编辑发送一行 JSON，包含原文件的 base64、SHA-256、完整分配和递增票号。应用整组音频前，检查身份和 48 kHz 绝对帧区间。出错时保留原音频。Windows x64 实测仅重新合成更换音源的声部，核对了每声部中途 9600 帧、五种拒绝情况及停止播放时的 CLAP 切换。未验证商业 DAW、实时合成或听感。
