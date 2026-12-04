#!/usr/bin/env python3

# Copyright 2026 Clayton Smith
#
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program.  If not, see <https://www.gnu.org/licenses/>.

import aocd

YEAR = 2026
DAY = 3

data = aocd.get_data(day=DAY, year=YEAR)
# data = """#.#.#
# .....
# #.#.#
# .....
# #.#.#"""
# data = """#####
# #####
# #####
# #####
# #####"""

data = data.splitlines()

ln = len(data)

ans = 0
for size in range(1, ln):
    for r in range(ln - size):
        for c in range(ln - size):
            targets = [
                data[r][c],
                data[r+size][c],
                data[r][c+size],
                data[r+size][c+size]
            ]
            if targets.count("#") == 4:
                ans += 1
print(ans)

# aocd.submit(ans, part="a", day=DAY, year=YEAR)


# data = """#.###
# .##.#
# ##.##
# .#.#.
# .##.#"""
# data = """#######
# #######
# #######
# #######
# #######
# #######
# #######"""
# data = data.splitlines()
# ln = len(data)

ans = 0
for x in range(1, ln):
    for y in range(0, ln):
        for r in range(ln - y):
            for c in range(ln - x):
                coords = [(r, c), (r+y, c+x), (r+y+x, c+x-y), (r+x, c-y)]
                if all(0 <= a < ln and 0 <= b < ln for a, b in coords):
                    targets = [
                        data[r][c],
                        data[r+y][c+x],
                        data[r+y+x][c+x-y],
                        data[r+x][c-y]
                    ]
                    if targets.count("#") == 4:
                        ans += 1
print(ans)

# aocd.submit(ans, part="b", day=DAY, year=YEAR)
