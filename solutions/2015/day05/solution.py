"""Advent of Code 2015, Day 5
https://adventofcode.com/2015/day/5"""
import itertools

import base_solution


def is_nice_a(word: str) -> bool:
    if sum(word.count(v) for v in 'aeiou') < 3:
        return False
    if any(substr in word for substr in {'ab', 'cd', 'pq', 'xy'}):
        return False
    prev = word[0]
    for c in word[1:]:
        if c == prev:
            return True
        prev = c
    return False


def is_nice_b(word: str) -> bool:
    for i, (x, y) in enumerate(itertools.pairwise(word)):
        if x + y in word[2+i:]:
            break
    else:
        return False

    for i, char in enumerate(word[:-2]):
        if word[i+2] == char:
            return True
    return False


class Solution(base_solution.BaseSolution):

    year = 2015
    day = 5

    @base_solution.check((2, 2), (236, 51))
    def solve(self, text: str) -> tuple[int, int]:
        words = text.split('\n')
        return (
            sum(1 for word in words if is_nice_a(word)),
            sum(1 for word in words if is_nice_b(word)),
        )


if __name__ == '__main__':
    Solution(True).run()
    Solution(False).run()
