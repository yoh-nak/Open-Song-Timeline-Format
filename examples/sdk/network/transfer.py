"""Bounded staging for one approved, 5.4 proposal."""
from base64 import b64decode
from hashlib import sha256
from io import BytesIO
import json
from zipfile import ZipFile, ZipInfo

from ostf_sdk import (ByteSequence, OstfpLimits, SdkError, assemble_efficient_blob,
                      check_efficient_proposal_resources, inspect_bound_inventory,
                      inspect_efficient_proposal, make_musical_snapshot_inventory,
                      restore_efficient_blob_chunk)

LIMITS = OstfpLimits(max_archive_bytes=100000, max_expanded_bytes=100000, max_members=10)
MAX_BODY = 30000
CHUNK = 256
WAV_CHUNK = 2048
MAX_PARTS = 32
PATHS = ("mimetype", "manifest.json", "score.ostf")


def inventory(project):
    return make_musical_snapshot_inventory(project, LIMITS, 10000, MAX_BODY).inventory


def local_members(project):
    with ZipFile(BytesIO(project)) as archive:
        return {m.sha256: ByteSequence.capture(archive.read(m.path), LIMITS.max_expanded_bytes)
                for m in inventory(project).members}


class Transfer:
    def __init__(self, base, approval, body):
        fields = json.loads(body)
        if not isinstance(fields, list) or len(fields) != 2 or not all(isinstance(x, str) for x in fields):
            raise ValueError("Expected proposal and inventory")
        raw, record = (b64decode(x, validate=True) for x in fields)
        if sha256(raw).hexdigest() != approval["envelope"]:
            raise ValueError("Unapproved proposal")
        self.target = inspect_bound_inventory(record, MAX_BODY, 10000)
        initial = inventory(base)
        paths = tuple(m.path for m in self.target.members)
        if paths != tuple(m.path for m in initial.members) or paths[:3] != PATHS:
            raise ValueError("Only replacements in an existing snapshot are supported")
        audio = self.target.members[3:]
        if audio:
            if any(m.media_type != "audio/wav" or not m.path.endswith(".wav")
                   for m in (*initial.members[3:], *audio)):
                raise ValueError("Only WAV attachments are supported")
            if sum(a.sha256 != b.sha256 for a, b in zip(initial.members[3:], audio)) != 1:
                raise ValueError("Expected one changed WAV")
        self.chunk_size = WAV_CHUNK if audio else CHUNK
        self.inventories = [initial, self.target]
        self.proposal = inspect_efficient_proposal(raw, MAX_BODY, 10000, 10000, self.inventories)
        if (self.proposal.transaction_id != approval["tx"]
                or self.proposal.proposal_identity.sha256 != approval["digest"]
                or not self.proposal.member_changes_checked
                or self.proposal.base_inventory is None
                or self.proposal.result_inventory is None
                or self.proposal.base_inventory.inventory_identity != self.inventories[0].inventory_identity
                or self.proposal.result_inventory.inventory_identity != self.target.inventory_identity):
            raise ValueError("Proposal does not bind both inventories")
        self.blobs = local_members(base)
        self.missing = self.check().missing_blobs
        self.requests = []
        self.chunks = {}
        self.ready = None
        for blob in self.missing:
            if not 0 < blob.byte_length <= self.chunk_size * MAX_PARTS:
                raise ValueError("Unsupported member length")
            for offset in range(0, blob.byte_length, self.chunk_size):
                if len(self.requests) >= MAX_PARTS:
                    raise ValueError("Transfer too large")
                self.requests.append({
                    "protocol": "OSTF-Efficient-Exchange", "protocolVersion": "1.0.0",
                    "operation": "blobRequest", "messageId": f"part.{len(self.requests)}",
                    "payload": {"blob": blob.as_dict(), "offset": offset,
                                "byteLength": min(self.chunk_size, blob.byte_length - offset)}})
        if not self.requests:
            self.finish()

    def check(self):
        return check_efficient_proposal_resources(self.proposal.original.copy_bytes(), MAX_BODY,
                                                 10000, 10000, self.inventories, self.blobs, LIMITS)

    def receive(self, index, body):
        if not 0 <= index < len(self.requests):
            raise ValueError("Unknown range")
        request = json.dumps(self.requests[index]).encode()
        chunk = restore_efficient_blob_chunk(request, body, MAX_BODY, self.chunk_size)
        if index in self.chunks and self.chunks[index].chunk.copy_bytes() != chunk.chunk.copy_bytes():
            raise ValueError("Conflicting retry")
        self.chunks[index] = chunk
        if len(self.chunks) == len(self.requests) and not self.ready:
            try:
                self.finish()
            except (ValueError, SdkError):
                # Individually valid ranges may still fail the whole-member digest.
                # No individual part can be trusted after that failure.
                self.chunks.clear()
                for blob in self.missing:
                    self.blobs.pop(blob.sha256, None)
                raise

    def finish(self):
        for blob in self.missing:
            parts = [part for part in self.chunks.values() if part.blob == blob]
            self.blobs[blob.sha256] = assemble_efficient_blob(blob, parts, self.chunk_size * MAX_PARTS, MAX_PARTS)
        checked = self.check()
        if checked.state != "local-checks-passed":
            raise ValueError("Incomplete edit")
        out = BytesIO()
        with ZipFile(out, "w") as archive:
            for member in self.target.members:
                archive.writestr(ZipInfo(member.path), self.blobs[member.sha256].copy_bytes())
        result = out.getvalue()
        if inventory(result).inventory_identity != self.target.inventory_identity:
            raise ValueError("Reconstructed inventory mismatch")
        self.ready = (self.proposal, checked, result)

    def status(self):
        return {"ready": self.ready is not None,
                "pending": [i for i in range(len(self.requests)) if i not in self.chunks]}
