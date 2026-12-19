"""Check continuous effort over a bend that reverses at both note edges."""
from check_swell_voice import check
from pathlib import Path
import sys


if __name__ == "__main__":
    check(Path(sys.argv[1]), curves=True)
