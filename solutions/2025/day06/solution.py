"""Advent of Code 2025, Day 6
https://adventofcode.com/2025/day/6"""

import base_solution


def parse_a(text: str) -> tuple[list[tuple[int, ...]], list[str]]:
    lines = []
    text_lines = text.split('\n')
    for line in text_lines[:-1]:
        nums = [int(num) for num in line.split()]
        lines.append(nums)
    return list(zip(*lines)), text_lines[-1].split()


def parse_b(text: str) -> list[tuple[int, ...]]:
    lines = [list(line) for line in text.split('\n')[:-1]]
    lines = list(zip(*lines))
    nums = (''.join(line) for line in lines)
    nums = (num.strip() for num in nums)
    nums = (int(num) if num else None for num in nums)

    problems = []
    this = []
    for num in nums:
        if num is None:
            problems.append(tuple(this))
            this = []
            continue
        this.append(num)
    if this:
        problems.append(tuple(this))
    return problems


def calculate(problems: list[tuple[int, ...]], ops: list[str]) -> int:
    total = 0
    for nums, op in zip(problems, ops, strict=True):
        if op == '+':
            total += sum(nums)
            continue
        assert op == '*'
        prod = 1
        for num in nums:
            prod *= num
        total += prod

    return total


class Solution(base_solution.BaseSolution):

    year = 2025
    day = 6

    @base_solution.check((4277556, 3263827), (4580995422905, 10875057285868))
    def solve(self, text: str) -> tuple[int, int]:
        problems_a, ops = parse_a(text)
        problems_b = parse_b(text)
        return (
            calculate(problems_a, ops),
            calculate(problems_b, ops)
        )



if __name__ == '__main__':
    Solution(True).run()
    Solution(False).run()
