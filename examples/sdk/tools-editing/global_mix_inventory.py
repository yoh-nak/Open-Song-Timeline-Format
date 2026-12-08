"""Reference projection of one host-authorized mix snapshot."""

import json

from ostf_sdk import MAX_SAFE_INTEGER, parse_draft_tool_parameter_catalog


TRACK_TYPES = {
    "instrument", "midi", "audio", "return", "bus", "submix", "master", "auxiliary", "host-defined",
}
CONNECTION_TYPES = {"input", "output", "send", "receive", "sidechain"}


def _index(rows, key):
    result = {}
    for row in rows:
        identity = row.get(key)
        if not isinstance(identity, str) or not identity or identity in result:
            raise ValueError(f"Expected a unique nonempty {key}")
        result[identity] = row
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
    for track_id, track in tracks.items():
        if track_id not in visible_tracks:
            continue
        if track["trackType"] not in TRACK_TYPES or not isinstance(track["name"], str):
            raise ValueError("Invalid track type or name")
        if any(type(track[field]) is not bool for field in ("enabled", "mute", "solo")):
            raise ValueError("Invalid track flags")
        rows[track_id] = {
            **{field: track[field] for field in ("trackId", "trackType", "name", "enabled", "mute", "solo")},
            "plugins": [],
        }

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
            edges.append({field: edge[field] for field in ("connectionId", "sourceTrackId", "destinationTrackId", "kind")})

    return {
        "revision": 1, "projectId": project_id, "projectRevision": revision,
        "tracks": list(rows.values()), "routingGraph": {"connections": edges},
    }
