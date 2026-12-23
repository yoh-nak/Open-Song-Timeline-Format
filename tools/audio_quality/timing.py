import statistics
import subprocess
from pathlib import Path
import sys

for mode in sys.argv[1:]:
    results = {v: [] for v in ('before', 'after')}
    for run in range(7):
        for v in (('before', 'after') if run % 2 == 0 else ('after', 'before')):
            exe = Path(f'{v}-{mode}.exe').resolve()
            lines = subprocess.check_output([exe], text=True).splitlines()
            results[v].append([float(s) for line in lines for s in line.split()[1:]])
    for v, data in results.items():
        print(mode, v, *map(statistics.median, zip(*data)))
