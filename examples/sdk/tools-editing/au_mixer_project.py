"""Store the Audio Unit fixtures' gain as Production device step points."""

import hashlib
import json
from zipfile import ZipFile

from native_plugin_state_package import (
    LIMITS, PRODUCTION, PROFILE, TEMPLATE, VERSION, DeviceBinding, _channel, _encode, _zip,
)
from ostf_sdk import inspect_edition_ostfp


CHANNEL = "au-mixer-channel"
DEVICE = "au-mixer-device"
LANE = "au-output-gain"
PLUGIN = {"format": "au", "pluginId": "aumx/mcmx/appl"}


def build_au_gain_project(parameter_id, *, timed=False):
    """Author the AU opening or timed gain fixture without opaque plug-in state."""
    project_id, title = "au-mixer-opening-gain", "Audio Unit opening gain"
    points = [{"atTick": 0, "value": 1}]
    if timed:
        project_id, title = "au-mixer-timed-gain", "Audio Unit timed gain"
        points.append({"atTick": 16, "value": 0.25})
    return build_au_project(project_id, title, PLUGIN, (DeviceBinding(CHANNEL, DEVICE),),
                            [gain_lane(LANE, DEVICE, parameter_id, points)])


def gain_lane(lane_id, device_id, parameter_id, points, *, interpolation="step"):
    return {
        "id": lane_id, "target": {"kind": "device", "deviceId": device_id, "parameterId": parameter_id},
        "valueType": "number", "interpolation": interpolation, "points": points,
    }


def build_au_project(project_id, title, plugin, bindings, automation, *, score_override=None):
    """Pair each fixture device with its own mono track and saved gain lane."""
    with ZipFile(TEMPLATE) as template:
        manifest = json.loads(template.read("manifest.json"))
        members = {path: template.read(path) for path in template.namelist()}
    if manifest["documents"] or PRODUCTION in members:
        raise ValueError("The AU fixture needs the published score-only package")
    manifest.update(projectId=project_id, title=title)
    if score_override is not None:
        members[manifest["score"]["path"]] = score_override
        manifest["score"]["sha256"] = hashlib.sha256(score_override).hexdigest()
    channels = [_channel(binding.channel_id, "audioTrack", 1, [binding.device_id], "master")
                for binding in bindings]
    channels.append(_channel("master", "master", 1, []))
    production = {
        "profile": PROFILE, "profileVersion": VERSION,
        "score": {"formatVersion": manifest["score"]["version"], "sha256": manifest["score"]["sha256"]},
        "channels": channels,
        "devices": [{
            "id": binding.device_id, "role": "effect", "enabled": True, "bypass": False, "plugin": plugin,
            "onUnavailable": "preserveAndBypass",
        } for binding in bindings],
        "assets": [],
        "automation": automation,
    }
    members[PRODUCTION] = _encode(production)
    manifest["documents"].append({
        "id": "production", "role": "productionSession", "path": PRODUCTION, "family": PROFILE, "version": VERSION,
        "required": True, "sha256": hashlib.sha256(members[PRODUCTION]).hexdigest(),
    })
    members["manifest.json"] = _encode(manifest)
    return inspect_edition_ostfp(_zip(members), LIMITS)


def read_au_gain_point(project, catalog, tick, *, binding=DeviceBinding(CHANNEL, DEVICE), lane_id=LANE, plugin=PLUGIN):
    """Resolve the saved point against a device binding and its native parameter catalog."""
    chain = project.inspect_production_device_chain(binding.channel_id)
    if len(chain) != 1 or chain[0].device_id != binding.device_id or not chain[0].enabled or chain[0].bypass:
        raise ValueError("The saved AU device is missing or inactive")
    saved_plugin = chain[0].plugin
    if saved_plugin is None or dict(saved_plugin) != plugin or dict(saved_plugin) != catalog["plugin"]:
        raise ValueError("The saved Audio Unit does not match the loaded plug-in")
    point = next((row for row in project.inspect_production_automation(tick) if row.lane_id == lane_id), None)
    if point is None or (point.target_kind, point.target_id, point.source) != ("device", binding.device_id, "point"):
        raise ValueError("The saved gain point does not target the bound device")
    parameter = next((item for item in catalog["parameters"] if item["id"] == point.parameter), None)
    if (parameter is None or not parameter["access"]["write"] or parameter["type"] != "number"
            or parameter["unit"] != "percent" or parameter["minimum"] != 0 or parameter["maximum"] != 100):
        raise ValueError("The saved parameter has no matching writable gain control")
    if type(point.value) not in (int, float) or not 0 <= point.value <= 1:
        raise ValueError("The saved gain isn't normalized")
    return {"id": parameter["id"], "value": point.value * 100}


def read_au_opening_gain(project, catalog):
    return read_au_gain_point(project, catalog, 0)
