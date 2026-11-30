from pathlib import Path
import sys
from ostf_sdk import read_core_visit_note_window

score = (Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("repeat.ostf")).read_bytes()
for gate in read_core_visit_note_window(score, "repeat", 0, 1200, 65536, 2000):
    print(gate.visit_id, gate.note.id, gate.note.start_tick, gate.performance_start_tick, gate.performance_end_tick)
