import fileinput
import math
from collections import defaultdict

def generate_span(span_start, span_end, span_direction, spans):
    span = (span_start, span_end)

    # span_index represents the column or row number that the span applies to
    span_index = span_end[span_direction]
    # store the spans for each direction according to their column or row number
    spans[span_direction][span_index].append(span)

def build_spans(coords):
    span_start = coords[0]
    span_end = coords[1]

    span_direction = 0 if coords[0][0] == coords[1][0] else 1

    spans = {
        0: defaultdict(list),
        1: defaultdict(list)
    }

    for i, coord in enumerate(coords[1:]):
        if span_end[span_direction] == coord[span_direction]:
            span_end = coord
        else:
            generate_span(span_start, span_end, span_direction, spans)

            # get ready to make the next span
            span_start = span_end
            #span_end = coords[(i + 1) % len(coords)] # this is normal and good
            span_end = coord

            span_direction = 0 if span_direction == 1 else 0

    generate_span(span_start, span_end, span_direction, spans)
    # fixup_spans(spans)

    return spans



def solution(coords, spans):
    sizes = []
    for i, (x, y) in enumerate(coords):
        for x2, y2 in coords[i+1:]:
            w = abs(x2 - x) + 1
            h = abs(y2 - y) + 1
            sizes.append((w * h, (x, y), (x2, y2)))
            print((x, y), (x2, y2), w*h)

    sizes.sort(key = lambda a: a[0], reverse=True)

    i = 0
    while True:
        if i >= len(sizes):
            print("wow that did not work")
            break

        size, cornera, cornerb = sizes[i]
        cornerc = (cornerb[0], cornera[1])
        cornerd = (cornera[0], cornerb[1])

        pairs = ((cornera, cornerc), (cornerb, cornerd))

        # check for a row span which contains both corner a and corner c
        assert(cornerc[1] == cornera[1])
        row = cornerc[1]
        good = False
        for span in spans[0][row]:
            print("checking span", span)
            if span[0][0] <= cornera[0] <= span[1][0] and span[0][0] <= cornerb[0] <= span[1][0]:
                good = True
                break

        # if the first one failed, there's no reason to keep going
        if not good:
            i += 1
            continue

        assert(cornerd[0] == cornerb[0])
        column = cornerc[0]
        good = False
        for span in spans[1][row]:
            if span[1][1] <= cornera[1] <= span[1][1] and span[0][1] <= cornerb[0] <= span[1][1]:
                good = True
                break

        if good:
            print()
            print("found!")
            print(size, cornera, cornerb)
            print()
            break

        i += 1


if __name__ == "__main__":
    lines = []
    for line in fileinput.input(encoding="utf-8"):
        if line == "\n":
            break

        x, y = map(int, line.split(","))
        lines.append((x, y))

    spans = build_spans(lines)
    print(spans[0])
    print(spans[1])
    solution(lines, spans)
