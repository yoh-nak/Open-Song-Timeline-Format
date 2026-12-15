// SPDX-License-Identifier: MIT
const capture = document.querySelector("#capture");
const decode = value => Uint8Array.from(atob(value), character => character.charCodeAt(0));
const rate = 48000;
const tail = 128;

function requireValue(condition, message) {
  if (!condition) throw new Error(message);
}

try {
  const xml = new DOMParser().parseFromString(new TextDecoder().decode(decode(projectMembers.xml)), "application/xml");
  const tracks = [...xml.querySelectorAll("Project > Structure > Track")];
  const lanes = [...xml.querySelectorAll('Project > Arrangement > Lanes[timeUnit="seconds"] > Lanes')];
  const master = xml.querySelector('Project > Structure > Track > Channel[role="master"]');
  const unity = channel => channel?.getAttribute("audioChannels") === "1" &&
    channel?.querySelector('Volume[unit="linear"]')?.getAttribute("value") === "1.0";
  requireValue(tracks.length === 3 && lanes.length === 2 && xml.querySelectorAll("Clip").length === 2 &&
    unity(master) && !xml.querySelector("Devices, Sends, Pan, Warps"), "Expected two mono unity routes.");
  const clips = lanes.map(lane => {
    const channel = tracks.find(track => track.getAttribute("id") === lane.getAttribute("track"))?.querySelector("Channel");
    const clip = lane.querySelector(':scope > Clips[timeUnit="seconds"] > Clip');
    const audio = clip?.querySelector(':scope > Audio[channels="1"][sampleRate="48000"][timeUnit="seconds"]');
    const path = audio?.querySelector(':scope > File[external="false"]')?.getAttribute("path");
    const start = Number(clip?.getAttribute("time"));
    const duration = Number(clip?.getAttribute("duration"));
    const first = Math.round(start * rate);
    const frames = Math.round(duration * rate);
    requireValue(unity(channel) && channel.getAttribute("destination") === master.getAttribute("id") &&
      channel.querySelector('Mute[value="false"]') && clip?.getAttribute("enable") === "true" &&
      lane.getAttribute("timeUnit") === "seconds" && clip.getAttribute("contentTimeUnit") === "seconds" &&
      clip.getAttribute("playStart") === "0" && Number(clip.getAttribute("playStop")) === duration &&
      Number(audio?.getAttribute("duration")) === duration && !clip.hasAttribute("loopStart") &&
      !clip.hasAttribute("loopEnd") && !clip.hasAttribute("fadeInTime") && !clip.hasAttribute("fadeOutTime") &&
      Object.hasOwn(projectMembers.waves, path) && first >= 0 && frames > 0 &&
      Math.abs(start * rate - first) < 1e-6 && Math.abs(duration * rate - frames) < 1e-6,
    "A saved clip's route, media or absolute frame range is unsupported.");
    return { path, first, end: first + frames };
  }).sort((left, right) => left.first - right.first);
  requireValue(clips[0].end < clips[1].first && clips[1].end + tail <= rate * 2,
    "Expected separated clips within the fixture limit.");
  const context = new OfflineAudioContext(1, clips[1].end + tail, rate);
  for (const clip of clips) {
    const buffer = await context.decodeAudioData(decode(projectMembers.waves[clip.path]).buffer);
    requireValue(buffer.numberOfChannels === 1 && buffer.sampleRate === rate && buffer.length === clip.end - clip.first,
      "The browser decoded a different media layout.");
    const source = new AudioBufferSourceNode(context, { buffer });
    source.connect(context.destination);
    source.start(clip.first / rate);
  }
  const rendered = (await context.startRendering()).getChannelData(0);
  const pcm = new Uint8Array(rendered.length * 4);
  const values = new DataView(pcm.buffer);
  for (let i = 0; i < rendered.length; i += 1) values.setFloat32(i * 4, rendered[i], true);
  let binary = "";
  for (let i = 0; i < pcm.length; i += 8192) binary += String.fromCharCode(...pcm.subarray(i, i + 8192));
  capture.textContent = JSON.stringify({ state: "complete", browser: navigator.userAgent, clips, float32: btoa(binary) });
} catch (error) {
  capture.textContent = JSON.stringify({ state: "failed", cause: String(error) });
}
await fetch(captureEndpoint, { method: "POST", body: capture.textContent });
