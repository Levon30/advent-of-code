"""Advent of Code 2025, Day 1
https://adventofcode.com/2025/day/1"""

import base_solution


class Dial:
    def __init__(self):
        self.value = 50
        self.password = 0

    def read_a(self, text):
        direction, num = text[0], text[1:]
        num = int(num)
        if direction == 'L':
            num = -num

        self.value = (self.value + num) % 100
        if self.value == 0:
            self.password += 1

    def read_b(self, text):

        direction, num = text[0], text[1:]
        num = int(num)

        hun, num = divmod(num, 100)
        self.password += hun

        if num == 0:
            return

        if direction == 'L':
            if 0 < self.value <= num:
                self.password += 1
            self.value = self.value - num
            if self.value < 0:
                self.value += 100
        else:
            self.value += num
            if self.value >= 100:
                self.value -= 100
                self.password += 1
        assert 0 <= self.value < 100


class Solution(base_solution.BaseSolution):

    year = 2025
    day = 1

    @base_solution.check((3, 6), (1152, 6671))
    def solve(self, text: str) -> tuple[int, int]:
        dial_a = Dial()
        dial_b = Dial()
        for line in text.split('\n'):
            dial_a.read_a(line)
            dial_b.read_b(line)
        return dial_a.password, dial_b.password


if __name__ == '__main__':
    Solution(True).run()
    Solution(False).run()
