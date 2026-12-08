"""Validate a received Global Mix Inventory without contacting its host."""

from typing import Any, Literal, NoReturn, NotRequired, TypedDict, cast

from . import MAX_SAFE_INTEGER, SdkError
from ._json import parse_json
from ._tool_parameter_catalog import DraftToolParameterCatalog, _validate_draft_tool_parameter_catalog


class _IO(TypedDict):
    direction: Literal["input", "output"]
    media: Literal["audio", "midi"]
    channelCount: NotRequired[int]


class _Port(_IO):
    portId: str


class _ExternalEndpoint(_IO):
    endpointId: str
    name: NotRequired[str]


class _Metadata(TypedDict):
    source: Literal["host", "native-descriptor"]
    manufacturer: NotRequired[str]
    productName: NotRequired[str]
    version: NotRequired[str]


class _StateCapabilities(TypedDict, total=False):
    capture: bool
    restore: bool


class _Plugin(TypedDict):
    instanceId: str
    format: str
    pluginId: str
    kind: Literal["instrument", "effect", "unknown"]
    bypass: bool
    position: int
    metadata: NotRequired[_Metadata]
    stateCapabilities: NotRequired[_StateCapabilities]
    catalog: DraftToolParameterCatalog | None


class _TrackRole(TypedDict):
    id: str
    source: Literal["user", "host", "score"]


_TrackType = Literal["instrument", "midi", "audio", "return", "bus", "submix", "master", "auxiliary", "host-defined"]
_ConnectionKind = Literal["input", "output", "send", "receive", "sidechain"]


class _Track(TypedDict):
    trackId: str
    trackType: _TrackType
    name: str
    enabled: bool
    mute: bool
    solo: bool
    trackRole: NotRequired[_TrackRole]
    ports: NotRequired[list[_Port]]
    plugins: list[_Plugin]


class _Connection(TypedDict):
    connectionId: str
    kind: _ConnectionKind
    sourceTrackId: NotRequired[str]
    sourcePortId: NotRequired[str]
    sourceExternalEndpointId: NotRequired[str]
    destinationTrackId: NotRequired[str]
    destinationPortId: NotRequired[str]
    destinationExternalEndpointId: NotRequired[str]


class _RoutingGraph(TypedDict):
    connections: list[_Connection]
    externalEndpoints: NotRequired[list[_ExternalEndpoint]]


class DraftGlobalMixInventory(TypedDict):
    """One host-authorized mix snapshot at a single project revision."""

    revision: Literal[1]
    projectId: str
    projectRevision: int
    tracks: list[_Track]
    routingGraph: _RoutingGraph


_TRACK_TYPES = ("instrument", "midi", "audio", "return", "bus", "submix", "master", "auxiliary", "host-defined")
_CONNECTION_KINDS = ("input", "output", "send", "receive", "sidechain")
_Row = dict[str, Any]


def _invalid(path: str, message: str) -> NoReturn:
    raise SdkError("SDK.INVALID_STRUCTURE", message, pointer=path)


def _object(value: object, required: set[str], optional: set[str], path: str) -> _Row:
    if not isinstance(value, dict) or not required <= value.keys() <= required | optional:
        _invalid(path, "Missing or unknown inventory fields.")
    return value


def _rows(value: object, path: str) -> list[object]:
    if not isinstance(value, list):
        _invalid(path, "Expected an inventory array.")
    return value


def _text(value: object) -> bool:
    return isinstance(value, str) and bool(value)


def _integer(value: Any, minimum: int) -> bool:
    return type(value) in (int, float) and minimum <= value <= MAX_SAFE_INTEGER and value == int(value)


def _add_id(value: Any, ids: set[str], path: str) -> str:
    if not _text(value) or value in ids:
        _invalid(path, "Invalid or repeated inventory ID.")
    ids.add(value)
    return value


def _validate_io(row: _Row, path: str) -> _IO:
    if (row["direction"] not in ("input", "output") or row["media"] not in ("audio", "midi")
            or ("channelCount" in row and (row["media"] != "audio" or not _integer(row["channelCount"], 1)))):
        _invalid(path, "Invalid inventory direction, media or audio channel count.")
    if "channelCount" in row:
        row["channelCount"] = int(row["channelCount"])
    return cast(_IO, row)


def _validate_plugin(value: object, inventory: _Row, ids: set[str], positions: set[int], path: str) -> None:
    row = _object(value, {"instanceId", "format", "pluginId", "kind", "bypass", "position", "catalog"},
                  {"metadata", "stateCapabilities"}, path)
    _add_id(row["instanceId"], ids, path + "/instanceId")
    if (not _text(row["format"]) or not _text(row["pluginId"]) or row["kind"] not in ("effect", "instrument", "unknown")
            or type(row["bypass"]) is not bool or not _integer(row["position"], 0) or row["position"] in positions):
        _invalid(path, "Invalid plug-in placement.")
    row["position"] = int(row["position"])
    positions.add(row["position"])
    if "metadata" in row:
        fields = {"manufacturer", "productName", "version"}
        facts = _object(row["metadata"], {"source"}, fields, path + "/metadata")
        reported = facts.keys() & fields
        if facts["source"] not in ("host", "native-descriptor") or not reported or any(not _text(facts[key]) for key in reported):
            _invalid(path + "/metadata", "Invalid reported plug-in metadata.")
    if "stateCapabilities" in row:
        caps = _object(row["stateCapabilities"], set(), {"capture", "restore"}, path + "/stateCapabilities")
        if not caps or any(type(flag) is not bool for flag in caps.values()):
            _invalid(path + "/stateCapabilities", "Invalid state capability flags.")
    if row["catalog"] is not None:
        try:
            catalog = _validate_draft_tool_parameter_catalog(row["catalog"])
        except SdkError as error:
            raise SdkError("SDK.INVALID_STRUCTURE", "Invalid embedded Parameter Catalog.", pointer=path + "/catalog") from error
        if (catalog["projectId"] != inventory["projectId"] or catalog["projectRevision"] != inventory["projectRevision"]
                or catalog["instanceId"] != row["instanceId"]
                or catalog["plugin"] != {"format": row["format"], "pluginId": row["pluginId"]}):
            _invalid(path + "/catalog", "Parameter Catalog does not bind to this instance and project revision.")


def _connection_media(edge: _Row, side: str, tracks: dict[str, dict[str, _IO]],
                      endpoints: dict[str, _IO], path: str) -> str | None:
    track_key, port_key, external_key = (side + suffix for suffix in ("TrackId", "PortId", "ExternalEndpointId"))
    if (track_key in edge) == (external_key in edge):
        _invalid(path, "Expected one track or external endpoint per side.")
    if external_key in edge:
        endpoint = endpoints.get(edge[external_key]) if _text(edge[external_key]) else None
        if endpoint is None or port_key in edge or endpoint["direction"] != ("input" if side == "source" else "output"):
            _invalid(path + "/" + external_key, "Invalid external endpoint reference.")
        return endpoint["media"]
    ports = tracks.get(edge[track_key]) if _text(edge[track_key]) else None
    if ports is None:
        _invalid(path + "/" + track_key, "Unknown routing track.")
    if port_key not in edge:
        return None
    port = ports.get(edge[port_key]) if _text(edge[port_key]) else None
    if port is None or port["direction"] != ("output" if side == "source" else "input"):
        _invalid(path + "/" + port_key, "Invalid track port reference.")
    return port["media"]


def _validate_tracks(inventory: _Row) -> dict[str, dict[str, _IO]]:
    tracks = {}
    track_ids: set[str] = set()
    instance_ids: set[str] = set()
    for index, value in enumerate(_rows(inventory["tracks"], "/tracks")):
        path = f"/tracks/{index}"
        track = _object(value, {"trackId", "trackType", "name", "enabled", "mute", "solo", "plugins"},
                        {"trackRole", "ports"}, path)
        track_id = _add_id(track["trackId"], track_ids, path + "/trackId")
        if (track["trackType"] not in _TRACK_TYPES or not isinstance(track["name"], str)
                or any(type(track[key]) is not bool for key in ("enabled", "mute", "solo"))):
            _invalid(path, "Invalid track facts.")
        if "trackRole" in track:
            role = _object(track["trackRole"], {"id", "source"}, set(), path + "/trackRole")
            if not _text(role["id"]) or role["source"] not in ("user", "host", "score"):
                _invalid(path + "/trackRole", "Invalid declared role.")
        ports = {}
        port_ids: set[str] = set()
        positions: set[int] = set()
        for port_index, value in enumerate(_rows(track.get("ports", []), path + "/ports")):
            at = f"{path}/ports/{port_index}"
            port = _object(value, {"portId", "direction", "media"}, {"channelCount"}, at)
            port_id = _add_id(port["portId"], port_ids, at + "/portId")
            ports[port_id] = _validate_io(port, at)
        tracks[track_id] = ports
        for plugin_index, value in enumerate(_rows(track["plugins"], path + "/plugins")):
            _validate_plugin(value, inventory, instance_ids, positions, f"{path}/plugins/{plugin_index}")
    return tracks


def _validate_graph(value: object, tracks: dict[str, dict[str, _IO]]) -> None:
    graph = _object(value, {"connections"}, {"externalEndpoints"}, "/routingGraph")
    endpoints = {}
    endpoint_ids: set[str] = set()
    connection_ids: set[str] = set()
    for index, value in enumerate(_rows(graph.get("externalEndpoints", []), "/routingGraph/externalEndpoints")):
        path = f"/routingGraph/externalEndpoints/{index}"
        endpoint = _object(value, {"endpointId", "direction", "media"}, {"name", "channelCount"}, path)
        if "name" in endpoint and not _text(endpoint["name"]):
            _invalid(path + "/name", "Invalid endpoint name.")
        endpoint_id = _add_id(endpoint["endpointId"], endpoint_ids, path + "/endpointId")
        endpoints[endpoint_id] = _validate_io(endpoint, path)
    for index, value in enumerate(_rows(graph["connections"], "/routingGraph/connections")):
        path = f"/routingGraph/connections/{index}"
        edge = _object(value, {"connectionId", "kind"}, {"sourceTrackId", "destinationTrackId", "sourcePortId",
                       "destinationPortId", "sourceExternalEndpointId", "destinationExternalEndpointId"}, path)
        _add_id(edge["connectionId"], connection_ids, path + "/connectionId")
        if edge["kind"] not in _CONNECTION_KINDS or not {"sourceTrackId", "destinationTrackId"} & edge.keys():
            _invalid(path, "Invalid routing kind or no track endpoint.")
        source = _connection_media(edge, "source", tracks, endpoints, path)
        destination = _connection_media(edge, "destination", tracks, endpoints, path)
        if source and destination and source != destination:
            _invalid(path, "Routing media do not match.")


def parse_draft_global_mix_inventory(source: bytes) -> DraftGlobalMixInventory:
    """Validate an inventory payload from the local pipe or MCP before selecting tracks or devices."""
    if len(source) > 128 * 1024:
        raise SdkError("SDK.RESOURCE_LIMIT", "Global mix inventory exceeds 131072 bytes.")
    inventory = _object(parse_json(source, require_number_round_trip=True),
                        {"revision", "projectId", "projectRevision", "tracks", "routingGraph"}, set(), "")
    if (not _integer(inventory["revision"], 1) or inventory["revision"] != 1 or not _text(inventory["projectId"])
            or not _integer(inventory["projectRevision"], 1)):
        _invalid("", "Invalid inventory identity or revision.")
    inventory.update(revision=1, projectRevision=int(inventory["projectRevision"]))
    _validate_graph(inventory["routingGraph"], _validate_tracks(inventory))
    return cast(DraftGlobalMixInventory, inventory)


class DraftGlobalMixParameterQuery(TypedDict, total=False):
    """Exact-match filters over host-declared facts and authorized Parameter Catalogs."""

    trackId: str
    trackType: _TrackType
    roleId: str
    routesToTrackId: str
    instanceId: str
    format: str
    pluginId: str
    pluginKind: Literal["effect", "instrument", "unknown"]
    manufacturer: str
    productName: str
    semanticId: str
    semanticSource: Literal["vendor", "adapter", "host"]
    parameterType: Literal["number", "boolean", "choice"]
    unit: str
    writableOnly: bool


class _ParameterTarget(TypedDict):
    trackId: str
    instanceId: str
    format: str
    pluginId: str
    catalogRevision: int
    parameterId: str


class DraftGlobalMixParameterSelection(TypedDict):
    """Selected parameter identities bound to one project revision and each instance's catalog revision."""

    projectId: str
    projectRevision: int
    targets: list[_ParameterTarget]


_QUERY_TEXT_FIELDS = {"trackId", "roleId", "routesToTrackId", "instanceId", "format", "pluginId", "manufacturer",
                      "productName", "semanticId", "unit"}
_QUERY_ENUMS = {"trackType": _TRACK_TYPES, "pluginKind": ("effect", "instrument", "unknown"),
                "semanticSource": ("vendor", "adapter", "host"), "parameterType": ("number", "boolean", "choice")}


def _valid_query_field(name: str, value: object) -> bool:
    if name == "writableOnly":
        return type(value) is bool
    if name in _QUERY_ENUMS:
        return value in _QUERY_ENUMS[name]
    return name in _QUERY_TEXT_FIELDS and _text(value)


def _matches(expected: str | None, found: str | None) -> bool:
    return expected is None or expected == found


def select_draft_global_mix_parameters(
    inventory: DraftGlobalMixInventory, query: DraftGlobalMixParameterQuery | None = None,
) -> DraftGlobalMixParameterSelection:
    """Select existing parameter targets from a validated snapshot without editing the project."""
    if query is None:
        query = {}
    if not isinstance(query, dict) or any(not _valid_query_field(name, value) for name, value in query.items()):
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected recognized inventory filters and valid values.")
    destination = query.get("routesToTrackId")
    sources = set()
    if destination is not None:
        sources = {edge["sourceTrackId"] for edge in inventory["routingGraph"]["connections"]
                   if "sourceTrackId" in edge and edge.get("destinationTrackId") == destination}
    targets: list[_ParameterTarget] = []
    for track in inventory["tracks"]:
        role = track.get("trackRole")
        if (not _matches(query.get("trackId"), track["trackId"]) or not _matches(query.get("trackType"), track["trackType"])
                or not _matches(query.get("roleId"), role["id"] if role else None)
                or (destination is not None and track["trackId"] not in sources)):
            continue
        for plugin in track["plugins"]:
            catalog = plugin["catalog"]
            metadata = plugin.get("metadata")
            if (catalog is None or not _matches(query.get("instanceId"), plugin["instanceId"])
                    or not _matches(query.get("format"), plugin["format"]) or not _matches(query.get("pluginId"), plugin["pluginId"])
                    or not _matches(query.get("pluginKind"), plugin["kind"])
                    or not _matches(query.get("manufacturer"), metadata.get("manufacturer") if metadata else None)
                    or not _matches(query.get("productName"), metadata.get("productName") if metadata else None)):
                continue
            for parameter in catalog["parameters"]:
                semantic = parameter.get("semantic")
                access = parameter["access"]
                if (not _matches(query.get("semanticId"), semantic["id"] if semantic else None)
                        or not _matches(query.get("semanticSource"), semantic["source"] if semantic else None)
                        or not _matches(query.get("parameterType"), parameter["type"])
                        or not _matches(query.get("unit"), parameter["unit"] if parameter["type"] == "number" else None)
                        or (query.get("writableOnly") and not (access["read"] and access["write"]))):
                    continue
                targets.append({
                    "trackId": track["trackId"], "instanceId": plugin["instanceId"], "format": plugin["format"],
                    "pluginId": plugin["pluginId"], "catalogRevision": catalog["catalogRevision"], "parameterId": parameter["id"],
                })
    return {"projectId": inventory["projectId"], "projectRevision": inventory["projectRevision"], "targets": targets}
