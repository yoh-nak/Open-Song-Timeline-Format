"""Bounded eighth rest and single-flag probes for the study engraving."""


from staff import first_head, quarter_rest


def read_mixed(page, layout, cells, enabled, marks):
    pixels = page.split(b"\n",3)[3]
    width, height = layout["width"], layout["height"]
    unit, base = layout["space"], layout["lines"][-1]
    handled = set()
    conflicts = {}
    for index,cell in enumerate(cells):
        origin = layout["beatCenters"][index]

        bar_end = layout["barlines"][index//4+1]
        # Test the printed grid before applying the detected head shift.
        # Where the nominal second slot hits a barline, the study leaves
        # one staff space between the symbol center and the line.
        compact = layout["beatGrid"][index] + 3.2*unit >= bar_end - .15*unit
        second = (bar_end-origin)/unit-1 if compact else 3.2

        def ink(x,y):
            col,row = int(origin+x*unit), int(base-y*unit)
            return 0 <= col < min(width,bar_end) and 0 <= row < height and pixels[row*width+col] < 155

        def stroke(x,y):
            return any(ink(x+d,y) for d in (-.06,0,.06))

        def rest(x,dy):
            dot = all(ink(x-.26+d,2.64+h+dy) for d,h in ((0,.1),(-.11,0),(.11,0),(0,-.1)))
            if not dot:
                return False
            if compact and x > 1:
                # A nearby flag or C5 head can satisfy both positive probes.
                # A rest dot has a clear edge above and below its center.
                if not all(any(not ink(x-.26,2.64+dy+side*h) for h in (.25,.3,.35))
                           for side in (-1,1)):
                    return False
            slash = all(stroke(x+.4-(2.85-y)*.4,y+dy) for y in (2.72,2.4,1.72,1.43,1.17))
            return slash

        def rest_hits(x):
            # Keep separate clusters distinct even if they imply the same duration.
            return [(i,j) for i in range(-6,7) for j in range(-10,11)
                    if rest(x+i/10,j/10)]

        def flagged(x,down=False):
            # A single horizontal scale must explain the whole curve.
            stem = x-.55 if down else x+.55
            return any(all(stroke(stem+dx*scale,4-y if down else y)
                           for dx,y in ((.32,3.16),(.63,2.85),(.74,2.42)))
                       for scale in (.8,1,1.2))

        def note(x):
            positions = [i for i in range(9) if all(ink(x+d,i/2+h)
                         for d in (-.24,0,.24) for h in (-.2,.2))]
            if len(positions)!=1:
                return None
            pos = positions[0]
            down = pos > 4
            if pos == 4 or not flagged(x,down) or flagged(x,not down):
                return None
            sign = -1 if down else 1
            start = 5*(8-pos if down else pos)+3
            if not all(stroke(x+sign*.55,4-k/10 if down else k/10) for k in range(start,34,2)):
                return None
            return dict(kind="note",step="EFGABCDEF"[pos],octave=4+(pos+2)//7,accidental="none")

        # The preceding wide flag can graze the left edge of a quarter rest
        # probe. Retry only a centered rest, keeping competing heads unresolved.
        if enabled and index and not cell["choices"] and index-1 in handled:
            previous = cells[index-1]["choices"]
            if (previous and previous[0]["notes"][1]["kind"] == "note"
                    and first_head(ink) is None
                    and quarter_rest(lambda x,y: x > -1.45 and ink(x,y)) == 0):
                cell.update(choices=[dict(kind="rest")], confidence=1)

        # Fit the last beat's second head before testing its flag. A barline
        # or a detached flag alone cannot establish the horizontal offset.
        head = first_head(lambda x,y: ink(second+x,y)) if compact else None
        located = head is not None and head[1] is not None and abs(head[0]) <= .3
        if located:
            second += head[0]

        # The hook of an independently verified quarter rest can resemble a
        # shifted eighth rest. Require a neighboring flag before overriding it.
        if cell["choices"] == [dict(kind="rest")] and not (
                flagged(second) or flagged(second,True)):
            continue
        left, right = rest_hits(0), rest_hits(second)
        # A nearby beamed head can resemble a downward flag. Without a rest,
        # require its attached stem and head before claiming the beat.
        if not (left or right or any(flagged(x) or (flagged(x,True) and note(x))
                                     for x in (0,second))):
            continue
        # Preserve a single detected group as unread on older profiles or damage.
        handled.add(index)
        original = cell["choices"]
        cell["box"][2] = min(bar_end,origin+4.8*unit)/width
        cell.update(choices=[],confidence=0)
        hits = left or right
        if not enabled or not hits or (left and right):
            continue
        # Neighboring samples can lie inside the same printed dot. Separate
        # the two marks only when their span exceeds a single matching band.
        heights = [j for _,j in hits]
        low, high = min(heights), max(heights)
        x = 0 if right else second
        if (high-low > 3 or hits[-1][0]-hits[0][0] > 2
                or (flagged(x) and flagged(x,True))):
            conflicts.setdefault(f"m{index//4+1}.voice", []).append(cell["box"])
            continue
        # Outer offsets are evidence of extra ink, never accepted on their own.
        if abs(low+high) > 11:
            continue
        silence = dict(kind="rest")
        if right:
            event = note(0)
            if not event or len(original)!=1 or original[0]["kind"]!="note":
                continue
            parts = [original[0],silence]
        else:
            if compact and not located:
                continue
            event = note(second)
            # Keep the gap clear without sampling the relocated stem.
            gap = range(10, round(second*10)-7) if compact else range(12,21)
            if not event or original or any(ink(d/10,k/10) for d in gap
                                             for k in range(-5,27,2) if k%10 in (3,5,7)):
                continue
            parts = [silence,event]
        cell.update(choices=[dict(kind="mixedEighths",notes=parts)],confidence=1)
    for key, boxes in conflicts.items():
        # Retain the unresolved voice decision, localize its supporting evidence.
        marks[key]["box"] = [op(values) for op,values in zip((min,min,max,max),zip(*boxes))]
    return handled
