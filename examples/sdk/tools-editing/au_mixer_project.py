"""Store the Audio Unit probe's opening gain as a Production device step point."""

import hashlib
import json
from zipfile import ZipFile

from native_plugin_state_package import LIMITS, PRODUCTION, PROFILE, TEMPLATE, VERSION, _channel, _encode, _zip
from ostf_sdk import inspect_edition_ostfp


CHANNEL = "au-mixer-channel"
DEVICE = "au-mixer-device"
LANE = "au-output-gain"
PLUGIN = {"format": "au", "pluginId": "aumx/mcmx/appl"}


def build_au_gain_project(parameter_id, *, timed=False):
    """Author the AU opening or timed gain fixture without opaque plug-in state."""
    with ZipFile(TEMPLATE) as template:
        manifest = json.loads(template.read("manifest.json"))
        members = {path: template.read(path) for path in template.namelist()}
    if manifest["documents"] or PRODUCTION in members:
        raise ValueError("The AU fixture needs the published score-only package")
    manifest.update(projectId="au-mixer-opening-gain", title="Audio Unit opening gain")
    points = [{"atTick": 0, "value": 1}]
    if timed:
        manifest.update(projectId="au-mixer-timed-gain", title="Audio Unit timed gain")
        points.append({"atTick": 16, "value": 0.25})
    production = {
        "profile": PROFILE, "profileVersion": VERSION,
        "score": {"formatVersion": manifest["score"]["version"], "sha256": manifest["score"]["sha256"]},
        "channels": [_channel(CHANNEL, "audioTrack", 1, [DEVICE], "master"), _channel("master", "master", 1, [])],
        "devices": [{
            "id": DEVICE, "role": "effect", "enabled": True, "bypass": False, "plugin": PLUGIN,
            "onUnavailable": "preserveAndBypass",
        }],
        "assets": [],
        "automation": [{
            "id": LANE, "target": {"kind": "device", "deviceId": DEVICE, "parameterId": parameter_id},
            "valueType": "number", "interpolation": "step", "points": points,
        }],
    }
    members[PRODUCTION] = _encode(production)
    manifest["documents"].append({
        "id": "production", "role": "productionSession", "path": PRODUCTION, "family": PROFILE, "version": VERSION,
        "required": True, "sha256": hashlib.sha256(members[PRODUCTION]).hexdigest(),
    })
    members["manifest.json"] = _encode(manifest)
    return inspect_edition_ostfp(_zip(members), LIMITS)


def read_au_gain_point(project, catalog, tick):
    """Resolve the saved point against the loaded mixer instance and its scoped parameter."""
    chain = project.inspect_production_device_chain(CHANNEL)
    if len(chain) != 1 or chain[0].device_id != DEVICE or not chain[0].enabled or chain[0].bypass:
        raise ValueError("The saved AU mixer is missing or inactive")
    plugin = chain[0].plugin
    if (plugin is None or dict(plugin) != PLUGIN or dict(plugin) != catalog["plugin"]):
        raise ValueError("The saved Audio Unit does not match the loaded mixer")
    point = next((row for row in project.inspect_production_automation(tick) if row.lane_id == LANE), None)
    if point is None or (point.target_kind, point.target_id, point.source) != ("device", DEVICE, "point"):
        raise ValueError("The saved gain point does not target the mixer")
    parameter = next((item for item in catalog["parameters"] if item["id"] == point.parameter), None)
    if (parameter is None or not parameter["access"]["write"] or parameter["type"] != "number"
            or parameter["unit"] != "percent" or parameter["minimum"] != 0 or parameter["maximum"] != 100):
        raise ValueError("The saved parameter has no matching writable scoped mixer control")
    if type(point.value) not in (int, float) or not 0 <= point.value <= 1:
        raise ValueError("The saved mixer gain isn't normalized")
    return {"id": parameter["id"], "value": point.value * 100}


def read_au_opening_gain(project, catalog):
    return read_au_gain_point(project, catalog, 0)
