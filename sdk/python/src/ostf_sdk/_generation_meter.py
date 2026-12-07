"""Source Tick bar bounds for offline generation."""

from . import MAX_SAFE_INTEGER, SdkError


def _tick(value):
    return type(value) in (int, float) and 0 <= value <= MAX_SAFE_INTEGER and int(value) == value


def _generation_bars(values, ppq, start, bar_count):
    spans = []
    selected = 0
    for value in values:
        if not isinstance(value, dict):
            raise SdkError("SDK.INVALID_STRUCTURE", "Invalid meter declaration.")
        declaration = value
        at, numerator, denominator = (declaration.get(field) for field in ("at", "numerator", "denominator"))
        if (not _tick(at) or not _tick(numerator) or not 1 <= numerator <= 64 or not _tick(denominator)
                or denominator not in (1, 2, 4, 8, 16, 32, 64)):
            raise SdkError("SDK.INVALID_STRUCTURE", "Invalid meter declaration.")
        at, numerator, denominator = int(at), int(numerator), int(denominator)
        width, remainder = divmod(4 * ppq * numerator, denominator)
        increasing = at > spans[-1][0] if spans else at == 0
        if not increasing or (at <= start and (remainder or (spans and (at - spans[-1][0]) % spans[-1][1]))):
            raise SdkError("SDK.UNSUPPORTED_FORMAT", "Generation needs increasing meter changes on whole-bar boundaries.")
        if at <= start:
            selected = len(spans)
        spans.append((at, width, numerator, denominator))
    meter = None
    if spans:
        at, width, numerator, denominator = spans[selected]
        meter = {(3, 4): "3/4", (4, 4): "4/4", (6, 8): "6/8"}.get((numerator, denominator))
    if meter is None:
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Generation requires 3/4, 4/4 or 6/8 in the selection.")
    end = start + bar_count * width
    if not _tick(end) or (start - at) % width:
        expected = "four complete bars" if bar_count == 4 else "one complete bar"
        raise SdkError("SDK.INVALID_ARGUMENT", f"Expected {expected} within the Score timeline.")
    if selected + 1 < len(spans) and spans[selected + 1][0] < end:
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "The selected bars must stay in one meter span.")
    return meter, width, end
