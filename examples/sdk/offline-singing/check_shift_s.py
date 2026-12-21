"""Compare local shift scaling to a single crossfade on the same PCM stems."""
from pathlib import Path
import sys

from check_length_s import check
from shift_s import limited,orders
from high_s import rms


if __name__=="__main__":
    reference=None
    for ticks in (64,128,320):
        rows=[]
        for order in orders():
            for label in ("original","reverse"):
                folder=Path(sys.argv[1])/str(ticks)/order/label
                rows.extend(check(folder,order,ticks,local=limited))
        assert len(rows)==16
        if reference is None:
            reference=rows
        assert rows==reference
        print(ticks,"min/max RMS ratio",min(r[4] for r in rows),max(r[5] for r in rows))
        print("max dB",[max(r[0][j] for r in rows) for j in range(2)])
        print("phase",[rms([r[1][j] for r in rows]) for j in range(3)])
        print("pitch",[sum(r[2][j] for r in rows)/16 for j in range(3)])
        for i in (1,2):
            better=sum(r[i][2]<r[i][1] for r in rows)
            worse=sum(r[i][2]>r[i][1] for r in rows)
            print("better/worse",better,worse)
            assert better>0 and not worse
        assert all(0<=r[3]<=1 and .95<=r[4]<=r[5]<=1.05 for r in rows)
