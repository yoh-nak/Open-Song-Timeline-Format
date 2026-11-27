"""Inspect a Core file and copy the retained bytes into a new file."""

import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "sdk" / "python" / "src"))
from ostf_sdk import SdkError, inspect_core


def main() -> int:
    if len(sys.argv) != 3:
        print("Usage: python examples/sdk/preserve_core.py INPUT.ostf OUTPUT.ostf", file=sys.stderr)
        return 2
    try:
        core = inspect_core(Path(sys.argv[1]).read_bytes(), 16 * 1024 * 1024)
        with Path(sys.argv[2]).open("xb") as output:
            output.write(core.original.copy_bytes())
    except (SdkError, OSError) as error:
        detail = error.diagnostic if isinstance(error, SdkError) else error
        print(detail, file=sys.stderr)
        return 1
    print(json.dumps({"title": core.title, "version": core.version, "ppq": core.ppq}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
