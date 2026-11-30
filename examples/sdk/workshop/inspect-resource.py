from pathlib import Path
from ostf_sdk import inspect_supplied_core_resource

folder = Path(__file__).resolve().parent
score = (folder / "daybreak-with-audio.ostf").read_bytes()
recording = (folder / "song/base.wav").read_bytes()
resource = inspect_supplied_core_resource(score, "daybreak.preview", recording, 65536, 400000)
print(resource["uri"], resource["identity"]["byteLength"], "unpinned" if resource["declaredSha256"] is None else "match")
