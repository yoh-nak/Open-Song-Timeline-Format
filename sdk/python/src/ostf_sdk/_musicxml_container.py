"""Bounded, single-document MusicXML containers. Never extract members to disk."""
from hashlib import sha256
from io import BytesIO
from xml.etree import ElementTree as ET
from zipfile import BadZipFile, ZipFile, ZipInfo, ZIP_DEFLATED, ZIP_STORED
from zlib import error as DeflateError

from . import SdkError
from ._musicxml_checked import checked_export
from ._musicxml_import import _import_musicxml

_MANIFEST = "META-INF/container.xml"
_TYPE = b"application/vnd.recordare.musicxml"
_XML = "application/vnd.recordare.musicxml+xml"
_LIMIT = 1024 * 1024


def _check(ok):
    if not ok:
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Expected one bounded MXL score and a UTF-8 container.")


def _unpack(data):
    try:
        with ZipFile(BytesIO(data)) as archive:
            names = archive.namelist()
            _check(len(names) in (2, 3) and len(set(names)) == len(names) and _MANIFEST in names)
            for item in archive.infolist():
                _check(item.orig_filename == item.filename and not item.flag_bits & 1
                       and item.compress_type in (ZIP_STORED, ZIP_DEFLATED)
                       and item.file_size <= _LIMIT)
            if "mimetype" in names:
                _check(archive.read("mimetype") == _TYPE)
            _check(archive.getinfo(_MANIFEST).file_size <= 16384)
            text = archive.read(_MANIFEST).decode("utf-8-sig")
            _check("<!" not in text and "\0" not in text)
            root = ET.fromstring(text)
            _check(root.tag == "container" and len(root) == 1 and root[0].tag == "rootfiles"
                   and len(root[0]) == 1 and root[0][0].tag == "rootfile" and not len(root[0][0]))
            entry = root[0][0]
            path = entry.get("full-path", "")
            _check(entry.get("media-type", _XML) == _XML and path not in ("mimetype", _MANIFEST)
                   and not any(c in path for c in "\\:")
                   and all(part not in ("", ".", "..") for part in path.split("/"))
                   and path in names and set(names) <= {path, _MANIFEST, "mimetype"})
            return archive.read(path)
    except (BadZipFile, DeflateError, OSError, EOFError, NotImplementedError,
            ValueError, ET.ParseError, LookupError, RuntimeError) as exc:
        raise SdkError("SDK.UNSUPPORTED_FORMAT", "Invalid MXL archive or manifest.") from exc


def import_score(data, *, fallback_bpm=None, chord_reference=None):
    if not data.startswith(b"PK"):
        return _import_musicxml(data, fallback_bpm=fallback_bpm, chord_reference=chord_reference)
    xml = _unpack(data)
    core, report = _import_musicxml(xml, fallback_bpm=fallback_bpm, chord_reference=chord_reference)
    return core, dict(report, container="mxl", musicXmlSha256=sha256(xml).hexdigest(),
                      sourceSha256=sha256(data).hexdigest())


def export_mxl(data, *, chord_reference=None):
    xml, report = checked_export(data, chord_reference=chord_reference)
    return pack_checked(xml, report)


def pack_checked(xml, report):
    buffer = BytesIO()
    with ZipFile(buffer, "w") as archive:
        archive.writestr(ZipInfo("mimetype"), _TYPE)
        archive.writestr(ZipInfo(_MANIFEST), (
            '<container><rootfiles><rootfile full-path="score.musicxml" '
            f'media-type="{_XML}"/></rootfiles></container>').encode(), ZIP_DEFLATED)
        archive.writestr(ZipInfo("score.musicxml"), xml, ZIP_DEFLATED)
    output = buffer.getvalue()
    _check(len(output) <= _LIMIT and _unpack(output) == xml)
    return output, dict(report, operation="export-mxl", container="mxl",
                        musicXmlSha256=sha256(xml).hexdigest(), outputSha256=sha256(output).hexdigest())
