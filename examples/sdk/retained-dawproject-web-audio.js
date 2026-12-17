// SPDX-License-Identifier: MIT
// The harness inserts the base64 ZIP members as the projectMembers object.
const capture = document.querySelector("#capture");
const decode = value => Uint8Array.from(atob(value), character => character.charCodeAt(0));

function requireValue(condition, message) {
  if (!condition) throw new Error(message);
}

function packFloat32(samples) {
  const packed = new DataView(new ArrayBuffer(samples.length * 4));
  for (let index = 0; index < samples.length; index += 1) packed.setFloat32(index * 4, samples[index], true);
  const bytes = new Uint8Array(packed.buffer);
  let binary = "";
  for (let startByte = 0; startByte < bytes.length; startByte += 8192) {
    binary += String.fromCharCode(...bytes.subarray(startByte, startByte + 8192));
  }
  return btoa(binary);
}

try {
  const xml = new DOMParser().parseFromString(new TextDecoder().decode(decode(projectMembers.xml)), "application/xml");
  const lanes = xml.querySelector("Project > Arrangement > Lanes");
  const trackLane = lanes?.querySelector(":scope > Lanes");
  const directClips = lanes?.querySelector(":scope > Clips");
  const clips = trackLane ? trackLane.querySelector(":scope > Clips") : directClips;
  const clip = clips?.querySelector(":scope > Clip");
  const audio = clip?.querySelector(":scope > Audio");
  const tracks = [...xml.querySelectorAll("Project > Structure > Track")];
  const trackId = (trackLane ?? clips)?.getAttribute("track");
  const track = tracks.find(row => row.getAttribute("id") === trackId);
  const channel = track?.querySelector("Channel");
  const master = tracks.flatMap(row => [...row.querySelectorAll("Channel")])
    .find(row => row.getAttribute("id") === channel?.getAttribute("destination"));
  requireValue(tracks.length === 2 && xml.querySelectorAll("Clip").length === 1 &&
    !lanes?.hasAttribute("track") &&
    (!trackLane || (!directClips && !clips?.hasAttribute("track") && trackLane.getAttribute("timeUnit") === "seconds")) &&
    audio?.querySelector("File")?.getAttribute("path") === "audio/retained.wav" &&
    audio.querySelector("File").getAttribute("external") === "false" &&
    [lanes.getAttribute("timeUnit"), clips.getAttribute("timeUnit"),
     clip.getAttribute("contentTimeUnit"), audio.getAttribute("timeUnit")].every(value => value === "seconds"),
  "Expected a single embedded audio clip placed in seconds.");
  requireValue(master?.getAttribute("role") === "master" && channel?.getAttribute("role") === "regular" &&
    channel.querySelector("Mute")?.getAttribute("value") === "false" && clip.getAttribute("enable") === "true" &&
    !xml.querySelector("Devices, Sends, Pan, Warps") && !clip.hasAttribute("loopStart") && !clip.hasAttribute("loopEnd") &&
    !clip.hasAttribute("fadeInTime") && !clip.hasAttribute("fadeOutTime"),
  "Expected the saved active retained route without other processing.");

  const sourceRate = Number(audio.getAttribute("sampleRate"));
  const rate = projectMembers.outputRate;
  const start = Number(clip.getAttribute("time"));
  const duration = Number(clip.getAttribute("duration"));
  const sourceFirst = Math.round(start * sourceRate);
  const sourceCount = Math.round(duration * sourceRate);
  const first = sourceFirst * rate / sourceRate;
  const exactCount = sourceCount * rate / sourceRate;
  const count = Math.floor(exactCount);
  const end = first + count;
  const tail = projectMembers.fullWindow ? 2 * rate - end : 128;
  requireValue(sourceRate === 48000 && [44100, 48000].includes(rate) && audio.getAttribute("channels") === "1" &&
    channel.getAttribute("audioChannels") === "1" && master.getAttribute("audioChannels") === "1" &&
    Number.isInteger(first) && Number.isInteger(end) && first >= 0 && count > 0 && tail >= 0 && end + tail <= rate * 10 &&
    Math.abs(sourceFirst - start * sourceRate) <= 1e-6 && Math.abs(sourceCount - duration * sourceRate) <= 1e-6 &&
    clip.getAttribute("playStart") === "0" && Number(clip.getAttribute("playStop")) === duration &&
    Number(audio.getAttribute("duration")) === duration,
  "The media layout or clip bounds are outside this frame-exact example.");

  const context = new OfflineAudioContext(1, end + tail, rate);
  const decoded = await context.decodeAudioData(decode(projectMembers.wav).buffer);
  requireValue(decoded.sampleRate === rate && decoded.numberOfChannels === 1 &&
    decoded.length >= count && decoded.length <= Math.ceil(exactCount),
    "The browser decoded a different PCM shape.");
  const source = new AudioBufferSourceNode(context, {buffer: decoded});
  const retainedGain = new GainNode(context, {gain: Number(channel.querySelector("Volume")?.getAttribute("value"))});
  const masterGain = new GainNode(context, {gain: Number(master.querySelector("Volume")?.getAttribute("value"))});
  source.connect(retainedGain).connect(masterGain).connect(context.destination);
  source.start(first / rate, 0, count / rate);
  const rendered = (await context.startRendering()).getChannelData(0);
  capture.textContent = JSON.stringify({
    state: "complete", browser: navigator.userAgent, rate, first, end, tail, float32: packFloat32(rendered),
    ...(rate === sourceRate ? {} : { decodedFloat32: packFloat32(decoded.getChannelData(0).subarray(0, count)) }),
  });
} catch (error) {
  capture.textContent = JSON.stringify({state: "failed", cause: String(error)});
}
await fetch(captureEndpoint, {method: "POST", body: capture.textContent});
