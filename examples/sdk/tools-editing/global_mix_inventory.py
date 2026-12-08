"""Reference projection of one host-authorized mix snapshot."""

import json

from ostf_sdk import MAX_SAFE_INTEGER, parse_draft_tool_parameter_catalog


TRACK_TYPES = {
    "instrument", "midi", "audio", "return", "bus", "submix", "master", "auxiliary", "host-defined",
}
CONNECTION_TYPES = {"input", "output", "send", "receive", "sidechain"}
ROLE_SOURCES = ("user", "host", "score")
DESCRIPTOR_FIELDS = ("manufacturer", "productName", "version")
STATE_CAPABILITIES = ("capture", "restore")


def _index(rows, key):
    result = {}
    for row in rows:
        identity = row.get(key)
        if not isinstance(identity, str) or not identity or identity in result:
            raise ValueError(f"Expected a unique nonempty {key}")
        result[identity] = row
    return result


def _nonempty(value):
    return isinstance(value, str) and bool(value)


def _track_role(role):
    if not isinstance(role, dict) or not _nonempty(role.get("id")) or role.get("source") not in ROLE_SOURCES:
        raise ValueError("Invalid declared track role")
    return {key: role[key] for key in ("id", "source")}


def _track_ports(ports):
    if not isinstance(ports, list) or any(not isinstance(port, dict) for port in ports):
        raise ValueError("Invalid track ports")
    result = {}
    for port_id, port in _index(ports, "portId").items():
        direction, media = port.get("direction"), port.get("media")
        if direction not in ("input", "output") or media not in ("audio", "midi"):
            raise ValueError("Invalid track port direction or media")
        row = {"portId": port_id, "direction": direction, "media": media}
        if "channelCount" in port:
            count = port["channelCount"]
            if media != "audio" or type(count) is not int or not 1 <= count <= MAX_SAFE_INTEGER:
                raise ValueError("Invalid audio port channel count")
            row["channelCount"] = count
        result[port_id] = row
    return result


def _route_ports(edge, source_ports, destination_ports):
    projected = {}
    media = set()
    for key, direction, ports in (("sourcePortId", "output", source_ports),
                                  ("destinationPortId", "input", destination_ports)):
        if key not in edge:
            continue
        port_id = edge[key]
        port = ports.get(port_id) if _nonempty(port_id) else None
        if port is None or port["direction"] != direction:
            raise ValueError("Invalid routing port reference")
        projected[key] = port_id
        media.add(port["media"])
    if len(media) > 1:
        raise ValueError("Routing ports use different media")
    return projected


def _plugin_metadata(metadata):
    if not isinstance(metadata, dict) or metadata.get("source") not in ("host", "native-descriptor"):
        raise ValueError("Invalid plug-in metadata source")
    facts = {key: metadata[key] for key in DESCRIPTOR_FIELDS if key in metadata}
    if not facts or not all(map(_nonempty, facts.values())):
        raise ValueError("Invalid plug-in metadata")
    return {"source": metadata["source"], **facts}


def _state_capabilities(capabilities):
    if not isinstance(capabilities, dict):
        raise ValueError("Invalid plug-in state capabilities")
    result = {key: capabilities[key] for key in STATE_CAPABILITIES if key in capabilities}
    if not result or any(type(value) is not bool for value in result.values()):
        raise ValueError("Invalid plug-in state capabilities")
    return result


def build_global_plugin_inventory(snapshot, *, visible_tracks, visible_instances):
    """Combine authorized catalogs with host facts from the same serialized capture."""
    project_id = snapshot["projectId"]
    revision = snapshot["projectRevision"]
    if not isinstance(project_id, str) or not project_id or type(revision) is not int or not 1 <= revision <= MAX_SAFE_INTEGER:
        raise ValueError("Invalid project identity or revision")

    tracks = _index(snapshot["tracks"], "trackId")
    instances = _index(snapshot["instances"], "instanceId")
    connections = _index(snapshot["connections"], "connectionId")
    catalogs = _index(snapshot["catalogs"], "instanceId")
    if visible_tracks - tracks.keys() or visible_instances - instances.keys():
        raise ValueError("Scope contains an unknown track or instance")

    rows = {}
    ports_by_track = {}
    for track_id, track in tracks.items():
        if track_id not in visible_tracks:
            continue
        if track["trackType"] not in TRACK_TYPES or not isinstance(track["name"], str):
            raise ValueError("Invalid track type or name")
        if any(type(track[field]) is not bool for field in ("enabled", "mute", "solo")):
            raise ValueError("Invalid track flags")
        row = {
            **{field: track[field] for field in ("trackId", "trackType", "name", "enabled", "mute", "solo")},
            "plugins": [],
        }
        if "trackRole" in track:
            row["trackRole"] = _track_role(track["trackRole"])
        if "ports" in track:
            ports_by_track[track_id] = _track_ports(track["ports"])
            row["ports"] = list(ports_by_track[track_id].values())
        rows[track_id] = row

    for instance_id, instance in instances.items():
        track_id = instance["trackId"]
        if track_id not in tracks:
            raise ValueError("Plug-in instance has an unknown track")
        if track_id not in rows or instance_id not in visible_instances:
            continue
        plugin = {key: instance[key] for key in ("instanceId", "format", "pluginId", "kind", "bypass", "position")}
        if (plugin["kind"] not in {"instrument", "effect", "unknown"} or type(plugin["bypass"]) is not bool
                or type(plugin["position"]) is not int or not 0 <= plugin["position"] <= MAX_SAFE_INTEGER
                or any(not isinstance(plugin[key], str) or not plugin[key] for key in ("format", "pluginId"))):
            raise ValueError("Invalid plug-in placement")
        if "metadata" in instance:
            plugin["metadata"] = _plugin_metadata(instance["metadata"])
        if "stateCapabilities" in instance:
            plugin["stateCapabilities"] = _state_capabilities(instance["stateCapabilities"])
        catalog = catalogs.get(instance_id)
        if catalog is not None:
            catalog = parse_draft_tool_parameter_catalog(json.dumps(catalog, allow_nan=False).encode())
            if (catalog["projectId"] != project_id or catalog["projectRevision"] != revision
                    or catalog["plugin"] != {"format": plugin["format"], "pluginId": plugin["pluginId"]}):
                raise ValueError("Catalog does not match the loaded instance and project revision")
        rows[track_id]["plugins"].append({**plugin, "catalog": catalog})

    for row in rows.values():
        plugins = row["plugins"]
        if len({plugin["position"] for plugin in plugins}) != len(plugins):
            raise ValueError("Plug-in positions must be unique per track")
        plugins.sort(key=lambda plugin: plugin["position"])

    edges = []
    for edge in connections.values():
        source, destination = edge["sourceTrackId"], edge["destinationTrackId"]
        if source not in tracks or destination not in tracks or edge["kind"] not in CONNECTION_TYPES:
            raise ValueError("Invalid routing connection")
        if source in rows and destination in rows:
            edges.append({
                **{field: edge[field] for field in ("connectionId", "sourceTrackId", "destinationTrackId", "kind")},
                **_route_ports(edge, ports_by_track.get(source, {}), ports_by_track.get(destination, {})),
            })

    return {
        "revision": 1, "projectId": project_id, "projectRevision": revision,
        "tracks": list(rows.values()), "routingGraph": {"connections": edges},
    }
