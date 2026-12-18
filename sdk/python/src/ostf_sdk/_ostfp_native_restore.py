"""Assess an active native device's saved state before a host attempts restoration."""

from collections.abc import Mapping
import re

from . import SdkError
from ._package import OstfpInspection


def assess_ostfp_native_restore(project: OstfpInspection, request: Mapping[str, object]) -> dict[str, object]:
    """Bind a host's renderer observation to an active saved device and an exact archive."""
    if not isinstance(request, Mapping):
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected a native restore request.")
    for field in ("channelId", "deviceId"):
        value = request.get(field)
        if not isinstance(value, str) or not value:
            raise SdkError("SDK.INVALID_ARGUMENT", f"Expected a nonempty {field}.", pointer=f"/{field}")
    pin = request.get("expectedArchiveSha256")
    if not isinstance(pin, str) or re.fullmatch(r"[a-f0-9]{64}", pin) is None:
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected a lowercase SHA-256 archive pin.", pointer="/expectedArchiveSha256")
    renderer = request.get("renderer")
    if "renderer" not in request or (renderer is not None and (
        not isinstance(renderer, Mapping)
        or any(not isinstance(renderer.get(key), str) or not renderer[key] for key in ("format", "pluginId"))
        or any(key in renderer and (not isinstance(renderer[key], str) or not renderer[key])
               for key in ("version", "namespace"))
    )):
        raise SdkError("SDK.INVALID_ARGUMENT", "Expected an observed renderer or a completed scan with no match.",
                       pointer="/renderer")

    channel_id, device_id = request["channelId"], request["deviceId"]
    identity = project.original.identify()
    target: dict[str, object] = {"channelId": channel_id, "deviceId": device_id, "archiveIdentity": identity.as_dict()}

    def blocked(reason, code, pointer, cause):
        return {**target, "status": "blocked", "reason": reason,
                "findings": [{"code": code, "pointer": pointer, "targetId": device_id, "cause": cause}]}

    if identity.sha256 != pin:
        return blocked("archive-review-required", "SDK.STALE_ARTIFACT", "/expectedArchiveSha256",
                       "The archive changed since the reviewed input.")
    try:
        chain = project.inspect_production_device_chain(channel_id)
    except SdkError as error:
        if error.diagnostic.code != "SDK.UNRESOLVED_RESOURCE":
            raise
        return blocked("channel-unresolved", "SDK.UNRESOLVED_RESOURCE", "/channelId",
                       "The inspected archive does not declare this Production channel.")
    slot = next((entry for entry in chain if entry.device_id == device_id), None)
    if slot is None:
        return blocked("device-unresolved", "SDK.UNRESOLVED_RESOURCE", "/deviceId",
                       "The device is not on the selected Production channel.")
    target["onUnavailable"] = slot.on_unavailable
    if not slot.enabled or slot.bypass:
        return blocked("device-inactive", "SDK.UNSUPPORTED_FORMAT", "/deviceId",
                       "The saved device is disabled or bypassed.")
    if not slot.plugin:
        return blocked("saved-renderer-absent", "SDK.UNSUPPORTED_FORMAT", "/deviceId",
                       "The saved device has no native renderer identity.")
    target["savedRenderer"] = {field: slot.plugin[field] for field in ("format", "pluginId", "version", "namespace")
                               if field in slot.plugin}
    if slot.state is None or slot.state.status != "bound" or slot.state_bytes is None:
        return blocked("state-unresolved", "SDK.UNRESOLVED_RESOURCE", "/deviceId",
                       "No verified native state bytes are bound to the saved device.")
    target["savedState"] = {"assetId": slot.state.asset_id, **slot.state_bytes.identify().as_dict()}
    if renderer is None:
        return blocked("renderer-unavailable", "SDK.UNRESOLVED_RESOURCE", "/renderer",
                       "The receiving host reports no matching renderer.")
    for field in ("format", "pluginId"):
        if renderer[field] != slot.plugin.get(field):
            return blocked("renderer-mismatch", "SDK.UNSUPPORTED_FORMAT", f"/renderer/{field}",
                           "The observed renderer does not match the saved device.")
    if "namespace" in slot.plugin and renderer.get("namespace") != slot.plugin["namespace"]:
        return blocked("renderer-mismatch", "SDK.UNSUPPORTED_FORMAT", "/renderer/namespace",
                       "The observed renderer does not match the saved device.")
    version_review = "version" in slot.plugin and slot.plugin["version"] != renderer.get("version")
    return {**target, "status": "requires-check",
            "reason": "renderer-version-review-required" if version_review else "apply-and-verify-native-state",
            "findings": []}
