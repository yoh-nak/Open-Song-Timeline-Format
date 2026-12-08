import { SdkError } from "./errors.js";
import { parseJson } from "./json.js";

interface ParameterFields {
  readonly id: string;
  readonly name: string;
  readonly description?: string;
  readonly semantic?: { readonly id: string; readonly source: "vendor" | "adapter" | "host" };
  readonly access: {
    readonly read: boolean;
    readonly write: boolean;
    readonly automate: boolean;
    readonly modulate: boolean;
  };
}

/** A parameter exposed by a host's current read grant. */
export type DraftToolParameter = ParameterFields & (
  { readonly type: "number"; readonly value?: number; readonly minimum: number; readonly maximum: number;
    readonly unit: string; readonly conversion?: { readonly kind: "linear"; readonly nativeUnit: string;
      readonly nativeMinimum: number; readonly nativeMaximum: number } } |
  { readonly type: "boolean"; readonly value?: boolean } |
  { readonly type: "choice"; readonly value?: string;
    readonly choices: readonly { readonly id: string; readonly label: string }[] }
);

/** A typed snapshot for one open project, plug-in instance and catalog revision. */
export interface DraftToolParameterCatalog {
  readonly revision: 1;
  readonly projectId: string;
  readonly instanceId: string;
  readonly projectRevision: number;
  readonly catalogRevision: number;
  readonly plugin: { readonly format: string; readonly pluginId: string };
  readonly parameters: readonly DraftToolParameter[];
}

type Fields = Record<string, unknown>;

function invalid(message: string, pointer: string): never {
  throw new SdkError("SDK.INVALID_STRUCTURE", message, pointer);
}

function object(value: unknown, pointer: string): Fields {
  if (!value || typeof value !== "object" || Array.isArray(value)) invalid("Expected a catalog object.", pointer);
  return value as Fields;
}

function fields(value: Fields, required: readonly string[], optional: readonly string[], pointer: string): void {
  if (required.some(key => !Object.hasOwn(value, key)) ||
      Object.keys(value).some(key => !required.includes(key) && !optional.includes(key))) {
    invalid("Missing or unknown catalog fields.", pointer);
  }
}

const text = (value: unknown): value is string => typeof value === "string" && value.length > 0;
const finite = (value: unknown): value is number => typeof value === "number" && Number.isFinite(value);
const revision = (value: unknown): boolean => typeof value === "number" && Number.isSafeInteger(value) && value > 0;
const common = ["id", "name", "type", "access"];
const optional = ["description", "semantic", "value"];
const rights = ["read", "write", "automate", "modulate"];

function validateParameter(row: Fields, pointer: string) {
  const access = object(row.access, pointer + "/access");
  fields(access, rights, [], pointer + "/access");
  if (rights.some(key => typeof access[key] !== "boolean")) invalid("Expected boolean capability flags.", pointer + "/access");
  if (Object.hasOwn(row, "value") !== access.read) invalid("Current value requires the read grant.", pointer + "/value");
  if (!text(row.id) || !text(row.name) || (Object.hasOwn(row, "description") && !text(row.description))) {
    invalid("Expected nonempty parameter ID and text fields.", pointer);
  }
  if (Object.hasOwn(row, "semantic")) {
    const semantic = object(row.semantic, pointer + "/semantic");
    fields(semantic, ["id", "source"], [], pointer + "/semantic");
    if (!text(semantic.id) || !["vendor", "adapter", "host"].some(source => source === semantic.source)) {
      invalid("Expected a semantic identifier and provenance.", pointer + "/semantic");
    }
  }
  switch (row.type) {
    case "number": {
      fields(row, [...common, "minimum", "maximum", "unit"], [...optional, "conversion"], pointer);
      const { minimum, maximum, unit, value } = row;
      if (!finite(minimum) || !finite(maximum) || minimum > maximum || !Number.isFinite(maximum - minimum) ||
          !text(unit) || (access.read && (!finite(value) || value < minimum || value > maximum))) {
        invalid("Invalid numeric domain, unit or value.", pointer);
      }
      if (Object.hasOwn(row, "conversion")) {
        const path = pointer + "/conversion";
        const conversion = object(row.conversion, path);
        fields(conversion, ["kind", "nativeUnit", "nativeMinimum", "nativeMaximum"], [], path);
        const { kind, nativeUnit, nativeMinimum, nativeMaximum } = conversion;
        if (kind !== "linear" || !text(nativeUnit) || !finite(nativeMinimum) || !finite(nativeMaximum) ||
            nativeMinimum >= nativeMaximum || !Number.isFinite(nativeMaximum - nativeMinimum) || minimum === maximum) {
          invalid("Expected a finite increasing interval for a linear conversion.", path);
        }
      }
      break;
    }
    case "boolean":
      fields(row, common, optional, pointer);
      if (access.read && typeof row.value !== "boolean") invalid("Expected a boolean value.", pointer + "/value");
      break;
    case "choice": {
      fields(row, [...common, "choices"], optional, pointer);
      if (!Array.isArray(row.choices) || !row.choices.length) invalid("Expected at least one choice.", pointer + "/choices");
      const ids = new Set<string>();
      for (const [index, value] of row.choices.entries()) {
        const path = `${pointer}/choices/${index}`;
        const choice = object(value, path);
        fields(choice, ["id", "label"], [], path);
        if (!text(choice.id) || !text(choice.label) || ids.has(choice.id)) invalid("Invalid or repeated choice ID.", path);
        ids.add(choice.id);
      }
      if (access.read && (!text(row.value) || !ids.has(row.value))) invalid("Value is not a choice ID.", pointer + "/value");
      break;
    }
    default:
      invalid("Unknown parameter type.", pointer + "/type");
  }
}

/** Read a bounded draft parameter catalog and validate values against the declared domains. */
export function parseDraftToolParameterCatalog(source: Uint8Array): DraftToolParameterCatalog {
  if (source.byteLength > 65536) throw new SdkError("SDK.RESOURCE_LIMIT", "OSTF Tools parameter catalog exceeds 65536 bytes.");
  return validateDraftToolParameterCatalog(parseJson(source, "round-trip"));
}

/** Validate a catalog inside an already bounded and decoded snapshot. */
export function validateDraftToolParameterCatalog(input: unknown): DraftToolParameterCatalog {
  const value = object(input, "");
  fields(value, ["revision", "projectId", "instanceId", "projectRevision", "catalogRevision", "plugin", "parameters"], [], "");
  if (value.revision !== 1 || !text(value.projectId) || !text(value.instanceId) ||
      !revision(value.projectRevision) || !revision(value.catalogRevision) || !Array.isArray(value.parameters)) {
    invalid("Invalid parameter catalog identity or revision.", "");
  }
  const plugin = object(value.plugin, "/plugin");
  fields(plugin, ["format", "pluginId"], [], "/plugin");
  if (!text(plugin.format) || !text(plugin.pluginId)) invalid("Expected native format and plug-in ID.", "/plugin");
  const ids = new Set<unknown>();
  for (const [index, parameter] of value.parameters.entries()) {
    const pointer = `/parameters/${index}`;
    const row = object(parameter, pointer);
    validateParameter(row, pointer);
    if (ids.has(row.id)) invalid("Repeated parameter ID.", pointer + "/id");
    ids.add(row.id);
  }
  return value as unknown as DraftToolParameterCatalog;
}
