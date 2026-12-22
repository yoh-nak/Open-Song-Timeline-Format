"""Two approved title edits from the pinned 5.4 exchange example."""
from base64 import b64decode
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
from zipfile import ZipFile, ZipInfo

from ostf_sdk import ByteSequence, OstfpLimits, check_efficient_proposal_resources, make_efficient_proposal

ROOT = Path(__file__).resolve().parents[3]
LIMITS = OstfpLimits(max_archive_bytes=100000, max_expanded_bytes=100000, max_members=10)
MAX_BODY = 30000


def baseline_members():
    lock = json.loads((ROOT / "baseline.lock.json").read_bytes())
    source = (ROOT / lock["archive"]).read_bytes()
    if sha256(source).hexdigest() != lock["sha256"]:
        raise ValueError("Wrong baseline archive")
    with ZipFile(BytesIO(source)) as archive:
        rows = json.loads(archive.read("examples/08-efficient-exchange.json"))["artifacts"]
    return {row["id"]: b64decode(row["dataBase64"]) for row in rows}


def approved_edits():
    members = baseline_members()
    blobs = {}

    def project(manifest, score):
        out = BytesIO()
        with ZipFile(out, "w") as package:
            for path, data in [("mimetype", b"application/vnd.ostf-project+zip"),
                               ("manifest.json", manifest), ("score.ostf", score)]:
                package.writestr(ZipInfo(path), data)
                blobs[sha256(data).hexdigest()] = ByteSequence.capture(data, 100000)
        return out.getvalue()

    base = project(members["base-manifest"], members["base-score"])
    edits = {}
    for actor in ("alice", "bob"):
        intent = json.loads((ROOT / "examples/sdk/score-proposal-intent.json").read_bytes())
        for field in ("messageId", "transactionId", "idempotencyKey", "id"):
            intent[field] += "-" + actor
        score = json.loads(members["result-score"])
        score["song"]["title"] = "Evening" if actor == "alice" else "Morning"
        score["document"]["revisionId"] += "-" + actor
        data = json.dumps(score).encode()
        manifest = json.loads(members["result-manifest"])
        manifest["score"]["sha256"] = sha256(data).hexdigest()
        result = project(json.dumps(manifest).encode(), data)
        proposal = make_efficient_proposal(base, result, json.dumps(intent).encode(), LIMITS,
                                          max_proposal_bytes=10000, max_inventory_bytes=10000,
                                          max_record_bytes=30000, max_message_bytes=MAX_BODY)
        checked = check_efficient_proposal_resources(
            proposal.original.copy_bytes(), MAX_BODY, 10000, 10000,
            [proposal.base_inventory, proposal.result_inventory], blobs, LIMITS)
        if checked.state != "local-checks-passed":
            raise ValueError("Incomplete project")
        edits[actor] = (proposal, checked, result)
    return base, edits
