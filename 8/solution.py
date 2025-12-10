import fileinput
import math
from collections import defaultdict

def solution(coords):
    distances = defaultdict(dict)
    by_distance = dict()
    for i, coorda in enumerate(coords[:-1]):
        xa, ya, za = coorda
        for j, coordb in enumerate(coords[i + 1:]):
            xb, yb, zb = coordb
            dist = (xa - xb)**2 + (ya-yb)**2 + (za-zb)**2
            distances[coorda][coordb] = dist
            distances[coordb][coorda] = dist

            by_distance[dist] = (coorda, coordb)

    sorted_distances = sorted(by_distance.keys())

    lookup = dict()
    circuits = set()
    for coord in coords:
        circuit = frozenset([coord])
        lookup[coord] = circuit
        circuits.add(circuit)

    connected = 0
    i = 0
    while len(circuits) > 1:
        dist = sorted_distances[i]
        coorda, coordb = by_distance[dist]
        seta = lookup[coorda]
        setb = lookup[coordb]

        if seta != setb:
            print(coorda, coordb)
            #print()
            #print(coorda, seta)
            #print(coordb, setb)
            #print(coorda, lookup[coorda])
            #print(coordb, lookup[coordb])
            #print(lookup)
            #print(circuits)
            #print()

            circuits.remove(seta)
            circuits.remove(setb)

            newset = seta.union(setb)
            circuits.add(newset)

            for coord in seta:
                lookup[coord] = newset

            for coord in setb:
                lookup[coord] = newset

            connected += 1

        i += 1

    #print(len(circuits))
    #sizes = [len(circuit) for circuit in circuits]
    #sizes.sort()
    #print(sizes)
    #print(math.prod(sizes[ -3:]))
    #for circuit in circuits:
        #print(len(circuit), circuit)


if __name__ == "__main__":
    lines = []
    for line in fileinput.input(encoding="utf-8"):
        if line == "\n":
            break
        
        x, y, z = map(int, line.split(","))
        lines.append((x, y, z))
    
    solution(lines)
