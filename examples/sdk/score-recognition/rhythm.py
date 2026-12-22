"""Study-only straight beam and second eighth-note probes."""


def read_pairs(page, layout, cells, marks, pairs, handled=()):
    w, h = layout["width"], layout["height"]
    unit = layout["space"]
    base = layout["lines"][-1]
    pixels = page.split(b"\n", 3)[3]
    for i, cell in enumerate(cells):
        if i in handled:
            continue
        x = layout["beatCenters"][i]

        def ink(dx, dy):
            col, row = int(x+dx*unit), int(base-dy*unit)
            return 0 <= col < w and 0 <= row < h and pixels[row*w+col] < 155

        # Reflect heights about the middle staff line for downward stems.
        # The noteheads stay at the same x. Their stems switch sides.
        def dark(dx, dy):
            return ink(dx, 4-dy if down else dy)

        def stem(dx, bottom, top):
            return all(any(dark(dx+offset-side, y/10) for offset in (-.1,-.05,0,.05,.1))
                       for y in range(int(bottom*10)+3,round(top*10),2))

        def trace(left, right, shift=0):
            # Sample across the entire span, perpendicular thickness excludes staff rules.
            return sum(all(dark(dx-side,left+(right-left)*(dx-.55)/span+shift+dy)
                           for dy in (-.10,0,.10))
                       for dx in (.65+j*(span-.2)/60 for j in range(61)))

        # Locate the second head independently of the stem direction.
        # Use both sides of each staff rule, never the rule itself.
        centers = {}
        for step in range(9):
            hits = [j for j in range(21,44) if all(ink(j/10+dx,step/2+dy)
                    for dx in (-.27,0,.27) for dy in (-.19,.19))]
            if hits:
                centers[step] = (hits[0]+hits[-1])/20
        all_heads = list(centers)
        span = centers[all_heads[0]] if len(all_heads) == 1 else 3.2
        first_note = cell["choices"][0] if len(cell["choices"]) == 1 else {}
        first_step = None
        if first_note.get("kind") == "note":
            first_step = (first_note["octave"]-4)*7+"CDEFGAB".index(first_note["step"])-2
        fits = []
        heights = (3.3,3.55,3.8,4.05,4.3,4.55) if all_heads else (3.55,3.8,4.05,4.3)
        for down in (False,True):
            side = 1.1 if down else 0
            fits.append(max((trace(l,r),l,r,down) for l in heights for r in heights if abs(l-r) <= .76))
        upper, left_y, right_y, down = max(fits)
        side = 1.1 if down else 0
        heads = [8-step if down else step for step in all_heads]
        if not heads and upper < 28:
            continue
        # Never leave just the first quarter hypothesis when a group is suspect.
        key = f"m{i//4+1}.beam"
        beam = marks[key]
        box = cell["box"].copy()
        box[2] = min(1,(x+(span+.8)*unit)/w)
        cell["box"] = box
        original = cell["choices"]
        cell.update(choices=[], confidence=0)
        if beam.get("confidence",0) or beam["choices"]:
            beam.update(choices=["multiple"],confidence=1)
            continue
        beam.update(box=box.copy(),choices=["broken"],confidence=.5)
        if any(trace(left_y,right_y,-gap) >= 12 for gap in (.8,.9,1.0)):
            beam.update(choices=["double"],confidence=1)
            continue
        if not 2.5 <= span <= 3.9 or upper < 60 or len(heads) != 1 or len(original) != 1 or original[0]["kind"] != "note":
            continue
        first = original[0]
        first_height = 8-first_step if down else first_step
        if not 0 <= first_height <= 4 or not 0 <= heads[0] <= 4:
            continue
        if min(fit[0] for fit in fits) >= 28:
            continue
        if not stem(.55,first_height/2,left_y) or not stem(span+.55,heads[0]/2,right_y):
            continue
        # A sign between stems cannot safely be interpreted as an unmarked note.
        if any(dark(dx/10,dy/10) for dx in range(9,round(span*10)-8) for dy in range(-7,31)
               if dy%10 in (3,5,7)):
            continue
        beam.update(choices=[f"pair-b{i%4+1}"],confidence=1)
        if pairs:
            position = all_heads[0]+2
            second = dict(kind="note",step="CDEFGAB"[position%7],
                          octave=4+position//7,accidental="none")
            cell.update(choices=[dict(kind="eighthPair",notes=[first,second])],confidence=1)
