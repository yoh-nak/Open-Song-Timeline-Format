"""Bounded eighth rest and single-flag probes for the study engraving."""


def read_mixed(page, layout, cells, enabled):
    pixels = page.split(b"\n",3)[3]
    width, height = layout["width"], layout["height"]
    unit, base = layout["space"], layout["lines"][-1]
    handled = set()
    for index,cell in enumerate(cells):
        origin = layout["beatCenters"][index]

        def ink(x,y):
            col,row = int(origin+x*unit), int(base-y*unit)
            return 0 <= col < width and 0 <= row < height and pixels[row*width+col] < 155

        def stroke(x,y):
            return any(ink(x+d,y) for d in (-.06,0,.06))

        def rest(x):
            dot = all(ink(x-.26+d,2.64+h) for d,h in ((0,.1),(-.11,0),(.11,0),(0,-.1)))
            slash = all(stroke(x+.4-(2.85-y)*.4,y) for y in (2.72,2.4,1.72,1.43,1.17))
            return dot, slash

        def flagged(x):
            return all(stroke(x+dx,y) for dx,y in ((.87,3.16),(1.18,2.85),(1.29,2.42)))

        def note(x):
            positions = [i for i in range(4) if all(ink(x+d,i/2+h)
                         for d in (-.24,0,.24) for h in (-.2,.2))]
            if len(positions)!=1 or not flagged(x):
                return None
            pos = positions[0]
            if not all(stroke(x+.55,k/10) for k in range(5*pos+3,34,2)):
                return None
            return dict(kind="note",step="EFGA"[pos],octave=4,accidental="none")

        left, right = rest(0), rest(3.2)
        if not (all(left) or all(right) or flagged(0) or flagged(3.2)):
            continue
        # Preserve a single detected group as unread on older profiles or damage.
        handled.add(index)
        original = cell["choices"]
        cell["box"][2] = min(1,(origin+4.8*unit)/width)
        cell.update(choices=[],confidence=0)
        if not enabled or all(left) == all(right):
            continue
        silence = dict(kind="rest")
        if all(right):
            event = note(0)
            if not event or len(original)!=1 or original[0]["kind"]!="note":
                continue
            parts = [original[0],silence]
        else:
            event = note(3.2)
            if not event or original or any(ink(d/10,k/10) for d in range(12,21)
                                             for k in range(-5,27,2) if k%10 in (3,5,7)):
                continue
            parts = [silence,event]
        cell.update(choices=[dict(kind="mixedEighths",notes=parts)],confidence=1)
    return handled
