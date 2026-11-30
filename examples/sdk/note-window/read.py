from pathlib import Path
from ostf_sdk import read_lite_note_window
data = Path('examples/sdk/note-window/phrase.ostfl.json').read_bytes()
notes = read_lite_note_window(data, 3600, 4320, 65536, 128)
print([n.pitch for n in notes])
