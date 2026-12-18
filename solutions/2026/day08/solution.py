"""Advent of Code 2026, Day 8
https://adventofcode.com/2026/day/8"""

import math

import base_solution
from base_solution import RESULT


def pass_password(previous: str, i: int) -> str:
    sub = previous[i-1:2*i-1]
    return previous + sub[::-1]

def find_letter(seed: str, i: int) -> str:
    if i <= len(seed):
        return seed[i-1]
    # length after n steps is
    # len(seed) + n*(n+1)/2
    # l + n(n+1)/2 = i
    # n^2 + n + 2l - 2i = 0
    # n = -1/2 + sqrt(1/4 - (2l-2i))
    #   = -1/2 + sqrt(1/4-2l+2i)
    n = math.ceil(-1/2 + math.sqrt(1/4 - 2*len(seed) + 2*i)) - 1
    # The letter in question was copied in the n+1-st step

    prev_length = len(seed) + (n*(n+1))//2
    # 123456...n(n+1)...(2n-1)(2n)(2n+1)(2n+2)..(prev_length) | (2n+1)(2n)(2n+1) ... (n+1)
    #             ^  ^^^ ^     ^     ^

    return find_letter(seed, 2*n+2 - (i - prev_length))

# abcde                         (5)
# ^
# abcdea                        (6)
#  ^^
# abcdeacb                      (8)
#   ^^^
# abcdeacbedc                   (11)
#    ^^^^
# abcdeacbedccaed               (15)
#     ^^^^^
# abcdeacbedccaedebcae          (20)
#      ^^^^^^
# abcdeacbedccaedebcaecdebca    (26)


class Solution(base_solution.BaseSolution):

    year = 2026
    day = 8

    @base_solution.check('dceacbed', 'pwdqrbdgkpbqrgkp')
    def part_a(self, text: str) -> str:
        password, start, length = [line.split(': ')[1] for line in text.split('\n')]
        start = int(start)
        length = int(length)
        i = 1
        while len(password) < start + length:
            password = pass_password(password, i)
            i += 1
        return password[start-1:start-1+length]

    @base_solution.check('edebcaac', 'pwrgkbpwdqrggdbp')
    def part_b(self, text: str) -> str:

        password, start, length = [line.split(': ')[1] for line in text.split('\n')]
        start = int(start) + 100_000_000_000_000
        length = int(length)
        return ''.join([find_letter(password, i) for i in range(start, start+length)])


if __name__ == '__main__':
    Solution(True).run()
    Solution(False).run()
