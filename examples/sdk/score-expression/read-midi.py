from pathlib import Path
from ostf_sdk import read_core_midi_event_window

score = Path(__file__).with_name("hold-the-d.ostf").read_bytes()
messages = read_core_midi_event_window(score, "lite.melody", "lite.clip.2", 4800, 6720, len(score), 2000)
for event in messages:
    value = event.value14 if event.type == "pitchBend" else event.value
    print(event.start_tick, event.type, value)
