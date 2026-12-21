// In-memory cache for verified WAV outputs of receive_velocity.mjs.
import {readFileSync,writeFileSync} from 'node:fs';
import {join} from 'node:path';
import {createHash} from 'node:crypto';
import {pathToFileURL} from 'node:url';

const hash=data=>createHash('sha256').update(data).digest('hex');
const origin=28800, limit=191280;
function interval(a,b) {
  if (!Number.isSafeInteger(a) || !Number.isSafeInteger(b) || a<origin || b>limit || a>=b)
    throw Error('invalid absolute frames');
}
function layout(pcm) {
  if (pcm.rateHz!==48000 || pcm.channels!==1 || pcm.format!=='s16le')
    throw Error('unsupported PCM layout');
}
function header(count) {
  const h=Buffer.from('524946460000000057415645666d7420100000000100010080bb000000770100020010006461746100000000','hex');
  h.writeUInt32LE(36+2*count,4);
  h.writeUInt32LE(2*count,40);
  return h;
}

export class VelocityCache {
  #pin;
  #samples=Buffer.alloc(2*(limit-origin));
  #valid=new Uint8Array(limit-origin);
  #count=0;

  constructor(parentPin) {
    this.#pin=parentPin;
  }

  add(folder,pin,wavFile) {
    const manifest=readFileSync(join(folder,'plan.json'));
    const parentBytes=readFileSync(join(folder,'parent.json'));
    if (hash(manifest)!==pin || hash(parentBytes)!==this.#pin) throw Error('wrong plan');
    const plan=JSON.parse(manifest), parent=JSON.parse(parentBytes);
    if (plan.format!=='paired-velocity-range/1' || plan.sha256['parent.json']!==this.#pin ||
        !['stored','replay'].includes(plan.mode) || parent.format!=='paired-velocity/1' ||
        parent.pcm.startFrame!==origin || parent.pcm.frameCount!==limit-origin)
      throw Error('incompatible plans');
    layout(parent.pcm);
    layout(plan.pcm);
    const {startFrame:a,frameCount:n}=plan.pcm;
    interval(a,a+n);
    const wav=readFileSync(wavFile), pcm=wav.subarray(44);
    if (pcm.length!==2*n || !wav.subarray(0,44).equals(header(n)) || hash(pcm)!==plan.monitorSha256)
      throw Error('wrong WAV');
    const pos=a-origin;
    let reused=0;
    // A late conflict must not commit even the non-overlapping prefix.
    for (let i=0;i<n;++i) {
      if (!this.#valid[pos+i]) continue;
      if (this.#samples.readInt16LE(2*(pos+i))!==pcm.readInt16LE(2*i))
        throw Error('conflicting sample at '+(a+i));
      ++reused;
    }
    const total=this.#count+n-reused;
    if (total===limit-origin && this.#count!==total) {
      const candidate=Buffer.from(this.#samples);
      pcm.copy(candidate,2*pos);
      if (hash(candidate)!==parent.monitorSha256) throw Error('whole monitor mismatch');
    }
    pcm.copy(this.#samples,2*pos);
    this.#valid.fill(1,pos,pos+n);
    this.#count=total;
    return {accepted:n-reused,reused,total};
  }

  refresh(file,indexPin,targetPin) {
    const bytes=readFileSync(file);
    if (hash(bytes)!==indexPin) throw Error('stale block index');
    const index=JSON.parse(bytes);
    const size=240;
    if (index.format!=='paired-velocity-blocks/1' || index.previous!==this.#pin ||
        index.target!==targetPin || index.blockFrames!==size ||
        !Array.isArray(index.blocks) || index.blocks.length!==(limit-origin)/size ||
        ![index.target,index.monitorSha256,...index.blocks].every(
          value=>typeof value==='string' && /^[a-f0-9]{64}$/.test(value)))
      throw Error('incompatible block index');
    // Keep the original cache readable while the caller requests the new gaps.
    const next=new VelocityCache(targetPin);
    for (const [i,digest] of index.blocks.entries()) {
      const a=i*size, b=a+size;
      if (this.#valid.subarray(a,b).includes(0)) continue;
      const data=this.#samples.subarray(2*a,2*b);
      if (hash(data)!==digest) continue;
      data.copy(next.#samples,2*a);
      next.#valid.fill(1,a,b);
      next.#count+=size;
    }
    if (next.#count===limit-origin && hash(next.#samples)!==index.monitorSha256)
      throw Error('whole monitor mismatch');
    return next;
  }

  missing(a,b) {
    interval(a,b);
    const gaps=[];
    for (let f=a;f<b;) {
      if (this.#valid[f-origin]) { ++f; continue; }
      const start=f;
      while (f<b && !this.#valid[f-origin]) ++f;
      gaps.push([start,f]);
    }
    return gaps;
  }

  wav(a,b) {
    const gaps=this.missing(a,b);
    if (gaps.length) throw Error('missing frames '+JSON.stringify(gaps));
    return Buffer.concat([header(b-a),this.#samples.subarray(2*(a-origin),2*(b-origin))]);
  }
}

if (process.argv[1] && import.meta.url===pathToFileURL(process.argv[1]).href) {
  const [pin,start,end,out,...parts]=process.argv.slice(2);
  if (!parts.length || parts.length%3) throw Error('expected folder, range pin and received WAV per part');
  const cache=new VelocityCache(pin);
  for (let i=0;i<parts.length;i+=3)
    console.log(JSON.stringify(cache.add(parts[i],parts[i+1],parts[i+2])));
  writeFileSync(out,cache.wav(Number(start),Number(end)),{flag:'wx'});
}
