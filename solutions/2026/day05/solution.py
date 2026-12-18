"""Advent of Code 2026, Day 5
https://adventofcode.com/2026/day/5"""

import base_solution


def press(button: str, number: int) -> int:
    if button[0] == '*' or button[0] == '/':
        num = int(button[1:])
        if button[0] == '*':
            return number * num
        return number // num
    if button == 'bksp':
        return number // 10
    if button == 'oct':
        octal = oct(number)[2:]
        return int(octal)
    if '->' in button:
        a, b = button[0], button[-1]
        repl = str(number).replace(a, b)
        return int(repl)
    app = int(button)
    return 10*number + app

def press_b(button: str, number: int) -> int:
    out = press(button, number)
    if out >= 10000:
        return number
    return out

def parse_buttons(text: str) -> list[str]:
    return [button[1:-1] for button in text.split(' ')]


class Solution(base_solution.BaseSolution):

    year = 2026
    day = 5

    @base_solution.check(4268, 24710)
    def part_a(self, text: str) -> int:
        buttons = parse_buttons(text)
        numbers = set()
        for a in buttons:
            x = press(a, 0)
            for b in buttons:
                y = press(b, x)
                for c in buttons:
                    numbers.add(press(c, y))
        return sum(numbers)

    @base_solution.check(35332647, 41211994)
    def part_b(self, text: str) -> int:
        buttons = parse_buttons(text)
        numbers = {0}
        new_numbers = {0}
        while new_numbers:
            these = new_numbers.copy()
            new_numbers = set()
            for i in these:
                for button in buttons:
                    out = press_b(button, i)
                    # print(f'{i} [{button}] {out}')
                    if out not in numbers:
                        numbers.add(out)
                        new_numbers.add(out)

        return sum(numbers)


if __name__ == '__main__':
    Solution(True).run()
    Solution(False).run()
