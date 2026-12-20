function gainAt(i,count) {
  return i>=count ? 1 : (1-Math.cos(Math.PI*i/count))/2;
}

function smooth(pcm,boundary,count) {
  for (let i=0;i<count;i++) {
    const gain = gainAt(i,count);
    for (const f of [boundary-1-i,boundary+i])
      pcm.writeInt16LE(Math.round(pcm.readInt16LE(2*f)*gain),2*f);
  }
}

// Measure each side separately, excluding the jump itself. Include the first
// untouched sample and quantize before computing the two-voice monitor mix.
function chooseWidth(tracks,at,limit,curvature) {
  function peaks(width) {
    const result = [];
    for (const direction of [-1,1]) {
      const maximum = [0,0,0];
      const second = [0,0,0];
      let previous;
      // Faded endpoints meet at zero. Dry reference excludes the jump.
      let slope = width ? [0,0,0] : undefined;
      for (let i=0;i<=limit+Number(curvature);i++) {
        const frame = direction===1 ? at+i : at-1-i;
        const gain = gainAt(i,width);
        const values = tracks.map(t=>Math.round(t.readInt16LE(frame*2)*gain));
        values.push(Math.floor((values[0]+values[1])/2));
        if (previous) {
          const delta = values.map((v,j)=>v-previous[j]);
          delta.forEach((v,j)=>{
            if (i<=limit) maximum[j] = Math.max(maximum[j],Math.abs(v));
            if (curvature && slope) second[j] = Math.max(second[j],Math.abs(v-slope[j]));
          });
          slope = delta;
        }
        previous = values;
      }
      result.push(...maximum);
      if (curvature) result.push(...second);
    }
    return result;
  }
  const fixed = peaks(limit);
  const bounds = peaks(0).map((value,i)=>Math.max(value,fixed[i]));
  for (let k=2;k<8;k++) {
    const width = Math.ceil(limit*k/8);
    if (peaks(width).every((v,i)=>v<=bounds[i])) return width;
  }
  return limit;
}

// Caller supplies the half-run cap. Reserve two untouched samples for curvature.
export function applyJump(tracks,at,limit,shorterRun,adaptive) {
  const curvature = adaptive==="curvature";
  const room = shorterRun>=2*limit+(curvature ? 2 : 1);
  const count = adaptive && room && limit ? chooseWidth(tracks,at,limit,curvature) : limit;
  for (const pcm of tracks) smooth(pcm,at,count);
  return count;
}
