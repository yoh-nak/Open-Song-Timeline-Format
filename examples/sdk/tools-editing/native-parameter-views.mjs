import assert from "node:assert/strict";

export async function readStoredDeviceGains(project, observed) {
  const devices = [];
  for (const format of ["vst3", "clap"]) {
    const [slot] = project.inspectProductionDeviceChain(format);
    assert.equal(slot.state.status, "bound");
    assert.equal(slot.plugin.format, format);
    const { sha256 } = await slot.stateBytes.identify();
    const gainPercent = observed[`${format}:${slot.plugin.pluginId}:${sha256}`];
    assert.equal(typeof gainPercent, "number");
    devices.push({ format, gainPercent });
  }
  return devices;
}
