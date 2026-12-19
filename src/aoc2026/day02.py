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


if __name__ == "__main__":
    assert ending_distance("obbvb", field()) == 16
    assert ending_distance("roygbv", field()) == 11
    assert ending_distance("vbgyor", field()) == 30
    assert ending_distance("vvvvvv", field()) == 35
    print(ending_distance(read_chars("day02_input1.txt"), field()))
