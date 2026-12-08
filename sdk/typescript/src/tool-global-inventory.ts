import { SdkError } from "./errors.js";
import { parseJson } from "./json.js";
import { type DraftToolParameterCatalog, validateDraftToolParameterCatalog } from "./tool-parameter-catalog.js";

const trackTypes = ["instrument", "midi", "audio", "return", "bus", "submix", "master", "auxiliary", "host-defined"] as const;
const connectionKinds = ["input", "output", "send", "receive", "sidechain"] as const;
const limits = 128 * 1024;

interface Io {
  readonly direction: "input" | "output";
  readonly media: "audio" | "midi";
  readonly channelCount?: number;
}
interface Port extends Io { readonly portId: string }
interface ExternalEndpoint extends Io { readonly endpointId: string; readonly name?: string }
interface Plugin {
  readonly instanceId: string;
  readonly format: string;
  readonly pluginId: string;
  readonly kind: "instrument" | "effect" | "unknown";
  readonly bypass: boolean;
  readonly position: number;
  readonly metadata?: { readonly source: "host" | "native-descriptor"; readonly manufacturer?: string;
    readonly productName?: string; readonly version?: string };
  readonly stateCapabilities?: { readonly capture?: boolean; readonly restore?: boolean };
  readonly catalog: DraftToolParameterCatalog | null;
}
interface Track {
  readonly trackId: string;
  readonly trackType: typeof trackTypes[number];
  readonly name: string;
  readonly enabled: boolean;
  readonly mute: boolean;
  readonly solo: boolean;
  readonly trackRole?: { readonly id: string; readonly source: "user" | "host" | "score" };
  readonly ports?: readonly Port[];
  readonly plugins: readonly Plugin[];
}
type Source = { readonly sourceTrackId: string; readonly sourcePortId?: string } |
  { readonly sourceExternalEndpointId: string };
type Destination = { readonly destinationTrackId: string; readonly destinationPortId?: string } |
  { readonly destinationExternalEndpointId: string };
type Connection = Source & Destination & { readonly connectionId: string; readonly kind: typeof connectionKinds[number] };

/** One host-authorized mix snapshot at a single project revision. */
export interface DraftGlobalMixInventory {
  readonly revision: 1;
  readonly projectId: string;
  readonly projectRevision: number;
  readonly tracks: readonly Track[];
  readonly routingGraph: { readonly connections: readonly Connection[]; readonly externalEndpoints?: readonly ExternalEndpoint[] };
}

type Row = Record<string, unknown>;
const owns = Object.hasOwn;
const text = (value: unknown): value is string => typeof value === "string" && value.length > 0;
const integer = (value: unknown, min: number): boolean =>
  typeof value === "number" && Number.isSafeInteger(value) && value >= min;
const among = (value: unknown, choices: readonly string[]): boolean => choices.some(choice => choice === value);

function invalid(pointer: string, message: string): never {
  throw new SdkError("SDK.INVALID_STRUCTURE", message, pointer);
}

function object(value: unknown, required: readonly string[], optional: readonly string[], path: string): Row {
  if (!value || typeof value !== "object" || Array.isArray(value) || required.some(key => !owns(value, key)) ||
      Object.keys(value).some(key => !required.includes(key) && !optional.includes(key))) {
    invalid(path, "Missing or unknown inventory fields.");
  }
  return value as Row;
}

function rows(value: unknown, path: string): readonly unknown[] {
  if (!Array.isArray(value)) invalid(path, "Expected an inventory array.");
  return value;
}

function addId(value: unknown, ids: Set<string>, path: string): string {
  if (!text(value) || ids.has(value)) invalid(path, "Invalid or repeated inventory ID.");
  ids.add(value);
  return value;
}

function validateIo(row: Row, path: string): Io {
  if (!among(row.direction, ["input", "output"]) || !among(row.media, ["audio", "midi"]) ||
      (owns(row, "channelCount") && (row.media !== "audio" || !integer(row.channelCount, 1)))) {
    invalid(path, "Invalid inventory direction, media or audio channel count.");
  }
  return row as unknown as Io;
}

function validatePlugin(value: unknown, inventory: Row, ids: Set<string>, positions: Set<unknown>, path: string) {
  const row = object(value, ["instanceId", "format", "pluginId", "kind", "bypass", "position", "catalog"],
    ["metadata", "stateCapabilities"], path);
  addId(row.instanceId, ids, path + "/instanceId");
  if (!text(row.format) || !text(row.pluginId) || !among(row.kind, ["effect", "instrument", "unknown"]) ||
      typeof row.bypass !== "boolean" || !integer(row.position, 0) || positions.has(row.position)) {
    invalid(path, "Invalid plug-in placement.");
  }
  positions.add(row.position);
  if (owns(row, "metadata")) {
    const fields = ["manufacturer", "productName", "version"];
    const facts = object(row.metadata, ["source"], fields, path + "/metadata");
    const reported = fields.filter(key => owns(facts, key));
    if (!among(facts.source, ["host", "native-descriptor"]) || !reported.length || reported.some(key => !text(facts[key]))) {
      invalid(path + "/metadata", "Invalid reported plug-in metadata.");
    }
  }
  if (owns(row, "stateCapabilities")) {
    const caps = object(row.stateCapabilities, [], ["capture", "restore"], path + "/stateCapabilities");
    if (!Object.keys(caps).length || Object.values(caps).some(value => typeof value !== "boolean")) {
      invalid(path + "/stateCapabilities", "Invalid state capability flags.");
    }
  }
  if (row.catalog !== null) {
    let catalog;
    try {
      catalog = validateDraftToolParameterCatalog(row.catalog);
    } catch (error) {
      if (error instanceof SdkError) {
        invalid(path + "/catalog", "Invalid embedded Parameter Catalog.");
      }
      throw error;
    }
    if (catalog.projectId !== inventory.projectId || catalog.projectRevision !== inventory.projectRevision ||
        catalog.instanceId !== row.instanceId || catalog.plugin.format !== row.format || catalog.plugin.pluginId !== row.pluginId) {
      invalid(path + "/catalog", "Parameter Catalog does not bind to this instance and project revision.");
    }
  }
}

function connectionMedia(edge: Row, side: "source" | "destination", tracks: Map<string, Map<string, Io>>,
                         endpoints: Map<string, Io>, path: string): string | undefined {
  const trackKey = side + "TrackId", portKey = side + "PortId", externalKey = side + "ExternalEndpointId";
  if (owns(edge, trackKey) === owns(edge, externalKey)) invalid(path, "Expected one track or external endpoint per side.");
  if (owns(edge, externalKey)) {
    const id = edge[externalKey];
    const endpoint = text(id) ? endpoints.get(id) : undefined;
    if (!endpoint || owns(edge, portKey) || endpoint.direction !== (side === "source" ? "input" : "output")) {
      invalid(path + "/" + externalKey, "Invalid external endpoint reference.");
    }
    return endpoint.media;
  }
  const id = edge[trackKey];
  const ports = text(id) ? tracks.get(id) : undefined;
  if (!ports) invalid(path + "/" + trackKey, "Unknown routing track.");
  if (!owns(edge, portKey)) return undefined;
  const portId = edge[portKey];
  const port = text(portId) ? ports.get(portId) : undefined;
  if (!port || port.direction !== (side === "source" ? "output" : "input")) {
    invalid(path + "/" + portKey, "Invalid track port reference.");
  }
  return port.media;
}

/** Validate an inventory payload from the local pipe or MCP before selecting tracks or devices. */
export function parseDraftGlobalMixInventory(source: Uint8Array): DraftGlobalMixInventory {
  if (source.byteLength > limits) throw new SdkError("SDK.RESOURCE_LIMIT", "Global mix inventory exceeds 131072 bytes.");
  const inventory = object(parseJson(source, "round-trip"),
    ["revision", "projectId", "projectRevision", "tracks", "routingGraph"], [], "");
  if (inventory.revision !== 1 || !text(inventory.projectId) || !integer(inventory.projectRevision, 1)) {
    invalid("", "Invalid inventory identity or revision.");
  }
  const trackIds = new Set<string>(), instanceIds = new Set<string>(), tracks = new Map<string, Map<string, Io>>();
  for (const [index, value] of rows(inventory.tracks, "/tracks").entries()) {
    const path = `/tracks/${index}`;
    const track = object(value, ["trackId", "trackType", "name", "enabled", "mute", "solo", "plugins"], ["trackRole", "ports"], path);
    const id = addId(track.trackId, trackIds, path + "/trackId");
    if (!among(track.trackType, trackTypes) || typeof track.name !== "string" ||
        ["enabled", "mute", "solo"].some(key => typeof track[key] !== "boolean")) invalid(path, "Invalid track facts.");
    if (owns(track, "trackRole")) {
      const role = object(track.trackRole, ["id", "source"], [], path + "/trackRole");
      if (!text(role.id) || !among(role.source, ["user", "host", "score"])) invalid(path + "/trackRole", "Invalid declared role.");
    }
    const ports = new Map<string, Io>(), portIds = new Set<string>(), positions = new Set<unknown>();
    for (const [portIndex, value] of (owns(track, "ports") ? rows(track.ports, path + "/ports") : []).entries()) {
      const at = `${path}/ports/${portIndex}`;
      const port = object(value, ["portId", "direction", "media"], ["channelCount"], at);
      ports.set(addId(port.portId, portIds, at + "/portId"), validateIo(port, at));
    }
    tracks.set(id, ports);
    for (const [pluginIndex, value] of rows(track.plugins, path + "/plugins").entries()) {
      validatePlugin(value, inventory, instanceIds, positions, `${path}/plugins/${pluginIndex}`);
    }
  }
  const graph = object(inventory.routingGraph, ["connections"], ["externalEndpoints"], "/routingGraph");
  const endpoints = new Map<string, Io>(), endpointIds = new Set<string>(), connectionIds = new Set<string>();
  const external = owns(graph, "externalEndpoints") ? rows(graph.externalEndpoints, "/routingGraph/externalEndpoints") : [];
  for (const [index, value] of external.entries()) {
    const path = `/routingGraph/externalEndpoints/${index}`;
    const endpoint = object(value, ["endpointId", "direction", "media"], ["name", "channelCount"], path);
    if (owns(endpoint, "name") && !text(endpoint.name)) invalid(path + "/name", "Invalid endpoint name.");
    endpoints.set(addId(endpoint.endpointId, endpointIds, path + "/endpointId"), validateIo(endpoint, path));
  }
  for (const [index, value] of rows(graph.connections, "/routingGraph/connections").entries()) {
    const path = `/routingGraph/connections/${index}`;
    const edge = object(value, ["connectionId", "kind"], ["sourceTrackId", "destinationTrackId", "sourcePortId",
      "destinationPortId", "sourceExternalEndpointId", "destinationExternalEndpointId"], path);
    addId(edge.connectionId, connectionIds, path + "/connectionId");
    if (!among(edge.kind, connectionKinds) || (!owns(edge, "sourceTrackId") && !owns(edge, "destinationTrackId"))) {
      invalid(path, "Invalid routing kind or no track endpoint.");
    }
    const sourceMedia = connectionMedia(edge, "source", tracks, endpoints, path);
    const destinationMedia = connectionMedia(edge, "destination", tracks, endpoints, path);
    if (sourceMedia && destinationMedia && sourceMedia !== destinationMedia) invalid(path, "Routing media do not match.");
  }
  return inventory as unknown as DraftGlobalMixInventory;
}

/** Exact-match filters over host-declared facts and authorized Parameter Catalogs. */
export interface DraftGlobalMixParameterQuery {
  readonly trackId?: string;
  readonly trackType?: Track["trackType"];
  readonly roleId?: string;
  readonly routesToTrackId?: string;
  readonly instanceId?: string;
  readonly format?: string;
  readonly pluginId?: string;
  readonly pluginKind?: Plugin["kind"];
  readonly manufacturer?: string;
  readonly productName?: string;
  readonly semanticId?: string;
  readonly semanticSource?: "vendor" | "adapter" | "host";
  readonly parameterType?: "number" | "boolean" | "choice";
  readonly unit?: string;
  readonly writableOnly?: boolean;
}

/** Selected parameter identities bound to one project revision and each instance's catalog revision. */
export interface DraftGlobalMixParameterSelection {
  readonly projectId: string;
  readonly projectRevision: number;
  readonly targets: readonly {
    readonly trackId: string;
    readonly instanceId: string;
    readonly format: string;
    readonly pluginId: string;
    readonly catalogRevision: number;
    readonly parameterId: string;
  }[];
}

const queryTextFields = ["trackId", "roleId", "routesToTrackId", "instanceId", "format", "pluginId", "manufacturer",
  "productName", "semanticId", "unit"];
const queryEnums: Record<string, readonly string[]> = {
  trackType: trackTypes, pluginKind: ["effect", "instrument", "unknown"], semanticSource: ["vendor", "adapter", "host"],
  parameterType: ["number", "boolean", "choice"],
};

function validQueryField(name: string, value: unknown): boolean {
  if (name === "writableOnly") return typeof value === "boolean";
  if (owns(queryEnums, name)) return among(value, queryEnums[name]!);
  return queryTextFields.includes(name) && text(value);
}

function matches(expected: string | undefined, found: string | undefined): boolean {
  return expected === undefined || expected === found;
}

/** Select existing parameter targets from a validated snapshot without editing the project. */
export function selectDraftGlobalMixParameters(
  inventory: DraftGlobalMixInventory, query: DraftGlobalMixParameterQuery = {},
): DraftGlobalMixParameterSelection {
  if (!query || typeof query !== "object" || ![null, Object.prototype].includes(Object.getPrototypeOf(query)) ||
      Object.entries(query).some(([name, value]) => !validQueryField(name, value))) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected recognized inventory filters and valid values.");
  }
  const sources = new Set<string>();
  if (query.routesToTrackId !== undefined) {
    for (const edge of inventory.routingGraph.connections) {
      if ("sourceTrackId" in edge && "destinationTrackId" in edge && edge.destinationTrackId === query.routesToTrackId) {
        sources.add(edge.sourceTrackId);
      }
    }
  }
  const targets = [];
  for (const track of inventory.tracks) {
    if (!matches(query.trackId, track.trackId) || !matches(query.trackType, track.trackType) ||
        !matches(query.roleId, track.trackRole?.id) || (query.routesToTrackId !== undefined && !sources.has(track.trackId))) continue;
    for (const plugin of track.plugins) {
      if (!plugin.catalog || !matches(query.instanceId, plugin.instanceId) || !matches(query.format, plugin.format) ||
          !matches(query.pluginId, plugin.pluginId) || !matches(query.pluginKind, plugin.kind) ||
          !matches(query.manufacturer, plugin.metadata?.manufacturer) || !matches(query.productName, plugin.metadata?.productName)) continue;
      for (const parameter of plugin.catalog.parameters) {
        if (!matches(query.semanticId, parameter.semantic?.id) || !matches(query.semanticSource, parameter.semantic?.source) ||
            !matches(query.parameterType, parameter.type) || !matches(query.unit, parameter.type === "number" ? parameter.unit : undefined) ||
            (query.writableOnly && !(parameter.access.read && parameter.access.write))) continue;
        targets.push({
          trackId: track.trackId, instanceId: plugin.instanceId, format: plugin.format, pluginId: plugin.pluginId,
          catalogRevision: plugin.catalog.catalogRevision, parameterId: parameter.id,
        });
      }
    }
  }
  return { projectId: inventory.projectId, projectRevision: inventory.projectRevision, targets };
}
