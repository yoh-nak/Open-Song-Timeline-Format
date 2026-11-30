"""Write a new Core alongside the original so its relative recording URI still resolves."""
from pathlib import Path
import sys

from ostf_sdk import identify_bytes, replace_candidate_core_title

if len(sys.argv) != 4:
    raise SystemExit("Usage: python rename-score.py SOURCE TITLE OUTPUT_FILENAME.ostf")
source_path, title, name = sys.argv[1:]
if not title or Path(name).name != name or not name.endswith(".ostf"):
    raise SystemExit("Choose a title and an .ostf filename in the original directory.")
limit = 1024 * 1024
source_path = Path(source_path)
with source_path.open("rb") as stream:
    source = stream.read(limit + 1)
revised = replace_candidate_core_title(source, identify_bytes(source, limit), title, limit)
with source_path.with_name(name).open("xb") as stream:
    stream.write(revised.copy_bytes())
