"""Synthetic geometry checks independent of PDF libraries and the OSTF SDK."""
from layout import locate


def page(space, margin, measures, missing=None):
    width = 24*space*measures + 2*margin + 1
    height = 10*space
    buf = bytearray([255]) * (width * height)
    for i in range(5):
        if i != missing:
            offset = (3+i)*space*width + margin
            buf[offset:offset+width-2*margin] = bytes(width-2*margin)
    for i in range(measures+1):
        for y in range(3*space, 7*space+1):
            buf[y*width+margin+24*space*i] = 0
    return f"P5\n{width} {height}\n255\n".encode() + buf


for size, offset, count in [(8, 20, 1), (13, 7, 3), (24, 55, 2)]:
    result = locate(page(size, offset, count), count)
    assert result["lines"] == [(3+i)*size+.5 for i in range(5)]
    assert result["barlines"] == [offset+24*size*i+.5 for i in range(count+1)]
for data, count in [(page(10, 5, 2), 1), (page(12, 4, 1, 2), 1),
                    (page(10, 5, 1)[:-1], 1), (b"", 1), (b"", True)]:
    try:
        locate(data, count)
    except ValueError:
        continue
    raise AssertionError("invalid layout accepted")
print("3 layouts and 5 rejection cases passed")
