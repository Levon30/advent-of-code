"""Advent of Code 2025, Day 2
https://adventofcode.com/2025/day/2"""

import base_solution

import bisect

def find_invalid(a: str, b: str):
    invalids = set()

    sep = len(a) // 2
    start = int(a[:sep])
    stop = int(b[:sep])

    for num in range(start, stop + 1):
        candidate = int(str(num) * 2)

        if int(a) <= candidate <= int(b):
            invalids.add(candidate)
    return invalids


class Ranges:
    def __init__(self):
        self.lower: list[int] = []
        self.higher: list[int] = []

    def add_range(self, a: int, b: int) -> None:
        k = bisect.bisect_right(self.lower, a)
        self.lower.insert(k, a)
        self.higher.insert(k, b)

    def __contains__(self, item) -> bool:
        k = bisect.bisect_right(self.lower, item)
        if k == 0:
            return False
        return item <= self.higher[k-1]


class Solution(base_solution.BaseSolution):

    year = 2025
    day = 2

    @base_solution.check(1227775554, 23701357374)
    def part_a(self, text: str) -> int:
        total = 0
        for line in text.split(','):
            a, b = line.split('-')
            if len(a) < len(b):
                if len(a) % 2 == 1:
                    a = '1' + len(a) * '0'
                else:
                    b = '9' * len(a)

            assert len(a) == len(b)
            if len(a) % 2 == 1:
                continue

            total += sum(find_invalid(a, b))
        return total

    @base_solution.check(4174379265, 34284458938)
    def part_b(self, text: str) -> int:
        ranges = Ranges()
        for line in text.split(','):
            a, b = line.split('-')
            ranges.add_range(int(a), int(b))

        digits = len(str(ranges.higher[-1]))
        total = 0
        invalids = set()
        for i in range(1, 10**(digits//2)):
            segment = str(i)
            segment_len = len(segment)
            for k in range(2, digits//segment_len + 1):
                num = segment * k
                inum = int(num)
                if inum in invalids:
                    continue
                if inum in ranges:
                    total += inum
                    invalids.add(inum)

        return total


if __name__ == '__main__':
    Solution(True).run()
    Solution(False).run()
