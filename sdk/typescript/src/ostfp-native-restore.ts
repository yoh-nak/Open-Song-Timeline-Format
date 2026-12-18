import { SdkError } from "./errors.js";
import type { CoreReadVersion } from "./core.js";
import type { OstfpInspection } from "./package.js";

export interface OstfpNativeRestoreRequest {
  readonly channelId: string;
  readonly deviceId: string;
  readonly expectedArchiveSha256: string;
  readonly renderer: {
    readonly format: string;
    readonly pluginId: string;
    readonly version?: string;
    readonly namespace?: string;
  } | null;
}

/** Bind a host's renderer observation to an active saved device and an exact archive. */
export async function assessOstfpNativeRestore(
  project: OstfpInspection<CoreReadVersion>, request: OstfpNativeRestoreRequest,
) {
  if (typeof request !== "object" || request === null || Array.isArray(request)) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected a native restore request.");
  }
  for (const field of ["channelId", "deviceId"] as const) {
    if (typeof request[field] !== "string" || request[field].length === 0) {
      throw new SdkError("SDK.INVALID_ARGUMENT", "Expected a nonempty " + field + ".", "/" + field);
    }
  }
  const { channelId, deviceId, expectedArchiveSha256, renderer } = request;
  if (typeof expectedArchiveSha256 !== "string" || expectedArchiveSha256.length !== 64 ||
      !/^[a-f0-9]{64}$/u.test(expectedArchiveSha256)) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected a lowercase SHA-256 archive pin.", "/expectedArchiveSha256");
  }
  if (renderer !== null && (typeof renderer !== "object" || Array.isArray(renderer) ||
      typeof renderer.format !== "string" || renderer.format.length === 0 ||
      typeof renderer.pluginId !== "string" || renderer.pluginId.length === 0 ||
      (["version", "namespace"] as const).some(key => key in renderer &&
        (typeof renderer[key] !== "string" || !renderer[key])))) {
    throw new SdkError("SDK.INVALID_ARGUMENT", "Expected an observed renderer or a completed scan with no match.", "/renderer");
  }

  const archiveIdentity = await project.original.identify();
  const target: {
    channelId: string; deviceId: string; archiveIdentity: typeof archiveIdentity;
    onUnavailable?: string | null; savedRenderer?: Record<string, unknown>;
    savedState?: { assetId: string; sha256: string; byteLength: number };
  } = { channelId, deviceId, archiveIdentity };
  const blocked = (reason: string, code: string, pointer: string, cause: string) => ({
    ...target, status: "blocked" as const, reason, findings: [{ code, pointer, targetId: deviceId, cause }],
  });
  if (archiveIdentity.sha256 !== expectedArchiveSha256) {
    return blocked("archive-review-required", "SDK.STALE_ARTIFACT", "/expectedArchiveSha256",
      "The archive changed since the reviewed input.");
  }
  let chain;
  try {
    chain = project.inspectProductionDeviceChain(channelId);
  } catch (error) {
    if (!(error instanceof SdkError) || error.diagnostic.code !== "SDK.UNRESOLVED_RESOURCE") throw error;
    return blocked("channel-unresolved", "SDK.UNRESOLVED_RESOURCE", "/channelId",
      "The inspected archive does not declare this Production channel.");
  }
  const slot = chain.find(entry => entry.deviceId === deviceId);
  if (!slot) {
    return blocked("device-unresolved", "SDK.UNRESOLVED_RESOURCE", "/deviceId",
      "The device is not on the selected Production channel.");
  }
  target.onUnavailable = slot.onUnavailable;
  if (!slot.enabled || slot.bypass) {
    return blocked("device-inactive", "SDK.UNSUPPORTED_FORMAT", "/deviceId", "The saved device is disabled or bypassed.");
  }
  if (!slot.plugin) {
    return blocked("saved-renderer-absent", "SDK.UNSUPPORTED_FORMAT", "/deviceId",
      "The saved device has no native renderer identity.");
  }
  const { format, pluginId, version, namespace } = slot.plugin;
  target.savedRenderer = { format, pluginId, ...(version === undefined ? {} : { version }),
    ...(namespace === undefined ? {} : { namespace }) };
  if (slot.state?.status !== "bound" || slot.stateBytes === null) {
    return blocked("state-unresolved", "SDK.UNRESOLVED_RESOURCE", "/deviceId",
      "No verified native state bytes are bound to the saved device.");
  }
  target.savedState = { assetId: slot.state.assetId, ...await slot.stateBytes.identify() };
  if (renderer === null) {
    return blocked("renderer-unavailable", "SDK.UNRESOLVED_RESOURCE", "/renderer",
      "The receiving host reports no matching renderer.");
  }
  for (const field of ["format", "pluginId"] as const) {
    if (renderer[field] !== slot.plugin[field]) {
      return blocked("renderer-mismatch", "SDK.UNSUPPORTED_FORMAT", "/renderer/" + field,
        "The observed renderer does not match the saved device.");
    }
  }
  if (namespace !== undefined && namespace !== renderer.namespace) {
    return blocked("renderer-mismatch", "SDK.UNSUPPORTED_FORMAT", "/renderer/namespace",
      "The observed renderer does not match the saved device.");
  }
  return { ...target, status: "requires-check" as const,
    reason: version !== undefined && version !== renderer.version
      ? "renderer-version-review-required" : "apply-and-verify-native-state", findings: [] };
}
