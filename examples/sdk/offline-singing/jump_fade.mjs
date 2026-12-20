function gainAt(i,count) {
  return i>=count ? 1 : (1-Math.cos(Math.PI*i/count))/2;
}

function smooth(pcm,start,step,count) {
  for (let i=0;i<count;i++) {
    const gain = gainAt(i,count);
    const f = start+step*i;
    pcm.writeInt16LE(Math.round(pcm.readInt16LE(2*f)*gain),2*f);
  }
}

// Measure each side separately, excluding the jump itself. Include the first
// untouched sample and quantize before computing the two-voice monitor mix.
function chooseWidth(tracks,at,limit,curvature,directions) {
  function peaks(width) {
    const result = [];
    for (const direction of directions) {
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
  const divisions = directions.length===1 ? 32 : 8;
  for (let k=divisions/4;k<divisions;k++) {
    const width = Math.ceil(limit*k/divisions);
    if (peaks(width).every((v,i)=>v<=bounds[i])) return width;
  }
  return limit;
}

// Caller supplies the half-run cap. Reserve two untouched samples for curvature.
export function applyJump(tracks,at,limit,shorterRun,adaptive) {
  const split = adaptive==="split";
  const curvature = split || adaptive==="curvature";
  const room = shorterRun>=2*limit+(curvature ? 2 : 1);
  const width = directions => adaptive && room && limit
    ? chooseWidth(tracks,at,limit,curvature,directions) : limit;
  const fadeOutFrames = width(split ? [-1] : [-1,1]);
  const fadeInFrames = split ? width([1]) : fadeOutFrames;
  for (const pcm of tracks) {
    smooth(pcm,at-1,-1,fadeOutFrames);
    smooth(pcm,at,1,fadeInFrames);
  }
  return split ? {fadeOutFrames,fadeInFrames} : fadeOutFrames;
}
