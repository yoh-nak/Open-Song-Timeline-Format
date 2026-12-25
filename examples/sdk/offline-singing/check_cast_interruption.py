"""Test-only worker. Interrupt private bank copies after decoding selected render tickets."""
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

sys.path.insert(0, str(Path(__file__).resolve().parent))
import cast_worker as worker


def main(ticket, *registration):
    with TemporaryDirectory() as folder:
        banks = []
        for i in range(0, len(registration), 4):
            flag, alias, source, digest = registration[i:i+4]
            if flag != "--bank":
                raise ValueError("expected test banks")
            path = Path(folder) / f"{i}.json"
            path.write_bytes(Path(source).read_bytes())
            banks.append((alias, path, digest))
        routes = worker.registry(banks)
        bank = next(path for alias, path, _ in banks if alias == "alto")
        other = next(path for alias, path, _ in banks if alias == "mid")
        original = worker.render_group

        def interrupt(msg, *args, **kwargs):
            if msg["ticket"] in (39, 40, 41, 42):
                # Lose both banks, then restore only alto for the next pair.
                offline = (bank, other) if msg["ticket"] < 41 else (other,)
                moved = []
                try:
                    for path in offline:
                        backup = path.with_suffix(".offline")
                        path.rename(backup)
                        moved.append((path, backup))
                    return original(msg, *args, **kwargs)
                finally:
                    for path, backup in moved:
                        backup.rename(path)
            swap = msg["ticket"] in (int(ticket) + 2, 36)
            if not swap and msg["ticket"] not in (int(ticket), 35):
                return original(msg, *args, **kwargs)
            saved = bank.with_suffix(".offline")
            bank.rename(saved)
            try:
                if swap:
                    bank.write_bytes(other.read_bytes())
                return original(msg, *args, **kwargs)
            finally:
                saved.replace(bank)

        worker.render_group = interrupt
        return worker.serve(routes, event_plan=True, pin_profile=True, preflight=True)


if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:]))
