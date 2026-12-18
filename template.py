import base_solution


RESULT = None


class Solution(base_solution.BaseSolution):

    year = -1
    day = -1

    @base_solution.check(None, None)
    def solve(self, text: str) -> tuple[RESULT, RESULT]:
        return None, None


if __name__ == '__main__':
    Solution(use_test_input=True).run()
