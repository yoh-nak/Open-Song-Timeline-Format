"""Recognize isolated half and whole rests on the two-bar study grid."""


def read_long_rests(page, layout, cells):
    width, height = layout["width"], layout["height"]
    pixels = page.split(b"\n",3)[3]
    unit = layout["space"]
    base = layout["lines"][-1]
    middle, end = layout["barlines"][1:]
    beat = (end-middle)*64/264

    def ink(x,y):
        col, row = int(x), int(base-y*unit)
        return 0 <= col < width and 0 <= row < height and pixels[row*width+col] < 155

    for bar in range(2):
        for start,count in ((0,4),(0,2),(2,2)):
            first = bar*4+start
            group = cells[first:first+count]
            if any(cell["choices"] for cell in group):
                continue
            x = middle + (first-4+count/2)*beat
            # Half rests stand on line 3. Whole rests hang from line 4.
            y = 2.25 if count==2 else 2.75
            if not all(ink(x+dx*unit,y+dy) for dx in (-.58,-.3,0,.3,.58)
                       for dy in (-.10,0,.10)):
                continue
            # A valid isolated rectangle needs clear space on its free side.
            if any(ink(x+dx*unit,5-y) for dx in (-.5,0,.5)):
                continue
            # Reject additional symbols, including unrecognized note fragments.
            radius = int((beat*count/2-.45*unit)/unit*10)
            if any(ink(x+j*unit/10,k/10) for k in range(-8,50,2)
                   if k%10 != 0 for j in range(-radius,radius+1)
                   if abs(j)>8 or abs(k/10-y)>.31):
                continue
            box = [(x-.8*unit)/width,(base-(y+.34)*unit)/height,
                   (x+.8*unit)/width,(base-(y-.34)*unit)/height]
            for cell in group:
                event = dict(kind="longRest",value="half" if count==2 else "whole",startBeat=start+1)
                cell.update(box=box.copy(),confidence=1,choices=[event])
