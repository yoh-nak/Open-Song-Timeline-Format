from decimal import Decimal, InvalidOperation
import json
import math
import re

from . import ByteSequence, MAX_SAFE_INTEGER, SdkError

_TOKEN = re.compile(
    r'"(?:[^"\\\x00-\x1f]|\\(?:["\\/bfnrt]|u[0-9a-fA-F]{4}))*"'
    r'|[{}\[\]:,]|-?(?:0|[1-9][0-9]*)(?:\.[0-9]+)?(?:[eE][+-]?[0-9]+)?'
    r'|true|false|null|[ \t\r\n]+'
)


def parse_json(source: bytes, *, require_number_round_trip: bool = False) -> object:
    try:
        decoded = source.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise SdkError("SDK.INVALID_JSON", "Input must be UTF-8.") from exc
    _inspect_depth(decoded)
    try:
        number = _round_trip_number if require_number_round_trip else _number
        value = json.loads(decoded, object_pairs_hook=_unique_object, parse_int=number, parse_float=number)
    except json.JSONDecodeError as exc:
        raise SdkError("SDK.INVALID_JSON", "Input must be one BOM-free JSON value.") from exc
    return value


def _parse_exact_json(source: bytes) -> object:
    """Decode decimals without rounding after the package reader checks size and number bounds."""
    def number(token):
        # Zero remains exact even when its exponent exceeds Decimal's range.
        return Decimal(token) if token.lower().partition("e")[0].strip("-0.") else Decimal(0)

    return json.loads(source, parse_int=number, parse_float=number, object_pairs_hook=_unique_object)


def _round_trip_number(token: str) -> float:
    value = _number(token)
    if value and Decimal(token) != Decimal(str(value)):
        raise SdkError("SDK.NUMBER_RANGE", "JSON number cannot round-trip through the Lite conversion.")
    return value


def _scoped_decimal_ratio(source: bytes, path: tuple[str | int, ...]) -> tuple[int, int]:
    """Recover a selected numeric token as an exact, bounded integer ratio."""
    _, read_ratio = _scoped_decimal_reader(source)
    return read_ratio(path)


def _scoped_decimal_reader(source: bytes):
    value = parse_json(source)
    decoded = source.decode("utf-8")
    return value, lambda path: _decimal_ratio_at(decoded, path)


def _decimal_ratio_at(decoded: str, path: tuple[str | int, ...]) -> tuple[int, int]:
    token = _TOKEN.match(decoded, len(decoded) - len(decoded.lstrip(" \t\r\n")))
    for part in path:
        if type(part) is int and token[0] == "[":
            token = next((item for index, item in enumerate(_array_value_tokens(decoded, token)) if index == part), None)
            if token is None:
                raise SdkError("SDK.INVALID_STRUCTURE", "Missing array member for scoped edit.")
        elif isinstance(part, str) and token[0] == "{":
            token = _object_field_token(decoded, token.start(), part)
        else:
            raise SdkError("SDK.INVALID_STRUCTURE", "Invalid path to a JSON number.")
    return _decimal_token_ratio(token[0])


def _decimal_token_ratio(token: str) -> tuple[int, int]:
    match = re.fullmatch(r"(-?)(\d+)(?:\.(\d+))?(?:[eE]([+-]?\d+))?", token, re.ASCII)
    if match is None:
        raise SdkError("SDK.INVALID_STRUCTURE", "Selected JSON value must be a number.")
    sign, whole, fraction, exponent = match.groups()
    fraction = fraction or ""
    digits = whole + fraction
    scale = int(exponent or "0") - len(fraction)
    if abs(scale) > 768:
        raise SdkError("SDK.NUMBER_RANGE", "Selected decimal exceeds the exact arithmetic bounds.")
    coefficient = int(sign + digits)
    return (coefficient * 10**scale, 1) if scale >= 0 else (coefficient, 10**-scale)


def _validated_decimal_array_field_ratios(source: bytes, owner: str, array: str, field: str):
    """Read exact numbers in a validated object array in source order."""
    decoded = source.decode("utf-8")
    parent = _object_field_token(decoded, 0, owner)
    opening = _object_field_token(decoded, parent.start(), array)
    for row in _array_value_tokens(decoded, opening):
        yield _decimal_token_ratio(_object_field_token(decoded, row.start(), field)[0])


def _object_field_token(decoded: str, start: int, key: str) -> re.Match[str]:
    depth = 0
    for match in _TOKEN.finditer(decoded, start):
        token = match[0]
        if token in ("{", "["):
            depth += 1
        elif token in ("}", "]"):
            depth -= 1
            if depth == 0:
                break
        elif depth == 1 and token.startswith('"'):
            colon = _FIELD_COLON.match(decoded, match.end())
            if colon is not None and json.loads(token) == key:
                value = _TOKEN.match(decoded, colon.end())
                if value is not None:
                    return value
                break
    raise SdkError("SDK.INVALID_STRUCTURE", "Missing JSON field value for scoped edit.")


_FIELD_COLON = re.compile(r"[ \t\r\n]*:[ \t\r\n]*")


def _append_validated_root_array_member(source: bytes, key: str, value: object, max_byte_length: int) -> ByteSequence:
    return _append_validated_array_members(source, (key,), (value,), max_byte_length)


def _append_validated_array_members(source, path, values, max_byte_length):
    return _insert_validated_array_members(source, path, values, max_byte_length)


def _insert_validated_array_members(source, path, values, max_byte_length, before_index=None):
    decoded = source.decode("utf-8")
    opening = _array_path_token(decoded, path)
    encoded = ",".join(json.dumps(value, separators=(",", ":")) for value in values)
    if before_index is not None:
        index = _array_item_token(decoded, opening, before_index).start()
        data = decoded[:index] + encoded + "," + decoded[index:]
        return ByteSequence.capture(data.encode("utf-8"), max_byte_length)
    depth = 0
    occupied = False
    for match in _TOKEN.finditer(decoded, opening.end()):
        token = match[0]
        if token == "]" and depth == 0:
            added = ("," if occupied else "") + encoded
            return ByteSequence.capture((decoded[:match.start()] + added + decoded[match.start():]).encode("utf-8"), max_byte_length)
        if token in ("[", "{"):
            depth += 1
        elif token in ("]", "}"):
            depth -= 1
        occupied = occupied or bool(token.strip())
    raise SdkError("SDK.INVALID_STRUCTURE", "Missing root array close token.")


def _remove_validated_array_member(source, path, index, max_byte_length):
    """Remove one value and its separator, retaining the surrounding tokens and whitespace."""
    decoded = source.decode("utf-8")
    item = _array_item_token(decoded, _array_path_token(decoded, path), index)
    before = decoded[:item.start()]
    after = decoded[_json_value_end(decoded, item):]
    following = re.match(r"[ \t\r\n]*,", after)
    if following:
        updated = before + after[:following.end() - 1] + after[following.end():]
    else:
        updated = re.sub(r",([ \t\r\n]*)\Z", r"\1", before) + after
    return ByteSequence.capture(updated.encode("utf-8"), max_byte_length)


def _array_path_token(decoded, path):
    opening = None
    for part in path:
        if isinstance(part, int):
            if opening is None:
                raise SdkError("SDK.INVALID_STRUCTURE", "A scoped array edit starts in a JSON object.")
            opening = _array_item_token(decoded, opening, part)
        else:
            opening = _object_field_token(decoded, opening.start() if opening else 0, part)
    if opening is None or opening[0] != "[":
        raise SdkError("SDK.INVALID_STRUCTURE", "Expected an array for scoped edit.")
    return opening


def _array_value_tokens(decoded, opening):
    if opening[0] != "[":
        raise SdkError("SDK.INVALID_STRUCTURE", "Expected an array for scoped edit.")
    depth = 0
    expect_item = True
    for match in _TOKEN.finditer(decoded, opening.end()):
        token = match[0]
        if depth == 0:
            if token == "]":
                break
            if token == ",":
                expect_item = True
            elif expect_item and token.strip():
                yield match
                expect_item = False
        if token in ("{", "["):
            depth += 1
        elif token in ("}", "]"):
            depth -= 1


def _array_item_token(decoded: str, opening: re.Match[str], index: int) -> re.Match[str]:
    for position, match in enumerate(_array_value_tokens(decoded, opening)):
        if position == index:
            return match
    raise SdkError("SDK.INVALID_STRUCTURE", "Missing array member for scoped edit.")


def _replace_validated_clip_note_rows(source, track_index, clip_index, replacements, max_byte_length):
    decoded = source.decode("utf-8")
    track = _array_item_token(decoded, _object_field_token(decoded, 0, "tracks"), track_index)
    clip = _array_item_token(decoded, _object_field_token(decoded, track.start(), "clips"), clip_index)
    notes = _object_field_token(decoded, clip.start(), "notes")
    fragments = []
    cursor = 0
    for index, item in enumerate(_array_value_tokens(decoded, notes)):
        rows = replacements.get(index)
        if rows is None:
            continue
        fragments.extend((decoded[cursor:item.start()], ",".join(
            json.dumps(row, ensure_ascii=False, separators=(",", ":")) for row in rows)))
        cursor = _json_value_end(decoded, item)
    fragments.append(decoded[cursor:])
    return ByteSequence.capture("".join(fragments).encode("utf-8"), max_byte_length)


def _extend_validated_scale_targets(source, target_additions, max_byte_length):
    if not target_additions:
        return source
    decoded = source.copy_bytes().decode("utf-8")
    harmony = _object_field_token(decoded, 0, "harmony")
    scales = _object_field_token(decoded, harmony.start(), "scales")
    fragments = []
    cursor = added_bytes = 0
    for scale_index, scale in enumerate(_array_value_tokens(decoded, scales)):
        additions = target_additions.get(scale_index)
        if not additions:
            continue
        targets = _object_field_token(decoded, scale.start(), "targets")
        for target_index, target in enumerate(_array_value_tokens(decoded, targets)):
            ids = additions.get(target_index)
            if not ids:
                continue
            text = "".join("," + json.dumps({"type": "note", "id": identifier}, separators=(",", ":"))
                           for identifier in ids)
            added_bytes += len(text)  # New Note IDs are restricted to ASCII.
            if added_bytes > max_byte_length - source.byte_length:
                raise SdkError("SDK.RESOURCE_LIMIT", "Note split Scale targets exceed the byte limit.")
            end = _json_value_end(decoded, target)
            fragments.extend((decoded[cursor:end], text))
            cursor = end
    fragments.append(decoded[cursor:])
    return ByteSequence.capture("".join(fragments).encode("utf-8"), max_byte_length)


def _rewrite_validated_note_velocities(source, track_index, clip_index, updates, max_byte_length):
    decoded = source.decode("utf-8")
    track = _array_item_token(decoded, _object_field_token(decoded, 0, "tracks"), track_index)
    clip = _array_item_token(decoded, _object_field_token(decoded, track.start(), "clips"), clip_index)
    notes = _object_field_token(decoded, clip.start(), "notes")
    fragments = []
    cursor = 0
    for index, item in enumerate(_array_value_tokens(decoded, notes)):
        if index not in updates:
            continue
        before, after = updates[index]
        if before is None:
            end = _object_field_token(decoded, item.start(), "id").end()
            fragments.extend((decoded[cursor:end], ',"velocity":' + str(after)))
            cursor = end
        else:
            token = _object_field_token(decoded, item.start(), "velocity")
            fragments.extend((decoded[cursor:token.start()], str(after)))
            cursor = token.end()
    fragments.append(decoded[cursor:])
    return ByteSequence.capture("".join(fragments).encode("utf-8"), max_byte_length)


def _omit_validated_root_array_items(source, field, omitted_indices, max_byte_length, *, owner_key=None, owner_index=None):
    decoded = source.decode("utf-8")
    owner = None if owner_key is None else _object_field_token(decoded, 0, owner_key)
    if owner is not None and owner_index is not None:
        owner = _array_item_token(decoded, owner, owner_index)
    owner_start = 0 if owner is None else owner.start()
    opening = _object_field_token(decoded, owner_start, field)
    kept = [decoded[item.start():_json_value_end(decoded, item)]
            for index, item in enumerate(_array_value_tokens(decoded, opening)) if index not in omitted_indices]
    text = decoded[:opening.end()] + ",".join(kept) + decoded[_json_value_end(decoded, opening) - 1:]
    return ByteSequence.capture(text.encode("utf-8"), max_byte_length)


def _rewrite_validated_object_array(source, owner, field, updates, max_byte_length):
    decoded = source.decode("utf-8")
    array = _object_field_token(decoded, 0 if owner is None else _object_field_token(decoded, 0, owner).start(), field)
    fragments = []
    cursor = count = 0
    for count, item in enumerate(_array_value_tokens(decoded, array), start=1):
        if count > len(updates) or item[0] != "{":
            raise SdkError("SDK.INVALID_STRUCTURE", "Unexpected object array in scoped edit.")
        strings, append_after, added, *object_edits = updates[count - 1]
        edits = []
        for key, value in strings.items():
            token = _object_field_token(decoded, item.start(), key)
            if not token[0].startswith('"'):
                raise SdkError("SDK.INVALID_STRUCTURE", "Expected a string for scoped edit.")
            edits.append((token.start(), token.end(), json.dumps(value, ensure_ascii=False)))
        for key, value in (object_edits[0] if object_edits else {}).items():
            token = _object_field_token(decoded, item.start(), key)
            if token[0] != "{":
                raise SdkError("SDK.INVALID_STRUCTURE", "Expected an object for scoped edit.")
            edits.append((token.start(), _json_value_end(decoded, token),
                          json.dumps(value, ensure_ascii=False, separators=(",", ":"))))
        end = _object_field_token(decoded, item.start(), append_after).end()
        edits.append((end, end, "".join("," + json.dumps(key, ensure_ascii=False) + ":"
                                       + json.dumps(value, ensure_ascii=False, separators=(",", ":"))
                                       for key, value in added.items())))
        for start, end, text in sorted(edits):
            fragments.extend((decoded[cursor:start], text))
            cursor = end
    if count != len(updates):
        raise SdkError("SDK.INVALID_STRUCTURE", "Missing object array member in scoped edit.")
    fragments.append(decoded[cursor:])
    return ByteSequence.capture("".join(fragments).encode("utf-8"), max_byte_length)


def _replace_validated_nested_string(
    source: bytes, owner_key: str | None, field: str, value: str, max_byte_length: int, *, index: int | None = None,
) -> ByteSequence:
    decoded = source.decode("utf-8")
    start = 0
    if owner_key is not None:
        container = _object_field_token(decoded, 0, owner_key)
        owner = container if index is None else _array_item_token(decoded, container, index)
        if owner[0] != "{":
            raise SdkError("SDK.INVALID_STRUCTURE", "Expected an object for scoped edit.")
        start = owner.start()
    old = _object_field_token(decoded, start, field)
    if not old[0].startswith('"'):
        raise SdkError("SDK.INVALID_STRUCTURE", "Expected a string for scoped edit.")
    next_text = decoded[:old.start()] + json.dumps(value, ensure_ascii=False) + decoded[old.end():]
    return ByteSequence.capture(next_text.encode("utf-8"), max_byte_length)


def _replace_validated_array_scalars(
    source: bytes, array_key: str | tuple[str | int, ...], field: str,
    replacements: dict[int, str | int | float | bool | None], max_byte_length: int,
) -> ByteSequence:
    """Replace existing scalar fields in validated array rows in one pass."""
    decoded = source.decode("utf-8")
    array = _array_path_token(decoded, (array_key,) if isinstance(array_key, str) else array_key)
    fragments = []
    cursor = replaced = 0
    for index, row in enumerate(_array_value_tokens(decoded, array)):
        if index not in replacements:
            continue
        old = _object_field_token(decoded, row.start(), field)
        fragments.extend((decoded[cursor:old.start()], json.dumps(replacements[index], ensure_ascii=False)))
        cursor = _json_value_end(decoded, old)
        replaced += 1
    if replaced != len(replacements):
        raise SdkError("SDK.INVALID_STRUCTURE", "Missing array row for scoped edit.")
    fragments.append(decoded[cursor:])
    return ByteSequence.capture("".join(fragments).encode("utf-8"), max_byte_length)


def _replace_validated_nested_string_array(source, array_key, index, field, values, max_byte_length):
    """Replace a string array in a validated object row, preserving surrounding bytes."""
    decoded = source.decode("utf-8")
    container = _object_field_token(decoded, 0, array_key)
    owner = _array_item_token(decoded, container, index)
    old = _object_field_token(decoded, owner.start(), field)
    if owner[0] != "{" or old[0] != "[":
        raise SdkError("SDK.INVALID_STRUCTURE", "Expected a nested array for scoped edit.")
    end = _json_value_end(decoded, old)
    replacement = json.dumps(values, ensure_ascii=False, separators=(",", ":"))
    return ByteSequence.capture((decoded[:old.start()] + replacement + decoded[end:]).encode("utf-8"), max_byte_length)


def _replace_validated_nested_array_number(source, array_key, index, nested_key, nested_index,
                                          field, value, max_byte_length):
    decoded = source.decode("utf-8")
    row = _array_item_token(decoded, _object_field_token(decoded, 0, array_key), index)
    nested = _array_item_token(decoded, _object_field_token(decoded, row.start(), nested_key), nested_index)
    old = _object_field_token(decoded, nested.start(), field)
    if value in (0, 1):
        value = int(value)
    updated = decoded[:old.start()] + json.dumps(value) + decoded[_json_value_end(decoded, old):]
    return ByteSequence.capture(updated.encode("utf-8"), max_byte_length)


def _replace_validated_root_array_member(
    source: bytes, array_key: str, index: int, value: object, max_byte_length: int,
) -> ByteSequence:
    """Replace one member of a validated root array while retaining every surrounding token."""
    decoded = source.decode("utf-8")
    item = _array_item_token(decoded, _object_field_token(decoded, 0, array_key), index)
    encoded = json.dumps(value, ensure_ascii=False, separators=(",", ":"))
    updated = decoded[:item.start()] + encoded + decoded[_json_value_end(decoded, item):]
    return ByteSequence.capture(updated.encode("utf-8"), max_byte_length)


def _insert_validated_nested_string(
    source: bytes, owner_key: str | None, after_key: str, key: str, value: object, max_byte_length: int, *, index: int | None = None,
) -> ByteSequence:
    """Add a member after a known string field in an already validated object."""
    decoded = source.decode("utf-8")
    owner = None if owner_key is None else _object_field_token(decoded, 0, owner_key)
    if owner is not None and index is not None:
        owner = _array_item_token(decoded, owner, index)
    start = 0 if owner is None else owner.start()
    anchor = _object_field_token(decoded, start, after_key)
    member = "," + json.dumps(key, ensure_ascii=False) + ":" + json.dumps(value, ensure_ascii=False, separators=(",", ":"))
    return ByteSequence.capture((decoded[:anchor.end()] + member + decoded[anchor.end():]).encode("utf-8"), max_byte_length)


def _remove_validated_nested_string(source: bytes, owner_key: str, key: str, max_byte_length: int) -> ByteSequence:
    return _remove_validated_object_field(source, owner_key, key, max_byte_length)


def _remove_validated_object_field(source: bytes, owner_key: str | None, key: str, max_byte_length: int) -> ByteSequence:
    """Remove a field and adjacent comma from a validated non-singleton object."""
    decoded = source.decode("utf-8")
    owner_start = decoded.index("{") if owner_key is None else _object_field_token(decoded, 0, owner_key).start()
    value = _object_field_token(decoded, owner_start, key)
    value_end = _json_value_end(decoded, value)
    depth = 0
    preceding_comma = -1
    following_comma = re.compile(r"[ \t\r\n]*,")
    for match in _TOKEN.finditer(decoded, owner_start + 1):
        token = match[0]
        if depth == 0:
            if token == "}":
                break
            if token == ",":
                preceding_comma = match.start()
            if token.startswith('"'):
                colon = _FIELD_COLON.match(decoded, match.end())
                if colon is not None and colon.end() == value.start():
                    following = following_comma.match(decoded, value_end)
                    if following is not None:
                        next_text = decoded[:match.start()] + decoded[value_end:following.end() - 1] + decoded[following.end():]
                        return ByteSequence.capture(next_text.encode("utf-8"), max_byte_length)
                    if preceding_comma >= 0:
                        next_text = decoded[:preceding_comma] + decoded[preceding_comma + 1:match.start()] + decoded[value_end:]
                        return ByteSequence.capture(next_text.encode("utf-8"), max_byte_length)
        if token in ("{", "["):
            depth += 1
        elif token in ("}", "]"):
            depth -= 1
    raise SdkError("SDK.INVALID_STRUCTURE", "Missing member separator for scoped removal.")


def _inspect_depth(decoded: str) -> None:
    stack: list[str] = []
    position = 0
    while position < len(decoded):
        token = _TOKEN.match(decoded, position)
        if token is None:
            raise SdkError("SDK.INVALID_JSON", "Input must be one BOM-free JSON value.")
        position = token.end()
        if token[0] in ("{", "["):
            if len(stack) == 64:
                raise SdkError("SDK.RESOURCE_LIMIT", "JSON nesting exceeds 64 containers.")
            stack.append("}" if token[0] == "{" else "]")
        elif token[0] in ("}", "]"):
            if not stack or stack.pop() != token[0]:
                raise SdkError("SDK.INVALID_JSON", "Mismatched JSON containers.")


def _unique_object(pairs: list[tuple[str, object]]) -> dict[str, object]:
    result: dict[str, object] = {}
    for key, value in pairs:
        if key in result:
            raise SdkError("SDK.DUPLICATE_KEY", "Duplicate decoded JSON object key.")
        result[key] = value
    return result


def _number(token: str) -> float:
    if len(token) > 128:
        raise SdkError("SDK.RESOURCE_LIMIT", "JSON number token exceeds 128 characters.")
    value = float(token)
    mantissa = token.lower().split("e", 1)[0]
    if not mantissa.strip("-0."):
        return value
    error = SdkError("SDK.NUMBER_RANGE", "JSON number exceeds the inspection range or rounds to an integer.")
    if not math.isfinite(value) or value == 0 or abs(value) > MAX_SAFE_INTEGER:
        raise error
    if value.is_integer():
        try:
            exact = Decimal(token)
        except InvalidOperation as exc:
            raise error from exc
        if exact != int(value):
            raise error
    return value


def json_member_byte_length(source: bytes, key: str) -> int:
    """Count the encoded bytes of a top-level member value after strict JSON parsing."""
    text = source.decode("utf-8")
    first = _object_field_token(text, 0, key)
    return len(text[first.start():_json_value_end(text, first)].encode("utf-8"))


def _json_value_end(text, first):
    end = first.end()
    if first[0] in ("{", "["):
        depth = 1
        for token in _TOKEN.finditer(text, end):
            if token[0] in ("{", "["):
                depth += 1
            if token[0] in ("}", "]"):
                depth -= 1
            if depth == 0:
                end = token.end()
                break
    return end


def _equal_json(left: object, right: object) -> bool:
    if type(left) is not type(right):
        return False
    if isinstance(left, dict):
        return left.keys() == right.keys() and all(_equal_json(value, right[key]) for key, value in left.items())
    if isinstance(left, list):
        return len(left) == len(right) and all(_equal_json(a, b) for a, b in zip(left, right))
    return left == right


def _resolve_pointer(value: object, pointer: str, missing: object) -> object:
    if not pointer:
        return value
    for token in pointer[1:].split("/"):
        key = token.replace("~1", "/").replace("~0", "~")
        if isinstance(value, list):
            if len(key) > len(str(len(value))) or not re.fullmatch(r"0|[1-9][0-9]*", key):
                return missing
            index = int(key)
            if index >= len(value):
                return missing
            value = value[index]
        elif isinstance(value, dict) and key in value:
            value = value[key]
        else:
            return missing
    return value
