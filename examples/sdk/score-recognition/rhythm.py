"""Study-only straight beam and second eighth-note probes."""


def read_pairs(page, layout, cells, marks, pairs):
    w, h = layout["width"], layout["height"]
    _, middle, end = layout["barlines"]
    unit = layout["space"]
    base = layout["lines"][-1]
    pixels = page.split(b"\n", 3)[3]
    for i, cell in enumerate(cells):
        x = middle + (i-3.5)*(end-middle)*64/264

        def dark(dx, dy):
            col, row = int(x+dx*unit), int(base-dy*unit)
            return 0 <= col < w and 0 <= row < h and pixels[row*w+col] < 155

        def stem(dx, bottom, top):
            return all(any(dark(dx+offset, y/10) for offset in (-.05,0,.05))
                       for y in range(int(bottom*10)+3,round(top*10),2))

        def trace(left, right, shift=0):
            # Sample across the entire span, perpendicular thickness excludes staff rules.
            return sum(all(dark(dx,left+(right-left)*(dx-.55)/3.2+shift+dy)
                           for dy in (-.10,0,.10))
                       for dx in (j/20 for j in range(13,74)))

        heads = [s for s in range(5) if all(dark(3.2+dx,s/2+dy)
                 for dx in (-.27,0,.27) for dy in (-.19,.19))]
        # Endpoint heights in staff spaces. Require a visible second head
        # or a substantial line before changing the original beat.
        fits = [(trace(l,r),l,r) for l in (3.55,3.8,4.05,4.3)
                for r in (3.55,3.8,4.05,4.3) if abs(l-r) <= .75]
        upper, left_y, right_y = max(fits)
        if not heads and upper < 10:
            continue
        # Never leave just the first quarter hypothesis when a group is suspect.
        key = f"m{i//4+1}.beam"
        beam = marks[key]
        box = cell["box"].copy()
        box[2] = min(1,(x+4*unit)/w)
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
        if upper < 60 or len(heads) != 1 or len(original) != 1 or original[0]["kind"] != "note":
            continue
        first = original[0]
        if first["octave"] != 4 or first["step"] not in "EFGAB":
            continue
        if not stem(.55,"EFGAB".index(first["step"])/2,left_y) or not stem(3.75,heads[0]/2,right_y):
            continue
        # A sign between stems cannot safely be interpreted as an unmarked note.
        if any(dark(dx/10,dy/10) for dx in range(11,24) for dy in range(-7,31)
               if dy%10 in (3,5,7)):
            continue
        beam.update(choices=[f"pair-b{i%4+1}"],confidence=1)
        if pairs:
            second = dict(kind="note",step="EFGAB"[heads[0]],octave=4,accidental="none")
            cell.update(choices=[dict(kind="eighthPair",notes=[first,second])],confidence=1)
