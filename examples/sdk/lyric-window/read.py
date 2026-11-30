from pathlib import Path
from ostf_sdk import read_core_lyric_window

score = Path(__file__).with_name("chorus.ostf").read_bytes()
result = read_core_lyric_window(score, "lead", 4800, 6720, 65536, 2000)
print([note.id for note in result.notes])
for group in result.alignments:
    print([result.unit_text[key] for key in group.unit_ids], group.note_ids)
