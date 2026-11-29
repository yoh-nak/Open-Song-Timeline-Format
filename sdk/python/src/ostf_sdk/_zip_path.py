"""UTF-8 ZIP path decoding and Unicode 15 collision keys."""

from bisect import bisect_right
from unicodedata import combining, normalize, unidata_version

from . import SdkError
from ._unicode15_data import FOLDS, REPERTOIRE

_RANGES = tuple(tuple(int(part, 16) for part in row.split(":")) for row in REPERTOIRE.split())
_STARTS = tuple(start for start, _ in _RANGES)
_FOLDS = {
    chr(int(source, 16)): "".join(chr(int(point, 16)) for point in target.split(","))
    for source, target in (row.split(":") for row in FOLDS.split())
}
# Kawi sign killer gained canonical combining class 9 in Unicode 15.
_HAS_NORMALIZATION = normalize("NFD", "a\u0300\U00011f41") == "a\U00011f41\u0300"
# Unicode 15 adds these nonzero combining classes and no canonical
# decompositions to the Unicode 14 repertoire used by CPython 3.11.
_UNICODE_15_CLASSES = {
    0x10EFD: 220, 0x10EFE: 220, 0x10EFF: 220,
    0x11F41: 9, 0x11F42: 9, 0x1E08F: 230,
    0x1E4EC: 232, 0x1E4ED: 232, 0x1E4EE: 220, 0x1E4EF: 230,
}


def _combining(char: str) -> int:
    return _UNICODE_15_CLASSES.get(ord(char), combining(char))


def _normalize(form: str, text: str) -> str:
    if text.isascii():
        return text
    if _HAS_NORMALIZATION or not any(ord(char) in _UNICODE_15_CLASSES for char in text):
        return normalize(form, text)

    ordered: list[str] = []
    marks: list[str] = []
    for char in normalize("NFD", text):
        if _combining(char):
            marks.append(char)
        else:
            ordered.extend(sorted(marks, key=_combining))
            marks.clear()
            ordered.append(char)
    ordered.extend(sorted(marks, key=_combining))
    if form == "NFD":
        return "".join(ordered)

    composed: list[str] = []
    starter = None
    previous_class = 0
    for char in ordered:
        current_class = _combining(char)
        if starter is not None and (previous_class == 0 or previous_class < current_class):
            pair = normalize("NFC", composed[starter] + char)
            if len(pair) == 1:
                composed[starter] = pair
                continue
        if current_class == 0:
            starter = len(composed)
        composed.append(char)
        previous_class = current_class
    return "".join(composed)


def _in_repertoire(codepoint: int) -> bool:
    index = bisect_right(_STARTS, codepoint) - 1
    return index >= 0 and codepoint <= _RANGES[index][1]


def decode_zip_path(name: bytes, flags: int) -> str:
    non_ascii = not name.isascii()
    if non_ascii and (not flags & 0x800 or not (_HAS_NORMALIZATION or unidata_version == "14.0.0")):
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Unicode ZIP names require the UTF-8 flag and Unicode 15 normalization.")
    try:
        path = name.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise SdkError("SDK.INVALID_PACKAGE_HEADER", "ZIP name is not valid UTF-8.") from exc
    value = path.removesuffix("/")
    if (len(value) > 1024 or any(char in "\\:%" or ord(char) < 32 or 127 <= ord(char) <= 159 for char in value)
            or any(part in ("", ".", "..") for part in value.split("/"))):
        raise SdkError("SDK.INVALID_PACKAGE_HEADER", "ZIP path is not a supported NFC relative path.")
    if non_ascii and any(not _in_repertoire(ord(char)) for char in value):
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "ZIP path uses a code point outside the Unicode 15 repertoire.")
    if value != _normalize("NFC", value):
        raise SdkError("SDK.INVALID_PACKAGE_HEADER", "ZIP path is not NFC.")
    return path


def zip_path_key(path: str) -> str:
    """Compute a comparison key without changing the member lookup name."""
    return _normalize("NFC", "".join(_FOLDS.get(char, char) for char in _normalize("NFD", path)))

