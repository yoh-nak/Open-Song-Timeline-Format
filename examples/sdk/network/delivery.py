"""Bounded, receipt-first delivery for the HTTPS review example."""
from base64 import b64encode
from hashlib import sha256
from http.client import HTTPSConnection, IncompleteRead
import json
import re
import secrets
import ssl
from time import sleep

from ostf_sdk import read_blob_range
from transfer import LIMITS, MAX_RANGE_BODY, Transfer, inventory, local_members
from transport import client_context, endpoint


class DeliveryUnknown(Exception):
    """No final receipt. Resume with the same approved identity."""


class Rejected(Exception):
    """Permanent HTTP refusal or inconsistent evidence. Do not retry blindly."""


def checked_outcome(row, tx, digest, target):
    if (row.get("transaction_id") != tx or row.get("proposal_sha256") != digest
            or row.get("commit_key") != "commit-" + tx):
        raise Rejected("Mismatched receipt")
    outcome = row.get("outcome")
    if outcome == "applied":
        if row.get("result_inventory_sha256") != target.inventory_identity.sha256:
            raise Rejected("Wrong committed inventory")
    elif outcome not in ("unknown", "not-applied"):
        raise Rejected("Invalid outcome")
    return outcome


def checked_pending(row, total):
    indices = row.get("pending")
    if (not isinstance(indices, list)
            or any(type(i) is not int or not 0 <= i < total for i in indices)
            or indices != sorted(set(indices)) or row.get("ready") is not (not indices)):
        raise Rejected("Invalid progress")
    return indices


class AccessDenied(Rejected):
    """An expired grant and an administrative refusal both return HTTP 403."""


def session_identity(grant):
    store, instance, generation = (grant.get(k) for k in ("store", "instance", "generation"))
    if (not all(isinstance(x, str) and re.fullmatch("[a-f0-9]{32}", x) for x in (store, instance))
            or type(generation) is not int or generation < 1):
        raise Rejected("Invalid restart evidence")
    return store, instance, generation


class ReviewClient:
    def __init__(self, port, token, tls, *, address="127.0.0.1", timeout=5, max_losses=5):
        if not 0 < timeout <= 30 or type(max_losses) is not int or not 0 <= max_losses <= 10:
            raise ValueError("Invalid delivery limits")
        self.context = client_context(tls)
        self.address, self.port = endpoint(address, port, secure=True)
        self.token = token
        self.timeout, self.max_losses = timeout, max_losses

    def exchange(self, route, body=None):
        self.last_error = None
        tag = secrets.token_hex(16)
        conn = HTTPSConnection(self.address, self.port, timeout=self.timeout, context=self.context)
        try:
            headers = {"X-Review-Request": tag}
            if self.token is not None:
                headers["Authorization"] = "Bearer " + self.token
            conn.request("GET" if body is None else "POST", route, body, headers)
            self.tls_version = conn.sock.version()
            reply = conn.getresponse()
            if reply.status in (408, 502, 503, 504):
                return None
            if reply.status == 403:
                raise AccessDenied("HTTP 403")
            if reply.status != 200:
                raise Rejected(f"HTTP {reply.status}")
            if reply.getheader("X-Review-Request") != tag:
                # A delayed reply from another attempt cannot establish progress.
                return None
            if reply.length is None or not 0 < reply.length <= MAX_RANGE_BODY:
                raise Rejected("Unbounded response")
            try:
                value = json.loads(reply.read())
            except ValueError as error:
                raise Rejected("Invalid response JSON") from error
            if not isinstance(value, dict):
                raise Rejected("Expected a review record")
            return value
        except (ConnectionError, TimeoutError, IncompleteRead, ssl.SSLEOFError) as exc:
            self.last_error = type(exc)
            return None
        finally:
            conn.close()

    def deliver(self, actor, base, proposal, result, *, recover_restart=False):
        """Send one approved edit. A new invocation first looks for its receipt."""
        tx = proposal.transaction_id
        digest = proposal.proposal_identity.sha256
        project = proposal.base_inventory.project_id
        if not all(re.fullmatch(r"[a-zA-Z0-9_.-]+", s) and s not in (".", "..")
                   for s in (project, actor, tx)):
            raise Rejected("Unsupported review route")
        route = f"/review/{project}/{actor}/{tx}/{digest}"
        raw = proposal.original.copy_bytes()
        target = proposal.result_inventory
        if inventory(result).inventory_identity != target.inventory_identity:
            raise Rejected("Wrong result project")
        offer = json.dumps([b64encode(data).decode() for data in
                            (raw, target.original.copy_bytes())]).encode()
        # Derive the allowed ranges independently. Never serve arbitrary host paths.
        plan = Transfer(base, dict(tx=tx, digest=digest, envelope=sha256(raw).hexdigest()), offer)
        blobs = local_members(result)
        losses = 0

        def send(path="", data=None):
            nonlocal losses
            reply = self.exchange(route + path, data)
            if reply is None:
                losses += 1
                if losses > self.max_losses:
                    raise DeliveryUnknown("Recovery budget exhausted. Query this transaction again.")
                sleep(min(0.05 * 2 ** (losses - 1), 0.4))
            return reply

        def query(path):
            while (reply := send(path)) is None:
                pass
            return reply

        def get_grant():
            grant = query("/grant")
            token = grant.get("token")
            if not isinstance(token, str) or not re.fullmatch("[a-f0-9]{64}", token):
                raise Rejected("Invalid session grant")
            return grant

        def transfer():
            row = query("")
            if checked_outcome(row, tx, digest, target) != "unknown":
                return row
            # Re-offering the identical envelope preserves all verified ranges.
            while (row := send("/offer", offer)) is None:
                pass
            if row.get("requests") != plan.requests:
                raise Rejected("Unexpected requested ranges")
            remaining = checked_pending(row, len(plan.requests))
            while remaining:
                index = remaining[0]
                item = plan.requests[index]
                chunk = read_blob_range(json.dumps(item).encode(), item["messageId"] + ".reply",
                                        lambda req: blobs.get(req.blob.sha256),
                                        max_blob_bytes=LIMITS.max_expanded_bytes,
                                        max_chunk_bytes=plan.chunk_size, max_message_bytes=MAX_RANGE_BODY)
                reply = send(f"/ranges/{index}", chunk.copy_bytes())
                after = checked_pending(query("/offer") if reply is None else reply, len(plan.requests))
                if not set(after).issubset(remaining) or (reply is not None and index in after):
                    raise Rejected("Inconsistent range acknowledgement")
                remaining = after
            while True:
                row = send("", raw)
                if row is not None:
                    if checked_outcome(row, tx, digest, target) == "unknown":
                        raise DeliveryUnknown("Commit outcome unknown")
                    return row
                row = query("")
                if checked_outcome(row, tx, digest, target) != "unknown":
                    return row
                # A lost request may never have reached the host. Use the identical
                # commit only after a fresh receipt lookup and readiness check.
                if checked_pending(query("/offer"), len(plan.requests)):
                    raise DeliveryUnknown("Staged ranges no longer complete")

        if recover_restart and self.token is not None:
            raise Rejected("Restart recovery requires a fresh standalone session")
        if self.token is None:
            grant = get_grant()
            if recover_restart:
                store, instance, generation = session_identity(grant)
            self.token = grant["token"]
        try:
            return transfer()
        except AccessDenied:
            if not recover_restart:
                raise
            # A restart invalidates the bearer. Never replay a rejected write directly.
            self.token = None
            fresh = get_grant()
            new_store, new_instance, new_generation = session_identity(fresh)
            if (new_store != store or new_instance == instance or new_generation != generation
                    or fresh["token"] == grant["token"]):
                raise Rejected("Review store, restart or access generation mismatch")
            self.token = fresh["token"]
            return transfer()
