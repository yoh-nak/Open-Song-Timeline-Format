from pathlib import Path
import json
from ostf_sdk.conversion import migrate_core_with_supplied_resources

folder = Path(__file__).resolve().parent
score = (folder / "daybreak-legacy.ostf").read_bytes()
take = (folder / "song/base.wav").read_bytes()
files = {"daybreak.preview": take}
result = migrate_core_with_supplied_resources(score, files, 65536, 400000, 400000)
upgraded = json.loads(result["migration"].output.copy_bytes())
recording, = result["resources"]
print(upgraded["version"], recording["uri"], recording["identity"]["byteLength"], recording["identity"]["sha256"])
