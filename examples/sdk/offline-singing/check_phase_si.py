"""Run the same external host, pitch edit and vowel seek with both low modes."""
from pathlib import Path
import sys

from check_cycle_si import check


if __name__=="__main__":
    check(Path(sys.argv[1]),"phase-si","cycle-si",("cycle","phase"),2880)
