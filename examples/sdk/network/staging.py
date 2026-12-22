"""SQLite holds at most one bounded transfer per approved participant."""
from hashlib import sha256
import sqlite3

from ostf_sdk import SdkError
from transfer import MAX_BODY, MAX_PARTS, Transfer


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
                rows = db.execute("SELECT base, approval, part, CASE WHEN length(body)<=? THEN body END "
                                  "FROM pending WHERE actor=? "
                                  "ORDER BY part LIMIT ?", (MAX_BODY, actor, MAX_PARTS + 2)).fetchall()
                grant = approvals[actor]
                try:
                    if (len(rows) > MAX_PARTS + 1 or rows[0][2] != -1
                            or any(pin != self.pin or digest != grant["envelope"] or not isinstance(data, bytes)
                                   or not isinstance(index, int)
                                   for pin, digest, index, data in rows)):
                        raise ValueError("Staging identity changed")
                    stage = Transfer(base, grant, rows[0][3])
                    for _, _, index, data in rows[1:]:
                        stage.receive(index, data)
                    self.active[actor] = stage
                except (ValueError, SdkError, RecursionError):
                    # Never adopt a partial or untrusted restoration. Keep S0 and receipts intact.
                    self.clear(actor)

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
        try:
            stage.receive(index, data)
        except (SdkError, ValueError):
            if not stage.chunks:
                with self.db:
                    self.db.execute("DELETE FROM pending WHERE actor=? AND part>=0", (actor,))
            raise
        try:
            with self.db:
                self.save(actor, index, data)
        except sqlite3.Error:
            # A failed durable save must never leave a committable in-memory result.
            self.active.pop(actor, None)
            raise
        return stage.status()
