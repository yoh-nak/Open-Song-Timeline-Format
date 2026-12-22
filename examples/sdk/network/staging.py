"""SQLite holds at most one bounded transfer per approved participant."""
from hashlib import sha256

from ostf_sdk import SdkError
from transfer import MAX_BODY, MAX_PARTS, MAX_RANGE_BODY, Transfer


class Staging:
    def __init__(self, db, base, approvals):
        self.db = db
        self.base = base
        self.pin = sha256(base).hexdigest()
        self.approvals = approvals
        self.active = {}
        with db:
            db.execute("CREATE TABLE IF NOT EXISTS pending (actor TEXT, base TEXT, approval TEXT, "
                       "part INTEGER, body BLOB, PRIMARY KEY(actor, part))")
            for actor, in db.execute("SELECT DISTINCT actor FROM pending").fetchall():
                if actor not in approvals:
                    self.clear(actor)
                    continue
                try:
                    self.active[actor] = self.restore(actor)
                except (ValueError, SdkError, RecursionError):
                    self.clear(actor)

    def body(self, actor, part):
        limit = MAX_BODY if part == -1 else MAX_RANGE_BODY
        row = self.db.execute("SELECT body FROM pending WHERE actor=? AND part=? AND base=? "
                              "AND approval=? AND typeof(body)='blob' AND length(body)<=?",
                              (actor, part, self.pin, self.approvals[actor]["envelope"], limit)).fetchone()
        if row is None:
            raise ValueError("Missing or mismatched staging record")
        return row[0]

    def restore(self, actor):
        stage = Transfer(self.base, self.approvals[actor], self.body(actor, -1))
        rows = self.db.execute("SELECT part FROM pending WHERE actor=? AND part != -1 LIMIT ?",
                               (actor, MAX_PARTS + 1))
        for index, in rows:
            if not isinstance(index, int):
                raise ValueError("Invalid persisted part")
            stage.record(index, stage.inspect(index, self.body(actor, index)))
        self.finish_if_complete(actor, stage)
        return stage

    def finish_if_complete(self, actor, stage):
        if not stage.ready and len(stage.chunks) == len(stage.requests):
            stage.finish(lambda index: stage.inspect(index, self.body(actor, index)))

    def clear(self, actor):
        self.db.execute("DELETE FROM pending WHERE actor=?", (actor,))

    def save(self, actor, part, data):
        self.db.execute("INSERT OR REPLACE INTO pending VALUES (?,?,?,?,?)",
                        (actor, self.pin, self.approvals[actor]["envelope"], part, data))

    def offer(self, actor, data):
        stage = Transfer(self.base, self.approvals[actor], data)
        if actor not in self.active:
            with self.db:
                self.clear(actor)
                self.save(actor, -1, data)
            self.active[actor] = stage
        return self.active[actor]

    def receive(self, actor, index, data):
        stage = self.active[actor]
        chunk = stage.inspect(index, data)
        if index in stage.chunks:
            stage.record(index, chunk)
            return stage.status()
        # Record progress only after the corresponding SQLite commit succeeds.
        with self.db:
            self.save(actor, index, data)
        stage.record(index, chunk)
        try:
            self.finish_if_complete(actor, stage)
        except (ValueError, SdkError, RecursionError):
            stage.chunks.clear()
            for blob in stage.missing:
                stage.blobs.pop(blob.sha256, None)
            with self.db:
                self.db.execute("DELETE FROM pending WHERE actor=? AND part>=0", (actor,))
            raise
        return stage.status()
