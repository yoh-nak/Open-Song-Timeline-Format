# SPDX-License-Identifier: MIT
"""Plan an exact half-open OSTF scale projection onto a host's key-signature lane."""

from fractions import Fraction


def refusal(code, pointer, cause):
    return {"status": "refused", "diagnostic": {"code": code, "pointer": pointer, "cause": cause}}


def project_bounded_scale(additions, start_tick, end_tick, *, ppq, bpm, sample_rate, markers, supported):
    """Match one validated complete scale against the receiving host's exact spellings.

    The host supplies sorted (frame, native key) rows and a map from
    (tonic step, accidental, ordered intervals) to its native key token.
    No key is inserted or replaced by this function.
    """
    frames = [Fraction(tick * 60 * sample_rate, ppq) / Fraction(str(bpm)) for tick in (start_tick, end_tick)]
    if any(frame.denominator != 1 for frame in frames):
        return refusal("SDK.UNSUPPORTED_FORMAT", "/proposal/range", "A scope boundary falls between native frames.")
    opening, closing = map(int, frames)
    if len(additions) != 1 or additions[0]["start"] != start_tick or additions[0]["duration"] != end_tick - start_tick:
        return refusal("SDK.UNSUPPORTED_FORMAT", "/proposal/0",
                       "The key lane requires one scale covering the complete half-open range.")
    scale, = additions
    tonic = scale["tonic"]
    key = supported.get((tonic["step"], tonic.get("alter", 0), tuple(scale["intervals"])))
    if key is None:
        return refusal("SDK.UNSUPPORTED_FORMAT", "/proposal/0",
                       "The receiving host does not declare an exact spelling and scale mapping.")
    if (not isinstance(markers, (list, tuple)) or any(not isinstance(row, (list, tuple)) or len(row) != 2
            or type(row[0]) is not int or row[0] < 0 or not isinstance(row[1], str) or not row[1]
            for row in markers)):
        return refusal("SDK.INVALID_STRUCTURE", "/nativeProject/keySignatures",
                       "Each saved marker needs a nonnegative integer frame and a key name.")
    starts = [at for at, _ in markers]
    if starts != sorted(set(starts)):
        return refusal("SDK.INVALID_STRUCTURE", "/nativeProject/keySignatures",
                       "Saved key markers must be ordered and unique by frame.")
    previous = [label for at, label in markers if at < opening]
    if not previous or closing not in starts or any(opening <= at < closing for at in starts):
        return refusal("SDK.UNSUPPORTED_FORMAT", "/nativeProject/keySignatures",
                       "The range needs a prior key, an existing closing key and no key change inside.")
    if previous[-1] == key:
        return refusal("SDK.UNSUPPORTED_FORMAT", "/nativeProject/keySignatures",
                       "The proposal needs an observable change from the currently active key.")
    projected = sorted([*[list(row) for row in markers], [opening, key]])
    return {"status": "eligible", "startFrame": opening, "endFrame": closing, "key": key,
            "keySignatures": projected}
