import { sdkModule } from "./reference-sdk.mjs";

const { parseDraftToolParameterCatalog } = await import(sdkModule("plugin-entry.js"));

export function readCatalogReply(source, { instanceId, plugin, projectId, projectRevision }) {
  const catalog = parseDraftToolParameterCatalog(source);
  if (catalog.instanceId !== instanceId ||
      (plugin && (plugin.format !== catalog.plugin.format || plugin.pluginId !== catalog.plugin.pluginId)) ||
      (projectId !== undefined && projectId !== catalog.projectId) ||
      (projectRevision !== undefined && projectRevision !== catalog.projectRevision)) {
    throw new Error("catalog identity does not match request");
  }
  return catalog;
}
