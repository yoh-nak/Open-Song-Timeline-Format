"""Create a new edition project with Distributed Session, Generation and Reproducibility."""

import hashlib
import io
import json
from pathlib import Path
import sys
import zipfile


def json_bytes(value):
    return json.dumps(value, ensure_ascii=False, separators=(",", ":")).encode("utf-8")


def digest(data):
    return hashlib.sha256(data).hexdigest()


def archive(manifest, score, members):
    output = io.BytesIO()
    with zipfile.ZipFile(output, "w", compression=zipfile.ZIP_STORED) as package:
        for path, data in [("mimetype", b"application/vnd.ostf-project+zip"),
                           ("manifest.json", json_bytes(manifest)), ("score.ostf", score), *members]:
            package.writestr(zipfile.ZipInfo(path, (2000, 1, 1, 0, 0, 0)), data)
    return output.getvalue()


def make_project():
    score = json.loads(Path(__file__).with_name("decimal-clocks.candidate.ostf").read_bytes())
    score["document"] = {"id": "exercise", "revisionId": "first"}
    score_bytes = json_bytes(score)
    score_hash = digest(score_bytes)
    score_pin = {"formatVersion": "6.0.0", "sha256": score_hash, "documentId": "exercise", "revisionId": "first"}
    manifest = {"packageFormat": "OSTFP", "packageVersion": "2.0.0", "projectId": "exercise",
                "title": score["song"]["title"], "documents": [], "assets": [], "bindings": [],
                "score": {"path": "score.ostf", "format": "OSTF", "version": "6.0.0", "sha256": score_hash}}
    # Capture the exact musical project before adding the session and report layers.
    snapshot = archive(manifest, score_bytes, [])
    asset = {"id": "snapshot", "path": "assets/base.ostfp", "purpose": "other",
             "sha256": digest(snapshot), "sizeBytes": len(snapshot), "mediaType": "application/vnd.ostf-project+zip"}
    resource = {"id": "base", "uri": "urn:ostf:example:base", "sha256": asset["sha256"],
                "byteLength": len(snapshot), "mediaType": asset["mediaType"]}
    manifest["assets"].append(asset)
    session = {"profile": "OSTF-Distributed-Session-0.8", "recordType": "snapshot", "sessionId": "ensemble",
               "documentId": "exercise", "revisionId": "first", "performancePlanId": score["performancePlans"][0]["id"],
               "scoreSha256": score_hash, "sessionStatus": "prepared", "stateRevision": 0, "authorityParticipantId": "lead",
               "participants": [{"participantId": "lead", "kind": "human", "assignedTrackIds": []}]}
    generation = {"profile": "OSTF-Generative-Music", "profileVersion": "1.2.0", "id": "ideas", "score": score_pin,
                  "resources": [{**resource, "kind": "snapshot-project"}], "activeContextId": "start",
                  "contexts": [{"id": "start", "projectResourceId": "base", "scoreSha256": score_hash}]}
    report = {"profile": "OSTF-Reproducibility", "profileVersion": "1.1.0", "id": "report", "score": score_pin,
              "resources": [{**resource, "kind": "source"}], "claims": [], "observations": []}
    members = [(asset["path"], snapshot)]
    for role, body, version, resource_kind in [
        ("distributedSession", session, "0.8", None), ("generation", generation, "1.2.0", "generationResource"),
        ("reproducibility", report, "1.1.0", "reproducibilityResource"),
    ]:
        path = role + ".json"
        data = json_bytes(body)
        members.append((path, data))
        manifest["documents"].append({"id": role, "role": role, "path": path, "family": body["profile"],
                                      "version": version, "sha256": digest(data), "required": True})
        if resource_kind:
            manifest["bindings"].append({"documentPath": path, "resourceId": "base",
                                         "resourceKind": resource_kind, "assetId": asset["id"]})
    return archive(manifest, score_bytes, members)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("Usage: python full_companions.py NEW_FILE.ostfp")
    project = make_project()
    with open(sys.argv[1], "xb") as destination:
        destination.write(project)
