"""Stage a single sidechain gain edit in the bounded CLAP reference fixture."""

from hashlib import sha256
from io import BytesIO
import json
from zipfile import ZIP_STORED, ZipFile

from ostf_sdk import inspect_edition_ostfp
from native_plugin_state_package import LIMITS, PRODUCTION


def stage_detector_gain(source, expected, route_id, device_id, gain_db):
    if type(gain_db) not in (int, float) or not -120 <= gain_db <= 24:
        raise ValueError("Sidechain gain must be between −120 and 24 dB")
    project = inspect_edition_ostfp(source, LIMITS)
    if project.original.identify() != expected:
        raise ValueError("Saved archive identity has changed")
    manifest = json.loads(project.read_member("manifest.json").copy_bytes())
    document, = manifest["documents"]
    if document["role"] != "productionSession" or document["path"] != PRODUCTION or "history" in manifest:
        raise ValueError("Fixture requires one Production Session and no migration history")
    production = json.loads(project.read_member(PRODUCTION).copy_bytes())
    if any(field in production for field in ("audioModel", "automation", "hostExtensions")):
        raise ValueError("Fixture excludes audio processing plans, automation and host extensions")
    routing = project.production_routing
    if routing is None or routing.issues or routing.cycle_status != "not-detected":
        raise ValueError("Saved detector route must resolve in an acyclic project")
    link, = [row for row in production["sidechainConnections"] if row["id"] == route_id]
    if not link["enabled"] or link["targetDeviceId"] != device_id:
        raise ValueError("Detector route does not address the selected active device")
    if link["gainDb"] == gain_db:
        return source

    link["gainDb"] = gain_db
    updated_production = json.dumps(production, separators=(",", ":")).encode()
    document["sha256"] = sha256(updated_production).hexdigest()
    replacements = {PRODUCTION: updated_production, "manifest.json": json.dumps(manifest, separators=(",", ":")).encode()}
    output = BytesIO()
    with ZipFile(output, "w", ZIP_STORED) as archive:
        for name in project.member_paths:
            archive.writestr(name, replacements[name] if name in replacements else project.read_member(name).copy_bytes())
    data = output.getvalue()
    reopened = inspect_edition_ostfp(data, LIMITS)
    if reopened.production_routing != routing:
        raise ValueError("Detector gain edit changed the saved routing topology")
    return data
