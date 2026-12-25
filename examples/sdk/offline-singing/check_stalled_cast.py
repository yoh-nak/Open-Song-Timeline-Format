"""Private interruption fixture. Hold the greeting or the second render."""
from pathlib import Path
import sys
import time

sys.path.insert(0, str(Path(__file__).resolve().parent))
import cast_worker as worker


def main(*registration):
    if registration[:1] == ("--hold-greeting",):
        print("holding greeting", file=sys.stderr, flush=True)
        time.sleep(60)
        return 1
    banks = []
    for i in range(0, len(registration), 4):
        flag, alias, source, digest = registration[i:i + 4]
        if flag != "--bank":
            raise ValueError("expected test banks")
        banks.append((alias, Path(source), digest))
    render = worker.render_group

    def stall(msg, *args, **kwargs):
        if msg["ticket"] == 10:
            print("holding ticket 10", file=sys.stderr, flush=True)
            time.sleep(60)
        return render(msg, *args, **kwargs)

    worker.render_group = stall
    return worker.serve(worker.registry(banks), event_plan=True, pin_profile=True, preflight=True)


if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:]))
