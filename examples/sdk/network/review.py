"""Standalone host and sender for one explicitly approved 5.4 snapshot change."""
import argparse
from base64 import b64decode, b64encode
from hashlib import sha256
import json
from pathlib import Path
import re
import sqlite3
import ssl
import sys

from ostf_sdk import (EfficientCommitHost, SdkError, inspect_bound_inventory,
                      inspect_efficient_proposal, make_efficient_proposal)
from delivery import DeliveryUnknown, Rejected, ReviewClient
from host import MAX_STATE, serve
from transfer import LIMITS, MAX_BODY, Transfer, inventory
from transport import endpoint


def read(path, limit=LIMITS.max_archive_bytes):
    with path.open("rb") as stream:
        data = stream.read(limit + 1)
    if len(data) > limit:
        raise ValueError("Input exceeds review limit")
    return data


def create(path, data):
    with path.open("xb") as stream:
        stream.write(data)


def inspect(base, offer):
    fields = json.loads(offer)
    if not isinstance(fields, list) or len(fields) != 2 or not all(isinstance(x, str) for x in fields):
        raise ValueError("Expected an offer with an inventory")
    raw, record = (b64decode(x, validate=True) for x in fields)
    target = inspect_bound_inventory(record, MAX_BODY, 10000)
    proposal = inspect_efficient_proposal(raw, MAX_BODY, 10000, 10000, [inventory(base), target])
    approval = dict(tx=proposal.transaction_id, digest=proposal.proposal_identity.sha256,
                    envelope=sha256(raw).hexdigest())
    stage = Transfer(base, approval, offer)
    body = json.loads(proposal.proposal_bytes.copy_bytes())
    summary = dict(project=target.project_id, transaction=approval["tx"], proposal=approval["digest"],
                   base=proposal.base_inventory.inventory_identity.sha256,
                   result=target.inventory_identity.sha256, documents=body["documents"], assets=body["assets"],
                   ranges=len(stage.requests), offer_sha256=sha256(offer).hexdigest())
    return proposal, approval, summary


def export(database, output):
    db = sqlite3.connect(database.resolve().as_uri() + "?mode=ro", uri=True)
    try:
        row = db.execute("SELECT project, checkpoint FROM review WHERE id=1 AND revision=1 "
                         "AND length(project)<=? AND length(checkpoint)<=?",
                         (LIMITS.max_archive_bytes, MAX_STATE)).fetchone()
        if not row:
            raise ValueError("No committed project")
        project, saved = row
        active = inventory(project)
        EfficientCommitHost.restore(saved, MAX_STATE, 2, 2, active.project_id + "/review", active)
        create(output, project)
        return {"inventory": active.inventory_identity.sha256, "bytes": len(project)}
    finally:
        db.close()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    for name in ("prepare", "inspect", "serve", "send", "export"):
        cmd = commands.add_parser(name)
        if name != "export":
            cmd.add_argument("--base", type=Path, required=True)
        if name in ("prepare", "send"):
            cmd.add_argument("--result", type=Path, required=True)
        if name == "prepare":
            cmd.add_argument("--intent", type=Path, required=True)
        if name in ("prepare", "export"):
            cmd.add_argument("--out", type=Path, required=True)
        if name in ("inspect", "send", "serve"):
            cmd.add_argument("--offer", type=Path, required=True)
        if name in ("serve", "export"):
            cmd.add_argument("--db", type=Path, required=True)
        if name in ("serve", "send"):
            cmd.add_argument("--actor", required=True)
            cmd.add_argument("--address", default="127.0.0.1")
            cmd.add_argument("--port", type=int, default=8443)
            for option in ("ca", "cert", "key"):
                cmd.add_argument("--" + option, required=True)
        if name == "serve":
            cmd.add_argument("--participant-cert", type=Path, required=True)
            cmd.add_argument("--approve-sha256", required=True)
    args = parser.parse_args()
    if args.command == "export":
        return export(args.db, args.out)
    base = read(args.base)
    if args.command == "prepare":
        proposal = make_efficient_proposal(base, read(args.result), read(args.intent, 10000), LIMITS,
                                           max_proposal_bytes=10000, max_inventory_bytes=10000,
                                           max_record_bytes=MAX_BODY, max_message_bytes=MAX_BODY)
        offer = json.dumps([b64encode(x.original.copy_bytes()).decode()
                            for x in (proposal, proposal.result_inventory)]).encode()
        if len(offer) > MAX_BODY:
            raise ValueError("Offer exceeds HTTP body limit")
        summary = inspect(base, offer)[2]
        create(args.out, offer)
        return summary
    offer = read(args.offer, MAX_BODY)
    proposal, approval, summary = inspect(base, offer)
    if args.command == "inspect":
        return summary
    for name in (args.actor, summary["project"], summary["transaction"]):
        if not re.fullmatch(r"[a-zA-Z0-9_.-]+", name) or name in (".", ".."):
            raise ValueError("Unsupported review route")
    tls = dict(ca=args.ca, cert=args.cert, key=args.key)
    endpoint(args.address, args.port, secure=True)
    if args.command == "send":
        if not args.port:
            raise ValueError("Specify the listening port")
        client = ReviewClient(args.port, None, tls, address=args.address, timeout=20)
        return client.deliver(args.actor, base, proposal, read(args.result))
    if summary["offer_sha256"] != args.approve_sha256:
        raise ValueError("Offer differs from the approved file")
    der = ssl.PEM_cert_to_DER_cert(read(args.participant_cert, 65536).decode("ascii"))
    tls["participants"] = {args.actor: sha256(der).hexdigest()}
    launch = dict(base=b64encode(base).decode(), approvals={args.actor: approval}, tls=tls)
    serve(str(args.db), False, launch=launch, address=args.address, port=args.port)


if __name__ == "__main__":
    try:
        result = main()
        if result is not None:
            print(json.dumps(result))
            if result.get("outcome") == "not-applied":
                sys.exit(2)
    except DeliveryUnknown as exc:
        sys.exit(f"Unknown outcome: {exc}")
    except (Rejected, SdkError, ValueError, OSError, sqlite3.Error) as exc:
        sys.exit(f"Review failed: {exc}")
