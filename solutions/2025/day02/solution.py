"""Advent of Code 2025, Day 2
https://adventofcode.com/2025/day/2"""

import base_solution


def find_invalid_a(a: str, b: str):
    invalids = set()

    sep = len(a) // 2
    start = int(a[:sep])
    stop = int(b[:sep])

    for num in range(start, stop + 1):
        candidate = int(str(num) * 2)

        if int(a) <= candidate <= int(b):
            invalids.add(candidate)
    return invalids


def is_invalid_b(num: str):
    length = len(num)
    last = num[-1]
    for i, char in enumerate(num[:length//2]):
        if char != last:
            continue
        if length % (i+1):
            continue
        repeat = num[:i+1]
        if num == repeat * (length // (i+1)):
            return True
    return False


def find_invalid_b(a: int, b: int):
    return [num for num in range(a, b+1) if is_invalid_b(str(num))]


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

            total += sum(find_invalid_a(a, b))
        return total

    @base_solution.check(4174379265, 34284458938)
    def part_b(self, text: str) -> int:
        total = 0
        for line in text.split(','):
            a, b = line.split('-')
            inv = find_invalid_b(int(a), int(b))
            # print(inv)
            total += sum(inv)
        return total


if __name__ == '__main__':
    Solution(True).run()
    Solution(False).run()
