from collections import Counter
from operator import itemgetter

from aoc2026.common import read_chars


def field():
    while True:
        yield from "roygbv"  # an infinite field of red-orange-yellow-green-blue-violet


def ending_distance(path, field):
    def gnam():
        nonlocal position
        position += 1
        return next(field)

    position = 0
    gnam()  # throw the first red
    for c in path:
        print(f"looking for {c}")
        n = gnam()
        if c == n:
            print(f"we are at {n} already: {position}")
            continue
        else:
            print(f"skipping {n}")
            while (n := gnam()) != c:
                print(f"skipping {n}")
        print(f"Position: {position}")
    return position - 1


def rearranged_optimal_distance(path):
    # apparently we won't need the field, and we always start at red - so we simplify it
    program = Counter(path)
    pattern = "roygbv"

    def scores(start: str):
        r = {}
        skew = pattern.find(start)
        new_pattern = (pattern[skew:] + pattern)[: len(pattern)]
        for position, c in enumerate(new_pattern):
            score = len(pattern) if position == 0 else position
            r[c] = score
        return sorted(
            [(c, score) for c, score in r.items()], key=itemgetter(1), reverse=True
        )

    n = "r"
    position = 1
    while program.total():
        for c, score in scores(n):
            if program[c] > 0:
                position += score
                program[c] -= 1
                n = c
                break
    return position - 1


if __name__ == "__main__":
    assert ending_distance("obbvb", field()) == 16
    assert ending_distance("roygbv", field()) == 11
    assert ending_distance("vbgyor", field()) == 30
    assert ending_distance("vvvvvv", field()) == 35
    print(ending_distance(read_chars("day02_input1.txt"), field()))
    
    assert (rearranged_optimal_distance("rybryb")) == 32
    assert (rearranged_optimal_distance("vrvbvg")) == 33
    assert (rearranged_optimal_distance("groovyyoyo")) == 55
    assert (rearranged_optimal_distance("roygbvroygbvroygbv")) == 103
    print(rearranged_optimal_distance(read_chars("day02_input1.txt")))
