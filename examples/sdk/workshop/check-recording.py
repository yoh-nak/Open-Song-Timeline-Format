"""Compare a host-selected file with the recording declared in a standalone score."""
import json
from pathlib import Path
import sys

from ostf_sdk import identify_bytes, inspect_native_core_candidate

if len(sys.argv) != 4:
    raise SystemExit("Usage: python check-recording.py SCORE RESOURCE_ID RECORDING")
score_path, resource_id, audio_path = sys.argv[1:]
score_limit = 1024 * 1024
audio_limit = 16 * 1024 * 1024
with Path(score_path).open("rb") as stream:
    score = inspect_native_core_candidate(stream.read(score_limit + 1), score_limit)
resources = json.loads(score.original.copy_bytes())["resources"]
selected = [resource for resource in resources if resource["id"] == resource_id]
if len(selected) != 1 or selected[0]["kind"] != "audio":
    raise SystemExit("Expected one audio resource with the selected ID.")
recording = selected[0]
with Path(audio_path).open("rb") as stream:
    actual = identify_bytes(stream.read(audio_limit + 1), audio_limit)
status = "unpinned"
if "sha256" in recording:
    status = "match" if recording["sha256"] == actual.sha256 else "mismatch"
print(json.dumps({"uri": recording["uri"], "status": status, "bytes": actual.byte_length, "sha256": actual.sha256}))
if status == "mismatch":
    raise SystemExit(1)
