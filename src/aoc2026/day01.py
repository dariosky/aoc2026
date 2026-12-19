# https://adventofcode.com/2026/day/1
from collections import Counter
from functools import reduce
from operator import itemgetter

from aoc2026.common import read_ints

if __name__ == "__main__":
    c = Counter(read_ints("day01_input1.txt"))

    def mul(x, y):
        return x * y

    common_mul = reduce(mul, [common_id for common_id, freq in c.most_common(3)], 1)
    print("common mul", common_mul)
    sorted_freq = sorted(
        c.items(), key=itemgetter(1), reverse=True
    )  # from the most common
    uncommon_mul = reduce(mul, [common_id for common_id, freq in sorted_freq[-3:]], 1)
    print("uncommon mul", uncommon_mul)
