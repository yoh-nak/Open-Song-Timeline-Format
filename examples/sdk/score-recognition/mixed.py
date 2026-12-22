"""Bounded eighth rest and single-flag probes for the study engraving."""


from staff import first_head, quarter_rest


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
            return dot and slash

        def rest_hits(x):
            # Keep separate clusters distinct even if they imply the same duration.
            return [i for i in range(-6,7) if rest(x+i/10)]

        def flagged(x):
            # A single horizontal scale must explain the whole curve.
            return any(all(stroke(x+.55+dx*scale,y)
                           for dx,y in ((.32,3.16),(.63,2.85),(.74,2.42)))
                       for scale in (.8,1,1.2))

        def note(x):
            positions = [i for i in range(4) if all(ink(x+d,i/2+h)
                         for d in (-.24,0,.24) for h in (-.2,.2))]
            if len(positions)!=1 or not flagged(x):
                return None
            pos = positions[0]
            if not all(stroke(x+.55,k/10) for k in range(5*pos+3,34,2)):
                return None
            return dict(kind="note",step="EFGA"[pos],octave=4,accidental="none")

        # The preceding wide flag can graze the left edge of a quarter rest
        # probe. Retry only a centered rest, keeping competing heads unresolved.
        if enabled and index and not cell["choices"] and index-1 in handled:
            previous = cells[index-1]["choices"]
            if (previous and previous[0]["notes"][1]["kind"] == "note"
                    and first_head(ink) is None
                    and quarter_rest(lambda x,y: x > -1.45 and ink(x,y)) == 0):
                cell.update(choices=[dict(kind="rest")], confidence=1)

        left, right = rest_hits(0), rest_hits(3.2)
        if not (left or right or flagged(0) or flagged(3.2)):
            continue
        # Preserve a single detected group as unread on older profiles or damage.
        handled.add(index)
        original = cell["choices"]
        cell["box"][2] = min(1,(origin+4.8*unit)/width)
        cell.update(choices=[],confidence=0)
        hits = left or right
        if not enabled or not hits or (left and right) or hits[-1]-hits[0] > 2:
            continue
        silence = dict(kind="rest")
        if right:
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
