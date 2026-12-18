import base_solution


class Solution(base_solution.BaseSolution):

    year = -1
    day = -1

    @base_solution.check(None, None)
    def part_a(self, text: str) -> int:
        return 0


if __name__ == '__main__':
    Solution(use_test_input=True).run()
