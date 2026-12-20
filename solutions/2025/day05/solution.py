"""Advent of Code 2025, Day 5
https://adventofcode.com/2025/day/5"""

import base_solution


class Solution(base_solution.BaseSolution):

    year = 2025
    day = 5

    @base_solution.check(3, 679)
    def part_a(self, text: str) -> int:

        intervals: set[tuple[int, int]] = set()
        numbers: set[int] = set()

        s_interval, s_numbers = text.split('\n\n')

        for line in s_interval.split('\n'):
            a, b = line.split('-', 1)
            intervals.add((int(a), int(b)))

        for line in s_numbers.split('\n')[:-1]:
            numbers.add(int(line))

        total = 0
        for number in numbers:
            if any(a <= number <= b for a, b in intervals):
                total += 1
        return total

    @base_solution.check(14, 358155203664116)
    def part_b(self, text: str) -> int:

        intervals: list[tuple[int, int]] = []

        s_interval, _ = text.split('\n\n')

        for line in s_interval.split('\n'):
            a, b = line.split('-', 1)
            intervals.append((int(a), int(b)))

        intervals.sort(key=lambda interval: interval[0])

        total = 0
        last = -1
        for a, b in intervals:
            if last >= b:
                continue
            if last >= a:
                a = last + 1
            total += b - a + 1
            last = b
        return total


if __name__ == '__main__':
    Solution(True).run()
    Solution(False).run()
