// Offline example. Serialize control commands on one pipe per transport.
import {createHash} from "node:crypto";
import {isDeepStrictEqual} from "node:util";
import {spawn} from "node:child_process";
import {createInterface} from "node:readline";
import {fileURLToPath} from "node:url";

const receiverScript=fileURLToPath(new URL("receive_queued.py",import.meta.url));

export function openReceiver(python, voices, script=receiverScript) {
  const child=spawn(python,["-I","-B",script,"--session",...voices],
    {windowsHide:true,stdio:["pipe","pipe","inherit"]});
  const lines=createInterface({input:child.stdout})[Symbol.asyncIterator]();
  let closed=false,busy=false;
  function close() {
    if (!closed) child.kill();
    closed=true;
  }
  child.on("error",close);
  child.stdin.on("error",close);
  const stopped=new Promise(resolve=>child.once("close",code=>{
    closed=true;
    resolve(code);
  }));
  async function request(command,packet) {
    if (closed || busy) throw Error("receiver unavailable");
    busy=true;
    const timer=setTimeout(close,10000);
    let reply;
    try {
      child.stdin.write(JSON.stringify(command)+"\n");
      if (packet) child.stdin.write(packet);
      const line=await lines.next();
      if (closed || line.done) throw Error("receiver disconnected");
      reply=JSON.parse(line.value);
    } catch (error) {
      close();
      throw error;
    } finally {
      clearTimeout(timer);
      busy=false;
    }
    if (!reply.ok) throw Error("receiver rejected command");
    return reply.result;
  }
  const clear=()=>request({op:"clear"});
  const prepare=packet=>request({op:"stage",bytes:packet.length},packet);
  async function stage(queue,rateHz,first,count) {
    let ticket;
    try {
      const block=await queue.deliver(rateHz,first,count,async packet=>{
        ticket=await prepare(packet);
        return ticket.receipt;
      });
      return {block,ticket};
    } catch (error) {
      if (ticket) await clear();
      throw error;
    }
  }
  async function commit({block,ticket}) {
    if (!block.isCurrent()) {
      await request({op:"discard",ticket});
      await clear();
      throw Error("stale block");
    }
    const active=await request({op:"commit",ticket});
    if (!block.isCurrent()) {
      await clear();
      throw Error("stale block");
    }
    return active;
  }
  return {stage,commit,clear,close,prepare,stopped,isClosed:()=>closed,current:()=>request({op:"current"}),
    discard:({ticket})=>request({op:"discard",ticket})};
}

// Only for volatile receivers without device output or durable commit effects.
// Keep one validated packet until the commit acknowledgement has arrived.
export function openRecoveringReceiver(python, voices, launch=openReceiver) {
  const routes=[...voices];
  let receiver=launch(python,routes),closed=false,busy=false;
  function close() {
    closed=true;
    receiver.close();
  }
  async function publish(queue,rateHz,first,count) {
    if (closed || busy) throw Error("publisher unavailable");
    busy=true;
    let packet,ticket,recovered=false;
    // One retry budget for the entire publication, including both phases.
    async function reconnect(error,current) {
      if (recovered || closed || !receiver.isClosed()) throw error;
      await receiver.stopped;
      if (closed || !current()) throw Error("stale publication");
      recovered=true;
      receiver=launch(python,routes);
    }
    try {
      const block=await queue.deliverGuarded(rateHz,first,count,async (bytes,current)=>{
        packet=bytes;
        try {
          ticket=await receiver.prepare(packet);
        } catch (error) {
          await reconnect(error,current);
          if (closed || !current()) throw Error("stale publication");
          ticket=await receiver.prepare(packet);
        }
        return ticket.receipt;
      });
      if (closed || !block.isCurrent()) throw Error("stale publication");
      const planes=routes.map(id=>createHash("sha256").update(block.pcmF32LE.get(id)).digest("hex"));
      let active;
      try {
        active=await receiver.commit({block,ticket});
      } catch (error) {
        await reconnect(error,block.isCurrent);
        if (closed || !block.isCurrent()) throw Error("stale publication");
        const initialToken=ticket.token;
        ticket=await receiver.prepare(packet);
        if (!isDeepStrictEqual(ticket.receipt,block.receipt) || ticket.token===initialToken)
          throw Error("invalid recovery receipt");
        active=await receiver.commit({block,ticket});
      }
      if (closed || !block.isCurrent() ||
          !isDeepStrictEqual(active,{token:ticket.token,id:block.receipt.id,planes}))
        throw Error("invalid publication");
      return {block,active,recovered};
    } catch (error) {
      // An uncertain transaction must never leak into a later publication.
      close();
      throw error;
    } finally {
      busy=false;
    }
  }
  return {publish,close};
}
