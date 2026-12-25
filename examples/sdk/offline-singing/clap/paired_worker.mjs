import {storedVoicePolicy} from "../stored_voice_policy.mjs";

// Offline Node host example for a dedicated, host-spawned JSON-lines child.
// Takes ownership of its three pipes and process lifetime. Never reuse a
// partially consumed stream for another pair, even after a protocol error.
export async function openPairedWorker(child,timeoutMs=180000,startupSignal) {
  const {hello,exchange,close}=await openLineWorker(child,timeoutMs,startupSignal,timeoutMs);
  return {hello,exchange,close};
}

async function openLineWorker(child,timeoutMs,startupSignal,closeTimeoutMs,requestPhase="pair") {
  let busy=false,closed=false,failure,diagnostic="",tail=Buffer.alloc(0);
  const exit=new Promise(resolve=>child.once("close",(code,signal)=>resolve({code,signal})));
  const lost=message=>Object.assign(Error(message),{code:"OSTF_TRANSPORT_LOST"});
  function deadline(phase,limitMs,replies,requests) {
    return setTimeout(()=>{
      const error=Object.assign(lost("worker timeout: "+phase),{
        reason:"timeout",phase,limitMs,received:replies.length,
        pendingTickets:requests.slice(replies.length).map(q=>q.ticket)
      });
      stop(error);
    },limitMs);
  }
  function stop(error) {
    if (failure) return;
    failure=error;
    if (child.exitCode===null && child.signalCode===null && !child.killed) child.kill();
    // A paused async iterator can still own an unread second packet. On
    // terminal failure no more bytes can be accepted. Release all three
    // pipes before waiting for the child close event on Windows.
    child.stdin.destroy();
    child.stdout.destroy();
    child.stderr.destroy();
  }
  child.on("error",stop);
  child.stdin.on("error",()=>stop(lost("worker input closed")));
  child.stderr.on("data",data=>{ diagnostic=(diagnostic+data).slice(-4096); });
  child.stderr.on("error",stop);
  const chunks=child.stdout[Symbol.asyncIterator]();
  const decoder=new TextDecoder("utf-8",{fatal:true});
  async function read() {
    const parts=[];
    let length=0;
    for (;;) {
      if (!tail.length) {
        const chunk=await chunks.next();
        if (chunk.done) {
          await exit;
          throw failure??lost(diagnostic || "worker closed before reply");
        }
        tail=chunk.value;
      }
      const end=tail.indexOf(10);
      const part=end<0?tail:tail.subarray(0,end);
      length+=part.length;
      if (length>8*1024*1024) throw Error("oversized worker reply");
      parts.push(part);
      tail=end<0?Buffer.alloc(0):tail.subarray(end+1);
      if (end>=0) return JSON.parse(decoder.decode(Buffer.concat(parts,length)));
    }
  }
  async function receive(requests,secondReplyTimeoutMs,{signal,onFirstReply}={}) {
    if (busy || closed || failure) throw Error("worker unavailable");
    const replies=[];
    const progress=()=>({received:replies.length,pendingTickets:(requests??[]).slice(replies.length).map(q=>q.ticket)});
    const cancellation=()=>Object.assign(Error("worker cancelled"),{name:"AbortError",...progress()});
    const abort=()=>stop(cancellation());
    // Before dispatch nothing has entered the pipe. Keep the worker usable.
    if (requests && signal?.aborted) throw cancellation();
    signal?.addEventListener("abort",abort,{once:true});
    busy=true;
    const timer=deadline(requests?requestPhase:"hello",timeoutMs,replies,requests??[]);
    let secondTimer;
    try {
      if (!requests) {
        if (signal?.aborted) throw cancellation();
        const greeting=await read();
        if (failure) throw failure;
        return greeting;
      }
      const lines=requests.map(q=>JSON.stringify(q)+"\n");
      if (lines.some(line=>Buffer.byteLength(line)>4*1024*1024)) throw Error("oversized worker request");
      child.stdin.write(lines.join(""));
      for (const request of requests) {
        const reply=await read();
        if (reply?.ticket!==request.ticket) throw Error("unexpected worker ticket");
        if (failure) throw failure;
        replies.push(reply);
        // A partial line must not extend either deadline.
        if (replies.length===1) {
          if (secondReplyTimeoutMs!==undefined)
            secondTimer=deadline("second-reply",secondReplyTimeoutMs,replies,requests);
          // Progress is a ticket snapshot only. Never expose a partial PCM pair.
          onFirstReply?.(progress());
          if (failure) throw failure;
        }
      }
      if (failure) throw failure;
      return replies;
    } catch (error) {
      stop(error);
      await exit;
      throw failure;
    } finally {
      clearTimeout(timer);
      signal?.removeEventListener("abort",abort);
      clearTimeout(secondTimer);
      busy=false;
    }
  }
  // The child is already running. Even a cancelled or invalid launch must
  // release it before the next preview may take ownership of the slot.
  if (!Number.isSafeInteger(timeoutMs) || timeoutMs<1 || timeoutMs>2147483647 ||
      (startupSignal!==undefined && !(startupSignal instanceof AbortSignal))) {
    stop(Error(startupSignal!==undefined && !(startupSignal instanceof AbortSignal) ?
      "invalid startup signal" : "invalid worker timeout"));
    await exit;
    throw failure;
  }
  const hello=await receive(undefined,undefined,{signal:startupSignal});
  return {hello,async single(request,signal) {
    const [reply]=await receive([request],undefined,{signal});
    return reply;
  },async exchange(requests,secondReplyTimeoutMs,controls={}) {
    if (!controls || typeof controls!=="object" || Array.isArray(controls) ||
        Object.keys(controls).some(k=>k!=="signal" && k!=="onFirstReply") ||
        (controls.signal!==undefined && !(controls.signal instanceof AbortSignal)) ||
        (controls.onFirstReply!==undefined && typeof controls.onFirstReply!=="function"))
      throw Error("invalid worker controls");
    if (secondReplyTimeoutMs!==undefined && (!Number.isSafeInteger(secondReplyTimeoutMs) ||
        secondReplyTimeoutMs<1 || secondReplyTimeoutMs>2147483647))
      throw Error("invalid second reply timeout");
    if (!Array.isArray(requests) || requests.length!==2 ||
        !requests.every(q=>Number.isSafeInteger(q?.ticket)) || requests[0].ticket>=requests[1].ticket)
      throw Error("expected two ordered worker requests");
    return receive(structuredClone(requests),secondReplyTimeoutMs,controls);
  },async close() {
    if (!closed) {
      closed=true;
      if (busy) stop(Object.assign(Error("worker cancelled"),{name:"AbortError"}));
      else if (!failure) child.stdin.end();
    }
    const timer=deadline("close",closeTimeoutMs,[],[]);
    try {
      const result=await exit;
      if (failure?.phase==="close") throw failure;
      if (!failure && result.code!==0) throw Error(diagnostic || "worker exit failed");
      return result;
    } finally { clearTimeout(timer); }
  }};
}

// One persistent, host-spawned connection for a window destination. Ticket
// ownership, transport failures and shutdown are private to this child.
export async function openWindowWorker(child,timeoutMs=180000,startupSignal) {
  const worker=await openLineWorker(child,timeoutMs,startupSignal,5000,"window");
  let issued=0, sent=0, busy=false, closing;
  function close() {
    return closing??=worker.close();
  }
  return Object.freeze({
    hello:worker.hello,close,
    nextTicket() {
      if (closing) throw Error("cast: closed window worker");
      return ++issued;
    },
    async exchange(request) {
      if (closing || busy) throw Error("cast: window worker unavailable");
      if (!Number.isSafeInteger(request?.ticket) || request.ticket!==issued || issued<=sent)
        throw Error("cast: unissued or stale window ticket");
      const snapshot=structuredClone(request);
      busy=true;
      sent=issued;
      try {
        const reply=await worker.single(snapshot);
        if (reply.protocol!==snapshot.protocol) throw Error("cast: mismatched window protocol");
        return reply;
      } catch (error) {
        await close().catch(()=>{});
        throw error;
      } finally {
        busy=false;
      }
    }
  });
}

// Dedicated offline export. A transport retry starts from the original DAW
// interval, never from a prefix of an abandoned worker's output.
export async function renderWindowGroup(handle,score,launch,rateHz,first,counts,
    {timeoutMs=180000,reconnect=false,retryOnBankLoss=false,storedVoiceIds,signal}={}) {
  if (!Buffer.isBuffer(score) || typeof launch!=="function" ||
      typeof handle?.renderWindowsWithReceipts!=="function" ||
      !Number.isSafeInteger(timeoutMs) || timeoutMs<1 || timeoutMs>2147483647 ||
      typeof reconnect!=="boolean" || typeof retryOnBankLoss!=="boolean" ||
      (signal!==undefined && !(signal instanceof AbortSignal)))
    throw Error("invalid window worker options");
  const policy=storedVoicePolicy(storedVoiceIds);
  const source=Buffer.from(score), sizes=structuredClone(counts);
  let ticket=0, recovery=null, initialBanks=null;
  // A replacement may advertise a different set of available files.
  // Permission to restart alone must not authorize a new stored source.
  function checkBanks(request,hello) {
    if (!request.cast?.voices) return;
    const banks=Object.entries(request.cast.voices).map(([voiceId,{route}])=>({
      voiceId,route,status:Object.hasOwn(hello.missingBankPins??{},route)?"missing":"available"
    }));
    policy.checkStored(banks,v=>v.status==="missing");
    if (!recovery) {
      initialBanks??=banks;
      return;
    }
    const changes=[];
    for (const {voiceId,route,status} of banks) {
      const from=initialBanks?.find(v=>v.voiceId===voiceId && v.route===route)?.status??"unknown";
      if (from!==status) changes.push({voiceId,route,from,to:status});
    }
    if (!retryOnBankLoss && changes.some(v=>v.to==="missing"))
      throw Error("cast: bank loss on reconnect requires opt-in");
    if (changes.length) recovery.bankChanges=changes;
  }
  for (;;) {
    signal?.throwIfAborted();
    const child=launch();
    try {
      const worker=await openLineWorker(child,timeoutMs,signal,5000,"window");
      let result;
      try {
        result=await handle.renderWindowsWithReceipts(source,worker.hello,rateHz,first,sizes,{
          retryOnBankLoss,storedVoiceIds:policy.ids,isCurrent:()=>!signal?.aborted,nextTicket:()=>++ticket,
          exchange(request) {
            checkBanks(request,worker.hello);
            return worker.single(request,signal);
          }
        });
      } finally {
        await worker.close();
      }
      signal?.throwIfAborted();
      if (policy.ids) {
        if (!result.windows?.length) throw Error("cast: missing window receipts");
        for (const {receipt} of result.windows) policy.checkReceipt(receipt);
      }
      // A registered file can also disappear after the new greeting.
      // Inspect the verified sources before publishing any group.
      if (recovery && !retryOnBankLoss && result.windows?.some(({receipt})=>
        receipt.voices.some(v=>v.mode==="stored" && !initialBanks?.some(b=>
          b.voiceId===v.voiceId && b.route===v.route && b.status==="missing"))))
        throw Error("cast: bank loss on reconnect requires opt-in");
      return {...result,recovery};
    } catch (error) {
      signal?.throwIfAborted();
      // No recovery on protocol, archive, singer, or content errors.
      if (!reconnect || recovery || error.code!=="OSTF_TRANSPORT_LOST" ||
          error.phase==="close") throw error;
      recovery={reason:error.reason??"disconnected",phase:error.phase??(ticket?"window":"hello"),
        lastTicket:ticket};
    }
  }
}

// One host editor, one trusted registration snapshot. Keep the engine cache
// across a verified recall and subsequent auditions. Reopen for new resources.
export async function openRecoveryWorker(session,child,timeoutMs=180000,startupSignal) {
  const worker=await openLineWorker(child,timeoutMs,startupSignal,5000);
  let busy=false,closing;
  function close() {
    return closing??=worker.close();
  }
  async function run(ticket,options={}) {
    if (closing || busy) throw Error("recovery worker unavailable");
    if (!options || typeof options!=="object" || Array.isArray(options) ||
        Object.keys(options).some(k=>!["change","renderTicket","timeoutMs","keepOnBankMismatch",
          "keepOnPronunciationBlock"].includes(k)) ||
        [options.keepOnBankMismatch,options.keepOnPronunciationBlock].some(v=>v!==undefined && typeof v!=="boolean"))
      throw Error("invalid persistent recovery options");
    const {keepOnBankMismatch,keepOnPronunciationBlock,...controls}=options;
    busy=true;
    let sent=false,bankFailure,blockedTicket;
    try {
      const accepted=await session.recover(worker.hello,ticket,async (request,signal)=>{
        sent=true;
        const reply=await worker.single(request,signal);
        if (keepOnPronunciationBlock && request.preflight && reply.preflight===request.preflight &&
            reply.protocol===request.protocol && reply.supported===false && !("error" in reply) &&
            !("voices" in reply) && !("castReview" in reply)) blockedTicket=reply.ticket;
        if (keepOnBankMismatch && reply.protocol===request.protocol &&
            typeof reply.error==="string" && reply.error &&
            Object.keys(reply).every(k=>["protocol","ticket","error","diagnostics"].includes(k)) &&
            Array.isArray(reply.diagnostics) && reply.diagnostics.length &&
            reply.diagnostics.every(d=>d?.code==="bank-digest-mismatch" && Object.keys(d).length===2))
          bankFailure={ticket:reply.ticket,phase:request.preflight?"preflight":"response"};
        return reply;
      },controls);
      if (!accepted && sent) await close();
      return accepted;
    } catch (error) {
      // A complete, receiver-checked refusal has consumed exactly one reply.
      // Keep the failed attempt visible. Never retry or change a registration here.
      const context=error?.recovery;
      const mismatch=bankFailure && context?.phase===bankFailure.phase &&
        context.ticket===bankFailure.ticket && context.voices?.length &&
        context.voices.every(v=>v.status==="binding-mismatch");
      const blocked=blockedTicket!==undefined && context?.phase==="preflight" &&
        context.ticket===blockedTicket && context.voices?.length &&
        context.voices.every(v=>v.status==="pronunciation-blocked" &&
          error.checks?.[v.voiceId]?.diagnostics?.every(d=>["unsupported-language",
            "unsupported-language-phoneme","unresolved-language","unsupported-phoneme"].includes(d.code)));
      if (sent && !mismatch && !blocked) await close().catch(()=>{});
      throw error;
    } finally {
      busy=false;
    }
  }
  return Object.freeze({run,close});
}

// Dedicated recovery processes. The outer recovery session
// owns the startup and response clocks. The slot includes pipe/child cleanup.
export function createRecoveryRunner(session,closeTimeoutMs=5000) {
  if (!Number.isSafeInteger(closeTimeoutMs) || closeTimeoutMs<1 || closeTimeoutMs>2147483647)
    throw Error("invalid recovery close timeout");
  // recover() retires its previous attempt synchronously. Keep only the
  // current waiter, so cancelled launches never chain behind a slow exit.
  let occupied=false,waiting;
  function release() {
    occupied=false;
    waiting?.start();
  }
  function acquire(signal) {
    return new Promise((resolve,reject)=>{
      signal.throwIfAborted();
      function cancel() {
        waiting=undefined;
        reject(signal.reason);
      }
      function start() {
        signal.removeEventListener("abort",cancel);
        waiting=undefined;
        occupied=true;
        resolve();
      }
      if (!occupied) return start();
      if (waiting) throw Error("concurrent recovery waiters");
      waiting={start};
      signal.addEventListener("abort",cancel,{once:true});
    });
  }

  function connection(launch) {
    if (typeof launch!=="function") throw Error("expected a host child launcher");
    let opening,closing,signal,ownsSlot=false,launched=false;
    function close() {
      if (!opening) return Promise.resolve();
      if (!closing) {
        signal.removeEventListener("abort",onAbort);
        closing=opening.then(worker=>worker.close(),()=>{});
        const done=()=>{ if (ownsSlot) release(); };
        closing.then(done,done);
      }
      return closing;
    }
    function onAbort() { close(); }
    async function hello(token) {
      signal=token;
      opening=acquire(token).then(()=>{
        ownsSlot=true;
        token.throwIfAborted();
        const child=launch();
        launched=true;
        return openLineWorker(child,2147483647,token,closeTimeoutMs);
      });
      token.addEventListener("abort",onAbort,{once:true});
      return (await opening).hello;
    }
    async function exchange(request,token) {
      const worker=await opening;
      const reply=await worker.single(request,token);
      if (request.preflight) return reply; // same child for the reviewed render
      // Never adopt a valid-looking packet from a child that fails at exit.
      await close();
      return reply;
    }
    return {hello,exchange,close,get launched() { return launched; }};
  }

  async function run(ticket,launch,{startupTimeoutMs=30000,timeoutMs=90000,retry,change,renderTicket,onMissingBank}={}) {
    const first=connection(launch);
    const spare=retry===undefined ? null : connection(retry?.launch);
    try {
      return await session.recover(first.hello,ticket,first.exchange,{
        startupTimeoutMs,timeoutMs,change,renderTicket,onMissingBank,
        retry:spare ? {hello:spare.hello,ticket:retry.ticket,renderTicket:retry.renderTicket,exchange:spare.exchange,
                       startupTimeoutMs:retry.startupTimeoutMs,timeoutMs:retry.timeoutMs} : undefined
      });
    } catch (error) {
      // Keep the recovery protocol code and ticket stable for existing hosts.
      if (error?.code==="OSTF_RECOVERY_STARTUP_TIMEOUT" && error.name==="TimeoutError") {
        const attempt=error.ticket===ticket ? first : spare;
        error.startupStage=attempt?.launched ? "hello" : "queue";
      }
      throw error;
    } finally {
      await Promise.all([first.close(),spare?.close()]);
    }
  }
  return Object.freeze({run});
}
