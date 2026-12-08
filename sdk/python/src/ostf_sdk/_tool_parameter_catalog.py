"""Decode host-authorized, format-neutral OSTF Tools parameter catalogs."""

from math import isfinite
from typing import Literal, NotRequired, TypedDict, cast

from . import MAX_SAFE_INTEGER, SdkError
from ._json import parse_json


class _Access(TypedDict):
    read: bool
    write: bool
    automate: bool
    modulate: bool


class _Semantic(TypedDict):
    id: str
    source: Literal["vendor", "adapter", "host"]


class _ParameterFields(TypedDict):
    id: str
    name: str
    description: NotRequired[str]
    semantic: NotRequired[_Semantic]
    access: _Access


class _LinearConversion(TypedDict):
    kind: Literal["linear"]
    nativeUnit: str
    nativeMinimum: float
    nativeMaximum: float


class _Number(_ParameterFields):
    type: Literal["number"]
    value: NotRequired[float]
    minimum: float
    maximum: float
    unit: str
    conversion: NotRequired[_LinearConversion]


class _Boolean(_ParameterFields):
    type: Literal["boolean"]
    value: NotRequired[bool]


class _ChoiceItem(TypedDict):
    id: str
    label: str


class _Choice(_ParameterFields):
    type: Literal["choice"]
    value: NotRequired[str]
    choices: list[_ChoiceItem]


DraftToolParameter = _Number | _Boolean | _Choice


class _Plugin(TypedDict):
    format: str
    pluginId: str


class DraftToolParameterCatalog(TypedDict):
    """A typed snapshot for one open project, plug-in instance and catalog revision."""

    revision: Literal[1]
    projectId: str
    instanceId: str
    projectRevision: int
    catalogRevision: int
    plugin: _Plugin
    parameters: list[DraftToolParameter]


_COMMON = {"id", "name", "type", "access"}
_OPTIONAL = {"description", "semantic", "value"}
_RIGHTS = {"read", "write", "automate", "modulate"}


def _invalid(message, pointer):
    raise SdkError("SDK.INVALID_STRUCTURE", message, pointer=pointer)


def _object(value, pointer):
    if not isinstance(value, dict):
        _invalid("Expected a catalog object.", pointer)
    return value


def _fields(value, required, optional, pointer):
    if not required <= value.keys() <= required | optional:
        _invalid("Missing or unknown catalog fields.", pointer)


def _text(value):
    return isinstance(value, str) and bool(value)


def _finite(value):
    return type(value) in (int, float) and isfinite(value)


def _revision(value):
    return _finite(value) and 0 < value <= MAX_SAFE_INTEGER and int(value) == value


def _validate_number(row, read, pointer):
    _fields(row, _COMMON | {"minimum", "maximum", "unit"}, _OPTIONAL | {"conversion"}, pointer)
    minimum, maximum = row["minimum"], row["maximum"]
    if (not _finite(minimum) or not _finite(maximum) or minimum > maximum or not isfinite(maximum - minimum)
            or not _text(row["unit"]) or (read and (not _finite(row["value"]) or not minimum <= row["value"] <= maximum))):
        _invalid("Invalid numeric domain, unit or value.", pointer)
    if "conversion" in row:
        path = pointer + "/conversion"
        conversion = _object(row["conversion"], path)
        _fields(conversion, {"kind", "nativeUnit", "nativeMinimum", "nativeMaximum"}, set(), path)
        start, end = conversion["nativeMinimum"], conversion["nativeMaximum"]
        if (conversion["kind"] != "linear" or not _text(conversion["nativeUnit"]) or not _finite(start)
                or not _finite(end) or start >= end or not isfinite(end - start) or minimum == maximum):
            _invalid("Expected a finite increasing interval for a linear conversion.", path)


def _validate_choices(row, read, pointer):
    _fields(row, _COMMON | {"choices"}, _OPTIONAL, pointer)
    if not isinstance(row["choices"], list) or not row["choices"]:
        _invalid("Expected at least one choice.", pointer + "/choices")
    ids = set()
    for index, value in enumerate(row["choices"]):
        path = f"{pointer}/choices/{index}"
        choice = _object(value, path)
        _fields(choice, {"id", "label"}, set(), path)
        if not _text(choice["id"]) or not _text(choice["label"]) or choice["id"] in ids:
            _invalid("Invalid or repeated choice ID.", path)
        ids.add(choice["id"])
    if read and (not _text(row["value"]) or row["value"] not in ids):
        _invalid("Value is not a choice ID.", pointer + "/value")


def _validate_parameter(row, pointer):
    access = _object(row.get("access"), pointer + "/access")
    _fields(access, _RIGHTS, set(), pointer + "/access")
    if any(type(access[key]) is not bool for key in _RIGHTS):
        _invalid("Expected boolean capability flags.", pointer + "/access")
    if ("value" in row) != access["read"]:
        _invalid("Current value requires the read grant.", pointer + "/value")
    if not _text(row.get("id")) or not _text(row.get("name")) or ("description" in row and not _text(row["description"])):
        _invalid("Expected nonempty parameter ID and text fields.", pointer)
    if "semantic" in row:
        semantic = _object(row["semantic"], pointer + "/semantic")
        _fields(semantic, {"id", "source"}, set(), pointer + "/semantic")
        if not _text(semantic["id"]) or semantic["source"] not in ("vendor", "adapter", "host"):
            _invalid("Expected a semantic identifier and provenance.", pointer + "/semantic")
    if row.get("type") == "number":
        _validate_number(row, access["read"], pointer)
    elif row.get("type") == "boolean":
        _fields(row, _COMMON, _OPTIONAL, pointer)
        if access["read"] and type(row["value"]) is not bool:
            _invalid("Expected a boolean value.", pointer + "/value")
    elif row.get("type") == "choice":
        _validate_choices(row, access["read"], pointer)
    else:
        _invalid("Unknown parameter type.", pointer + "/type")


def parse_draft_tool_parameter_catalog(source: bytes) -> DraftToolParameterCatalog:
    """Read a bounded draft parameter catalog and validate values against declared domains."""
    if len(source) > 65536:
        raise SdkError("SDK.RESOURCE_LIMIT", "OSTF Tools parameter catalog exceeds 65536 bytes.")
    return _validate_draft_tool_parameter_catalog(parse_json(source, require_number_round_trip=True))


def _validate_draft_tool_parameter_catalog(decoded: object) -> DraftToolParameterCatalog:
    value = _object(decoded, "")
    _fields(value, {"revision", "projectId", "instanceId", "projectRevision", "catalogRevision", "plugin", "parameters"},
            set(), "")
    if (not _revision(value["revision"]) or value["revision"] != 1 or not _text(value["projectId"])
            or not _text(value["instanceId"]) or not _revision(value["projectRevision"])
            or not _revision(value["catalogRevision"]) or not isinstance(value["parameters"], list)):
        _invalid("Invalid parameter catalog identity or revision.", "")
    plugin = _object(value["plugin"], "/plugin")
    _fields(plugin, {"format", "pluginId"}, set(), "/plugin")
    if not _text(plugin["format"]) or not _text(plugin["pluginId"]):
        _invalid("Expected native format and plug-in ID.", "/plugin")
    ids = set()
    for index, parameter in enumerate(value["parameters"]):
        pointer = f"/parameters/{index}"
        row = _object(parameter, pointer)
        _validate_parameter(row, pointer)
        if row["id"] in ids:
            _invalid("Repeated parameter ID.", pointer + "/id")
        ids.add(row["id"])
    value.update(revision=1, projectRevision=int(value["projectRevision"]), catalogRevision=int(value["catalogRevision"]))
    return cast(DraftToolParameterCatalog, value)
