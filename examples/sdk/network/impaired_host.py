"""Local test peer. Faults are fixed here and cannot be requested over HTTP."""
from pathlib import Path
import sys
from time import sleep

from host import serve


def faults(path, commit_only):
    trace = Path(path + ".trace")
    seen = {}
    previous = None

    def hook(phase, method, action, message):
        nonlocal previous
        key = (phase, method, action)
        seen[key] = seen.get(key, 0) + 1
        if phase == "receive":
            with trace.open("a", encoding="ascii") as out:
                out.write(f"{method} {action or '/commit'}\n")
            if commit_only:
                if method == "POST" and not action and seen[key] == 1:
                    return None
                return message
            if method == "POST" and action == "/ranges/2" and seen[key] == 1:
                return None  # Lost before persistence.
            return message
        if commit_only:
            return None if method == "POST" and not action and seen[key] == 1 else message
        if method == "POST" and seen[key] == 1:
            if action == "/ranges/0":
                previous = message
                return message
            if action == "/ranges/1":
                return previous  # Replay both the previous ID and its stale pending list.
            if action == "/ranges/3":
                sleep(1.5)  # The client's one-second response deadline expires.
                return None
            if action in ("/ranges/4", ""):
                return None  # Durable write, no acknowledgement.
        return message

    return hook


if __name__ == "__main__":
    serve(sys.argv[1], False, delivery_hook=faults(sys.argv[1], "--commit-only" in sys.argv))
