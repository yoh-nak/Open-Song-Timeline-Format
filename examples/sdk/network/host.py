"""Loopback by default. Each capability is tied to one host-approved proposal."""
from base64 import b64decode
from hashlib import sha256
from dataclasses import asdict
from http.server import BaseHTTPRequestHandler
import json
import os
import re
import secrets
import sqlite3
import sys

from ostf_sdk import EfficientCommitHost, EfficientTransactionStore
from ostf_sdk import SdkError
from transfer import MAX_BODY, MAX_RANGE_BODY, inventory
from staging import Staging
from transport import ReviewServer, endpoint, server_context

MAX_STATE = 100000


def open_review(db, base, approvals):
    staging = Staging(db, base, approvals)
    stages = staging.active
    db.execute("CREATE TABLE IF NOT EXISTS review (id INTEGER PRIMARY KEY CHECK(id=1), "
               "project BLOB, checkpoint BLOB, revision INTEGER, undo BLOB)")
    initial_inventory = inventory(base)
    scope = initial_inventory.project_id + "/review"
    host = EfficientCommitHost(initial_inventory, 2)
    initial = host.checkpoint(EfficientTransactionStore(2, scope), MAX_STATE)
    db.execute("INSERT OR IGNORE INTO review VALUES (1,?,?,0,NULL)", (base, initial.copy_bytes()))
    db.commit()

    def process(actor, apply):
        tx = approvals[actor]["tx"]
        key = "commit-" + tx
        with db:
            if not db.in_transaction:
                db.execute("BEGIN IMMEDIATE" if apply else "BEGIN")
            project, saved = db.execute("SELECT project, checkpoint FROM review").fetchone()
            host, store = EfficientCommitHost.restore(saved, MAX_STATE, 2, 2, scope, inventory(project))
            receipt = host.recover(tx, approvals[actor]["digest"], key)
            if apply and receipt.outcome == "unknown":
                if actor not in stages or not stages[actor].ready:
                    raise ValueError("Not ready")
                proposal, checked, result = stages[actor].ready
                store.retain(proposal, checked)
                store.accept(tx, proposal.proposal_identity)
                receipt = host.commit(store, proposal, key, lambda current, target:
                                      project == base and target.inventory_identity == inventory(result).inventory_identity)
                state = host.checkpoint(store, MAX_STATE).copy_bytes()
                if receipt.outcome == "applied":
                    db.execute("UPDATE review SET undo=project, project=?, revision=revision+1, checkpoint=?",
                               (result, state))
                else:
                    db.execute("UPDATE review SET checkpoint=?", (state,))
            if apply and receipt.outcome != "unknown":
                staging.clear(actor)
        if apply and receipt.outcome != "unknown":
            stages.pop(actor, None)
        return asdict(receipt)

    return staging, process


def serve(path, interrupt, *, delivery_hook=None, launch=None, address="127.0.0.1", port=0):
    # Trusted launch channel supplies only S0 and approved identities, never S1.
    config = json.loads(sys.stdin.readline()) if launch is None else launch
    if launch is not None and "tls" not in config:
        raise ValueError("Standalone review requires mutual TLS")
    base = b64decode(config["base"], validate=True)
    approvals = config["approvals"]
    # Reject an invalid TLS configuration before touching saved work.
    context = server_context(config["tls"], approvals) if "tls" in config else None
    pins = config["tls"]["participants"] if context else {}
    endpoint(address, port, secure=context is not None)
    db = sqlite3.connect(path)
    project = inventory(base).project_id
    if launch is not None:
        # A standalone database belongs to exactly one approved review.
        scope_pin = sha256(base + json.dumps(approvals, sort_keys=True).encode()).hexdigest()
        with db:
            db.execute("CREATE TABLE IF NOT EXISTS review_scope (id INTEGER PRIMARY KEY, pin TEXT)")
            if not db.execute("SELECT 1 FROM review_scope").fetchone() and db.execute(
                    "SELECT 1 FROM sqlite_master WHERE type='table' AND name='review'").fetchone():
                raise ValueError("Existing review has no standalone scope")
            db.execute("INSERT OR IGNORE INTO review_scope VALUES (1,?)", (scope_pin,))
            if db.execute("SELECT pin FROM review_scope WHERE id=1").fetchone() != (scope_pin,):
                raise ValueError("Database belongs to another review")
            db.execute("CREATE TABLE IF NOT EXISTS review_store (id INTEGER PRIMARY KEY, identity TEXT NOT NULL)")
            db.execute("INSERT OR IGNORE INTO review_store VALUES (1,?)", (secrets.token_hex(16),))
            store = db.execute("SELECT identity FROM review_store WHERE id=1").fetchone()[0]
            db.execute("CREATE TABLE IF NOT EXISTS review_access (actor TEXT PRIMARY KEY, "
                       "enabled INTEGER NOT NULL, generation INTEGER NOT NULL)")
            db.executemany("INSERT OR IGNORE INTO review_access VALUES (?,1,1)", [(a,) for a in approvals])
    staging, process = open_review(db, base, approvals)
    # Optional trusted test setting. Limit only this SQLite connection.
    if "extra_pages" in config:
        pages = db.execute("PRAGMA page_count").fetchone()[0] + int(config["extra_pages"])
        db.execute(f"PRAGMA max_page_count={pages}")
    stages = staging.active
    grants = {actor: secrets.token_hex(32) for actor in approvals}

    generations = {}
    instance = secrets.token_hex(16)

    class Handler(BaseHTTPRequestHandler):
        timeout = 4

        def log_message(self, *args):
            pass

        def handle_review(self):
            headers = self.headers.get_all("Authorization", [])
            actor = next((name for name, token in grants.items()
                          if headers == ["Bearer " + token]), None)
            pinned = (launch is not None and not headers and self.command == "GET"
                      and self.path.endswith(("/grant", "/status")))
            if pinned:
                actor = next((name for name in grants if self.server.allows(self.connection, name)), None)
            if not actor or not self.server.allows(self.connection, actor):
                return self.send_error(403)
            tags = self.headers.get_all("X-Review-Request", [])
            if tags and (len(tags) != 1 or not re.fullmatch("[a-f0-9]{32}", tags[0])):
                return self.send_error(400)
            tag = tags[0] if tags else None
            grant = approvals[actor]
            route = f"/review/{project}/{actor}/{grant['tx']}/{grant['digest']}"
            if self.path != route and not self.path.startswith(route + "/"):
                return self.send_error(404)
            action = self.path[len(route):]
            if pinned and action not in ("/grant", "/status"):
                return self.send_error(404)
            apply = self.command == "POST"
            limit = MAX_BODY
            if action.startswith("/ranges/") and actor in stages and stages[actor].large:
                limit = MAX_RANGE_BODY
            lengths = self.headers.get_all("Content-Length", [] if apply else ["0"])
            if ("Transfer-Encoding" in self.headers or len(lengths) != 1
                    or not lengths[0].isascii() or not lengths[0].isdigit() or len(lengths[0]) > 6
                    or int(lengths[0]) > limit or (not apply and lengths[0] != "0")):
                return self.send_error(400)
            data = self.rfile.read(int(lengths[0]))
            if len(data) != int(lengths[0]):
                return self.send_error(400)
            if delivery_hook and not delivery_hook("receive", self.command, action, tag):
                return
            try:
                with db:
                    if launch is not None:
                        # Serialize authorization with the write, even if an administrator
                        # suspended access while this request body was being received.
                        db.execute("BEGIN IMMEDIATE" if apply else "BEGIN")
                        access = db.execute("SELECT enabled, generation FROM review_access WHERE actor=?",
                                            (actor,)).fetchone()
                        if not access or access[0] != 1:
                            return self.send_error(403)
                        generation = access[1]
                        if not pinned and generations.get(actor) != generation:
                            return self.send_error(403)
                    if pinned and action == "/grant":
                        if generations.get(actor) != generation:
                            grants[actor] = secrets.token_hex(32)
                            generations[actor] = generation
                        response = {"token": grants[actor], "store": store, "instance": instance,
                                    "generation": generation}
                    elif pinned and action == "/status":
                        receipt = process(actor, False)
                        stage = stages.get(actor) if receipt["outcome"] == "unknown" else None
                        response = {"instance": instance, "generation": generation, "actor": actor,
                                    "project": project, "envelope": grant["envelope"], "receipt": receipt,
                                    "progress": stage.status() if stage else None}
                    elif action == "/offer" and apply:
                        stage = staging.offer(actor, data)
                        response = {"requests": stage.requests, **stage.status()}
                    elif action == "/offer" and actor in stages:
                        response = stages[actor].status()
                    elif action.startswith("/ranges/") and apply and actor in stages:
                        response = staging.receive(actor, int(action.removeprefix("/ranges/")), data)
                    elif not action:
                        if apply and sha256(data).hexdigest() != grant["envelope"]:
                            return self.send_error(409)
                        response = process(actor, apply)
                        if interrupt and apply and response["outcome"] == "applied":
                            os._exit(42)  # Test fault after SQLite commit and before any response.
                    else:
                        return self.send_error(404)
            except sqlite3.Error as exc:
                return self.send_error(507 if getattr(exc, "sqlite_errorcode", None) == sqlite3.SQLITE_FULL else 503)
            except (SdkError, ValueError, RecursionError):
                return self.send_error(409)
            if delivery_hook:
                reply = delivery_hook("reply", self.command, action, (tag, response))
                if reply is None:
                    return
                tag, response = reply
            body = json.dumps(response).encode()
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Cache-Control", "no-store")
            if tag:
                self.send_header("X-Review-Request", tag)
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        do_GET = do_POST = handle_review

    with ReviewServer(Handler, context, pins, address, port) as server:
        info = [server.server_port, grants] if launch is None else {
            "address": address, "port": server.server_port, "project": project}
        print(json.dumps(info), flush=True)
        server.serve_forever()


if __name__ == "__main__":
    serve(sys.argv[1], sys.argv[2:] == ["--interrupt"])
