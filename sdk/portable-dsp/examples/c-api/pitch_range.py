# SPDX-License-Identifier: MIT
"""Read one pitch-shift v1 request from stdin. Supply a new output path only for apply."""

import argparse
import json
import sys
import wave

from portable_dsp_shift_wav import PitchRefusal, _range_edit


def _unique(pairs):
    obj = dict(pairs)
    if len(obj) != len(pairs):
        raise PitchRefusal("duplicate-key")
    return obj


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source")
    parser.add_argument("destination", nargs="?")
    args = parser.parse_args()
    try:
        raw = sys.stdin.buffer.read(4097)
        if len(raw) > 4096:
            raise PitchRefusal("request-too-large")
        request = json.loads(raw.decode("utf-8"), object_pairs_hook=_unique)
        print(json.dumps(_range_edit(args.source, request, args.destination), allow_nan=False))
    except (ValueError, OSError, EOFError, wave.Error, RecursionError) as error:
        message = {"error": "invalid-input"}
        if isinstance(error, PitchRefusal):
            message = {"error": str(error), "window": error.window}
        elif isinstance(error, FileExistsError):
            message = {"error": "destination-exists"}
        elif isinstance(error, OSError):
            message = {"error": "io-error"}
        print(json.dumps(message), file=sys.stderr)
        sys.exit(2)
