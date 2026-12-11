"""Capture repeat-plan candidates using the installed Python SDK."""

from base64 import b64encode
import json
from zipfile import ZIP_STORED

from ostf_sdk import open_project
from ostf_sdk.conversion import (
    preview_musicxml_ostfp_repeat, preview_musicxml_repeat, stage_musicxml_ostfp_repeat, stage_musicxml_repeat,
)
from stage_ostfp_initial_tempo import LIMITS
from stage_repeat_plan import TempoError
from test_ostfp_tempo_stage import digest
from test_stage_repeat_plan import CORE, MAPPING, PLAN_ID, XML, repeat_package


def encoded(data):
    return b64encode(data).decode("ascii")


def identity(data):
    return {"byteLength": len(data), "sha256": digest(data)}


def stage_core(xml, score, mapping, *, plan_id, accepted):
    result = stage_musicxml_repeat(xml, score, mapping, plan_id=plan_id, accepted=accepted)
    if result.status != "complete" or result.candidate is None:
        raise ValueError("The reviewed Core repeat did not produce a complete candidate.")
    candidate = result.candidate.copy_bytes()
    expected = {
        "scope": "repeat-plan",
        "source": {"format": "MusicXML", "version": "4.0", **identity(xml)},
        "base": {"format": "OSTF", "version": "6.0.0", **identity(score)},
        "mapping": identity(mapping),
        "output": {"format": "OSTF", "version": "6.0.0", **identity(candidate)},
        "losses": [],
    }
    if result.report != expected:
        raise ValueError("The Core repeat report differs from the exact input and output identities.")
    return candidate


def stage_package(xml, package, mapping, *, plan_id, accepted, review_recordings=False):
    result = stage_musicxml_ostfp_repeat(
        xml, package, mapping, plan_id=plan_id, accepted=accepted, review_recordings=review_recordings,
    )
    if result.status != "complete" or result.candidate is None:
        raise ValueError("The reviewed OSTFP repeat did not produce a complete candidate.")
    candidate = result.candidate.copy_bytes()
    project = open_project(package, LIMITS)
    expected = {
        "scope": "repeat-plan",
        "source": {"format": "MusicXML", "version": "4.0", **identity(xml)},
        "base": {"format": "OSTFP", "version": "2.0.0", **identity(package)},
        "embeddedCore": {"format": "OSTF", "version": "6.0.0", "path": project.score_path,
                         **identity(project.score.original.copy_bytes())},
        "mapping": identity(mapping),
        "output": {"format": "OSTFP", "version": "2.0.0", **identity(candidate)},
        "changedMembers": accepted["changedMembers"],
        "losses": [],
    }
    if result.report != expected:
        raise ValueError("The OSTFP repeat report differs from the exact input and output identities.")
    return candidate


def capture(label, base, preview, stage, **options):
    options = {"plan_id": PLAN_ID, **options}
    reviewed = preview(XML, base, MAPPING, **options)
    candidate = stage(XML, base, MAPPING, accepted=reviewed, **options)
    reopened = preview(XML, candidate, MAPPING, **options)
    reused = stage(XML, candidate, MAPPING, accepted=reopened, **options)
    if reopened["action"] != "reuse" or reused != candidate:
        raise ValueError("The reopened repeat plan changed the output bytes.")
    try:
        stage(XML, base, MAPPING + b" ", accepted=reviewed, **options)
    except TempoError as error:
        stale = {"status": "rejected", "code": error.code, "candidateBytes": None}
    else:
        raise ValueError("The importer accepted a changed measure mapping.")
    return {
        "case": label,
        "status": "complete",
        "baseBytes": encoded(base),
        "candidateBytes": encoded(candidate),
        "preview": reviewed,
        "report": {
            "scope": "repeat-plan",
            "source": identity(XML),
            "mapping": identity(MAPPING),
            "base": identity(base),
            "output": identity(candidate),
            "losses": [],
        },
        "staleMapping": stale,
    }


if __name__ == "__main__":
    package, _, _ = repeat_package(compression=ZIP_STORED)
    recorded, _, _ = repeat_package(compression=ZIP_STORED, recording_mode="native")
    print(json.dumps([
        capture("core", CORE, preview_musicxml_repeat, stage_core),
        capture("ostfp", package, preview_musicxml_ostfp_repeat, stage_package),
        capture("ostfp-native-recording", recorded, preview_musicxml_ostfp_repeat, stage_package,
                review_recordings=True),
    ], ensure_ascii=True, separators=(",", ":")))
