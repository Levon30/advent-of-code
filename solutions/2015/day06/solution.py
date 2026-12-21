"""Advent of Code 2015, Day 6
https://adventofcode.com/2015/day/6"""

from __future__ import annotations

from PIL import Image, ImageDraw

import base_solution


class IntervalTree:
    def __init__(self, num: int, bit: int):
        self.num = num
        self.bit = bit

        self.rectangles: set[Rectangle] = set()
        self.left: IntervalTree | None = None
        self.right: IntervalTree | None = None

    @classmethod
    def height(cls, num: int) -> IntervalTree:
        return cls(1<<num, num-1)

    def _make_left(self) -> None:
        if self.num == 1:
            self.left = IntervalTree(0, 0)
            return
        shift = 1 << self.bit
        self.left = IntervalTree(self.num-shift, self.bit-1)

    def _make_right(self) -> None:
        shift = 1 << self.bit
        self.right = IntervalTree(self.num+shift, self.bit-1)

    def append_rectangle(self, rectangle: Rectangle) -> None:
        if self.num < rectangle.x0:
            if not self.right:
                self._make_right()
            self.right.append_rectangle(rectangle)
            return

        if self.num > rectangle.x1:
            if not self.left:
                self._make_left()
            self.left.append_rectangle(rectangle)
            return

        self.rectangles.add(rectangle)

    def add_rectangle(self, rectangle: Rectangle) -> None:
        nodes = [self.left, self.right]
        if self.num < rectangle.x0:
            nodes.remove(self.left)
        elif self.num > rectangle.x1:
            nodes.remove(self.right)

        for node in nodes:
            if node is None:
                continue
            node.add_rectangle(rectangle)

        new = set()
        for other in self.rectangles.copy():
            intersection = other.intersect(rectangle)
            if intersection is None:
                continue
            self.rectangles.remove(other)
            new.add(intersection)
            for strip in other.difference(intersection):
                new.add(strip)

        for rectangle in new:
            self.append_rectangle(rectangle)

    def get_rectangles(self) -> set[Rectangle]:
        rect = self.rectangles
        if self.left is not None:
            rect = rect.union(self.left.get_rectangles())
        if self.right is not None:
            rect = rect.union(self.right.get_rectangles())
        return rect

    def __repr__(self):
        return f'IntervalTree({self.num}, left={self.left}, right={self.right})'

    def __str__(self):
        text = ''
        if self.left:
            text += '\t' + str(self.left).replace('\n', '\n\t') + '\n'
        rects = ', '.join(str(rect) for rect in self.rectangles)
        text += f'{self.num} [{rects}]'
        if self.right:
            text += '\n\t' + str(self.right).replace('\n', '\n\t')
        return text

    def draw(self) -> Image.Image:

        import matplotlib.cm as cm

        image = Image.new('RGB', (1000, 1000), 'white')
        draw = ImageDraw.Draw(image)

        for rectangle in self.get_rectangles():
            val = rectangle.value[1]/50

            draw.rectangle(
                (rectangle.x0, rectangle.y0, rectangle.x1, rectangle.y1),
                fill=tuple(int(c * 255) for c in cm.viridis(val)[:3]))

        return image


class Rectangle:
    def __init__(self, x0: int, y0: int, x1: int, y1: int, value: tuple[int, int] | None = None):
        self.x0 = x0
        self.y0 = y0
        self.x1 = x1
        self.y1 = y1
        self.instruction = 0

        if value is not None:
            self.value = value
        else:
            self.value = 0, 0

    @classmethod
    def from_line(cls, line: str):
        words = line.split(' ')
        x0, y0 = words[-3].split(',')
        x1, y1 = words[-1].split(',')
        obj = cls(int(x0), int(y0), int(x1), int(y1))
        if words[0] != 'toggle':
            obj.instruction = 1 if words[1] == 'on' else 2

        return obj

    def intersect(self, other: Rectangle) -> Rectangle | None:
        x0 = self.x0 if self.x0 > other.x0 else other.x0
        x1 = self.x1 if self.x1 < other.x1 else other.x1

        if x0 > x1:
            return None
        y0 = self.y0 if self.y0 > other.y0 else other.y0
        y1 = self.y1 if self.y1 < other.y1 else other.y1

        if y0 > y1:
            return None

        intersection = Rectangle(x0, y0, x1, y1)
        intersection.value = self._get_intersection_value(other)
        return intersection

    def _get_intersection_value(self, other: Rectangle) -> tuple[int, int]:
        a, b = self.value
        if other.instruction == 0:
            # toggle
            return 1-a, b+2
        if other.instruction == 1:
            # turn on
            return 1, b+1
        # turn off
        return 0, max(0, b-1)

    def difference(self, other: Rectangle) -> list[Rectangle]:
        """Assumes that other is contained in self."""
        result = []

        # Bottom
        if self.y0 < other.y0:
            result.append(Rectangle(self.x0, self.y0, self.x1, other.y0-1, self.value))

        # Top
        if other.y1 < self.y1:
            result.append(Rectangle(self.x0, other.y1+1, self.x1, self.y1, self.value))

        # Left (restricted)
        if self.x0 < other.x0:
            result.append(Rectangle(self.x0, other.y0, other.x0-1, other.y1, self.value))

        # Right (restricted)
        if other.x1 < self.x1:
            result.append(Rectangle(other.x1+1, other.y0, self.x1, other.y1, self.value))

        return result

    def get_value(self) -> tuple[int, int]:
        size = (self.x1 - self.x0 + 1) * (self.y1 - self.y0 + 1)
        return self.value[0] * size, self.value[1] * size

    def __str__(self):
        return f'({self.x0}, {self.y0})-({self.x1}, {self.y1})'

    def __hash__(self):
        return hash((self.x0, self.y0, self.x1, self.y1))


class Solution(base_solution.BaseSolution):

    year = 2015
    day = 6

    @base_solution.check((998996, 1001996), (543903, 14687245))
    def solve(self, text: str) -> tuple[int, int]:

        tree = IntervalTree.height(9)
        base = Rectangle(0, 0, 999, 999)
        tree.append_rectangle(base)

        for i, line in enumerate(text.split('\n')):
            rect = Rectangle.from_line(line)
            tree.add_rectangle(rect)
            # tree.draw().save(f'out/{i:03d}.png')

        vals = [rect.get_value() for rect in tree.get_rectangles()]
        return (
            sum(a for a, _ in vals),
            sum(b for _, b in vals),
        )

    @base_solution.check((998996, 1001996), (543903, 14687245))
    def solve_naive(self, text: str) -> tuple[int, int]:

        grid = [[(0, 0)] * 1000 for _ in range(1000)]

        for line in text.split('\n'):

            if line.startswith('turn on'):
                operation = 'on'
                coordinates = line[len('turn on '):]
            elif line.startswith('turn off'):
                operation = 'off'
                coordinates = line[len('turn off '):]
            else:
                operation = 'toggle'
                coordinates = line[len('toggle '):]

            start, _, end = coordinates.split()
            x1, y1 = map(int, start.split(','))
            x2, y2 = map(int, end.split(','))

            for x in range(x1, x2 + 1):
                row = grid[x]

                if operation == 'on':
                    for y in range(y1, y2 + 1):
                        _, b = row[y]
                        row[y] = 1, b+1

                elif operation == 'off':
                    for y in range(y1, y2 + 1):
                        _, b = row[y]
                        if b > 0:
                            b -= 1
                        row[y] = 0, b

                else:
                    for y in range(y1, y2 + 1):
                        a, b = row[y]
                        row[y] = 1-a, b+2

        return (
            sum(item[0] for row in grid for item in row),
            sum(item[1] for row in grid for item in row),
        )


if __name__ == '__main__':
    Solution(True).run()
    Solution(False).run()
