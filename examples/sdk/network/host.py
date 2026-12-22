"""Loopback only. Each capability is tied to one host-approved proposal."""
from dataclasses import asdict
from http.server import BaseHTTPRequestHandler, HTTPServer
import json
import os
import secrets
import sqlite3
import sys

from ostf_sdk import EfficientCommitHost, EfficientTransactionStore
from fixtures import MAX_BODY, approved_edits

SCOPE = "project-efficient/review"
MAX_STATE = 100000


def open_review(db):
    base, edits = approved_edits()
    inventories = {base: edits["alice"][0].base_inventory}
    inventories.update({result: p.result_inventory for p, _, result in edits.values()})
    db.execute("CREATE TABLE IF NOT EXISTS review (id INTEGER PRIMARY KEY CHECK(id=1), "
               "project BLOB, checkpoint BLOB, revision INTEGER, undo BLOB)")
    host = EfficientCommitHost(inventories[base], 2)
    initial = host.checkpoint(EfficientTransactionStore(2, SCOPE), MAX_STATE)
    db.execute("INSERT OR IGNORE INTO review VALUES (1,?,?,0,NULL)", (base, initial.copy_bytes()))
    db.commit()

    def process(actor, apply):
        proposal, checked, result = edits[actor]
        identity = proposal.proposal_identity
        tx = proposal.transaction_id
        key = "commit-" + tx
        with db:
            db.execute("BEGIN IMMEDIATE" if apply else "BEGIN")
            project, saved = db.execute("SELECT project, checkpoint FROM review").fetchone()
            host, store = EfficientCommitHost.restore(saved, MAX_STATE, 2, 2, SCOPE, inventories[project])
            receipt = host.recover(tx, identity.sha256, key)
            if apply and receipt.outcome == "unknown":
                store.retain(proposal, checked)
                store.accept(tx, identity)
                receipt = host.commit(store, proposal, key, lambda current, target:
                                      project == base and target == inventories[result])
                state = host.checkpoint(store, MAX_STATE).copy_bytes()
                if receipt.outcome == "applied":
                    db.execute("UPDATE review SET undo=project, project=?, revision=revision+1, checkpoint=?",
                               (result, state))
                else:
                    db.execute("UPDATE review SET checkpoint=?", (state,))
        return asdict(receipt)

    return edits, process


def serve(path, interrupt):
    db = sqlite3.connect(path)
    edits, process = open_review(db)
    grants = {actor: secrets.token_hex(32) for actor in edits}

    class Handler(BaseHTTPRequestHandler):
        timeout = 4

        def log_message(self, *args):
            pass

        def handle_review(self):
            headers = self.headers.get_all("Authorization", [])
            actor = next((name for name, token in grants.items()
                          if headers == ["Bearer " + token]), None)
            if not actor:
                return self.send_error(403)
            proposal = edits[actor][0]
            route = f"/review/{proposal.base_inventory.project_id}/{actor}/{proposal.transaction_id}/{proposal.proposal_identity.sha256}"
            if self.path != route:
                return self.send_error(404)
            apply = self.command == "POST"
            expected = proposal.original.copy_bytes() if apply else b""
            lengths = self.headers.get_all("Content-Length", [])
            if ("Transfer-Encoding" in self.headers or len(expected) > MAX_BODY
                    or (lengths != [str(len(expected))] and (apply or lengths))):
                return self.send_error(400)
            if self.rfile.read(len(expected)) != expected:
                return self.send_error(409)
            receipt = process(actor, apply)
            if interrupt and apply and receipt["outcome"] == "applied":
                os._exit(42)  # Test fault after SQLite commit and before any response.
            body = json.dumps(receipt).encode()
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Cache-Control", "no-store")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        do_GET = do_POST = handle_review

    with HTTPServer(("127.0.0.1", 0), Handler) as server:
        print(json.dumps([server.server_port, grants]), flush=True)
        server.serve_forever()


if __name__ == "__main__":
    serve(sys.argv[1], sys.argv[2:] == ["--interrupt"])
