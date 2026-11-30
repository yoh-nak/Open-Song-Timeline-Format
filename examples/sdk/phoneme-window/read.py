from pathlib import Path
from ostf_sdk import read_core_phoneme_window

score = Path(__file__).with_name("phrase.ostf").read_bytes()
for event in read_core_phoneme_window(score, "voice.lead", "chorus", 3800, 3960, 65536, 2000):
    print(event.symbol, event.clip_offset_tick, event.start_tick, event.end_tick, event.unit_id)
