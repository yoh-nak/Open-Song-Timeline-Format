"""A synthetic mono take and an unchanged backing recording for the 5.4 fixture."""
from hashlib import sha256
from io import BytesIO
import json
import math
import struct
import wave
from zipfile import ZipFile, ZipInfo

from fixtures import ROOT, baseline_members
from ostf_sdk import check_efficient_proposal_resources, make_efficient_proposal
from transfer import LIMITS, MAX_BODY, local_members


def tone(hz, blocks=1):
    out = BytesIO()
    with wave.open(out, "wb") as audio:
        audio.setparams((1, 2, 48000, 0, "NONE", ""))
        frames = (round(12000 * math.sin(2 * math.pi * hz * n / 48000)) for n in range(9600))
        audio.writeframes(struct.pack("<9600h", *frames) * blocks)
    return out.getvalue()


def take_intent():
    intent = json.loads((ROOT / "examples/sdk/score-proposal-intent.json").read_bytes())
    intent.update(id="take-proposal", transactionId="take-transaction", messageId="take-message",
                  idempotencyKey="take-once", description="Replace one approved recording.",
                  assets=[dict(path="assets/take.wav", operation="replace")])
    document = intent["documents"][0]
    document["allowedPointers"] = ["/resources/1/sha256", "/document/revisionId"]
    document["protectedPointers"].remove("/resources")
    document["protectedPointers"] += ["/resources/0", "/song"]
    return intent


def take_edit(blocks=1, *, project_id=None):
    members = baseline_members()
    backing = tone(110)

    def snapshot(take, revision):
        score = json.loads(members["base-score"])
        manifest = json.loads(members["base-manifest"])
        if project_id is not None:
            manifest["projectId"] = project_id
        mime = b"application/vnd.ostf-project+zip"
        score["document"]["revisionId"] = revision
        files = {"assets/backing.wav": backing, "assets/take.wav": take}
        for path, data in files.items():
            name = path.split("/")[1].split(".")[0]
            digest = sha256(data).hexdigest()
            score["resources"].append(dict(id=name, kind="audio", uri=path, sha256=digest))
            manifest["assets"].append(dict(id=name, path=path, purpose="audioSource", mediaType="audio/wav",
                                           sha256=digest, sizeBytes=len(data)))
            manifest["bindings"].append(dict(documentPath="score.ostf", resourceId=name,
                                             resourceKind="coreResource", assetId=name))
        payload = json.dumps(score).encode()
        manifest["score"]["sha256"] = sha256(payload).hexdigest()
        out = BytesIO()
        with ZipFile(out, "w") as package:
            for path, data in [("mimetype", mime), ("manifest.json", json.dumps(manifest).encode()),
                               ("score.ostf", payload), *files.items()]:
                package.writestr(ZipInfo(path), data)
        return out.getvalue()

    base = snapshot(tone(220), "take-before")
    result = snapshot(tone(330, blocks), "take-after")
    intent = take_intent()
    proposal = make_efficient_proposal(base, result, json.dumps(intent).encode(), LIMITS,
                                       max_proposal_bytes=10000, max_inventory_bytes=10000,
                                       max_record_bytes=MAX_BODY, max_message_bytes=MAX_BODY)
    checked = check_efficient_proposal_resources(
        proposal.original.copy_bytes(), MAX_BODY, 10000, 10000,
        [proposal.base_inventory, proposal.result_inventory], local_members(base) | local_members(result), LIMITS)
    return base, {"alice": (proposal, checked, result)}
