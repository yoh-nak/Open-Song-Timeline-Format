# SPDX-License-Identifier: MIT
"""Exchange Project Sync messages with a separate pitch-only Tool process."""

import json
from queue import Empty, Queue
import subprocess
from threading import Thread

from check_project_sync import equal_observation, load_evidence_json, require
from native_project_sync import encode, sdk
from ostf_sdk.tools import ProjectSyncHost

LIMIT = 65_536


class ToolClientProcess:
    def __init__(self, command):
        self.child = subprocess.Popen(command, stdin=subprocess.PIPE, stdout=subprocess.PIPE)
        self.replies = Queue()
        Thread(target=self._read, daemon=True).start()
        self.transcript = []

    def __enter__(self):
        return self

    def __exit__(self, error_type, _error, _traceback):
        self.child.stdin.close()
        try:
            result = self.child.wait(timeout=5)
        except subprocess.TimeoutExpired:
            self.child.kill()
            self.child.wait(timeout=5)
            raise
        finally:
            self.child.stdout.close()
        if error_type is None:
            require(result == 0, "The observer did not exit successfully.")

    def _read(self):
        while line := self.child.stdout.readline(LIMIT + 1):
            self.replies.put(line)
            if len(line) > LIMIT:
                break
        self.replies.put(None)

    def exchange(self, stage, type_, message, expected=None):
        request = {"type": type_, "message": message}
        self.child.stdin.write(encode(request) + b"\n")
        self.child.stdin.flush()
        try:
            line = self.replies.get(timeout=8)
        except Empty as error:
            raise ValueError("The observer did not reply within eight seconds.") from error
        require(line is not None and len(line) <= LIMIT, "The observer closed or exceeded the reply limit.")
        response = load_evidence_json(line, "observer response")
        if expected is not None:
            require(equal_observation(response, expected), f"{stage}: unexpected client {type_} result.")
        self.transcript.append({"stage": stage, "request": request, "response": response})
        return response


PitchObserver = ToolClientProcess


def projected_pitch(snapshot):
    return {"pitch": sdk.ByteSequence.capture(encode({"pitch": snapshot.notes[0][0]}), LIMIT)}


def wire_snapshot(snapshot):
    return {"subscriptionId": snapshot.subscription_id, "projectRevision": snapshot.project_revision,
            "view": json.loads(snapshot.view.copy_bytes())}


class PitchWatch:
    def __init__(self, observer, snapshot):
        self.observer = observer
        self.host = ProjectSyncHost(snapshot.instance, projected_pitch(snapshot))
        self.current = wire_snapshot(self.host.subscribe("pitch"))
        observer.exchange("open", "attach", self.current, {"accepted": True, "snapshot": self.current})

    def committed(self, stage, snapshot):
        host, old = self.host, self.current
        revision = host.publish_committed(old["projectRevision"], projected_pitch(snapshot))
        notice = host.notice(old["subscriptionId"], old["projectRevision"])
        require(notice is not None, f"{stage}: observer did not receive the native commit revision.")
        self.observer.exchange(stage, "notice", notice, {"accepted": True, "snapshot": None, "request": notice})
        if stage == "competing":
            self.observer.exchange(stage, "reply", old, {"accepted": False, "snapshot": None})
        reply = wire_snapshot(host.read(notice["subscriptionId"], revision))
        self.observer.exchange(stage, "reply", reply, {"accepted": True, "snapshot": reply})
        self.current = reply

    def refused(self):
        require(self.host.notice(self.current["subscriptionId"], self.current["projectRevision"]) is None,
                "The refused operation produced a Project Sync notification.")

    def reopened(self, snapshot):
        old = self.current
        self.host.close()
        self.observer.exchange("reopen", "disconnect", None, {"accepted": True, "snapshot": None})
        self.host = ProjectSyncHost(snapshot.instance, projected_pitch(snapshot))
        self.current = wire_snapshot(self.host.subscribe("pitch"))
        self.observer.exchange("reopen", "attach", self.current, {"accepted": True, "snapshot": self.current})
        self.observer.exchange("reopen", "notice",
                               {"subscriptionId": old["subscriptionId"], "projectRevision": old["projectRevision"]},
                               {"accepted": False, "snapshot": self.current})
        self.observer.exchange("reopen", "reply", old, {"accepted": False, "snapshot": self.current})
