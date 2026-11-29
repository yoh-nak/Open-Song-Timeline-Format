"""Print the start tick and label of each chord in a Lite chart."""
import argparse
from pathlib import Path

from ostf_sdk import expand_lite_bytes


parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("chart", type=Path)
args = parser.parse_args()
score = expand_lite_bytes(args.chart.read_bytes(), 65536, 128).core
for chord in score["harmony"]["chords"]:
    print(chord["start"], chord["label"])
