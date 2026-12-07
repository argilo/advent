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
DAY = 7

data = aocd.get_data(day=DAY, year=YEAR)
# data = """A is at 10606,13707
# B is +17,-161 from A
# C is -91,+60 from D
# E is at 10379,13888
# G is +0,-0 from H
# SHOVEL is between F and C
# F is at 9960,13817
# D is between E and B"""

lines = data.splitlines()
points = {}

while True:
    for line in lines:
        parts = line.split()
        name = parts[0]
        if name in points:
            continue

        if parts[2] == "at":
            x, y = [int(n) for n in parts[3].split(",")]
            points[name] = (x, y)
        elif parts[2] == "between":
            point1 = parts[3]
            point2 = parts[5]
            if (point1 in points) and (point2 in points):
                x1, y1 = points[point1]
                x2, y2 = points[point2]
                points[name] = ((x1 + x2) // 2, (y1 + y2) // 2)
        elif parts[3] == "from":
            point = parts[4]
            if point in points:
                x, y = points[point]
                dx, dy = [int(n) for n in parts[2].split(",")]
                points[name] = (x + dx, y + dy)
    if "SHOVEL" in points:
        break

x, y = points["SHOVEL"]
ans = f"{x},{y}"
print(ans)

# aocd.submit(ans, part="a", day=DAY, year=YEAR)


# aocd.submit(ans, part="b", day=DAY, year=YEAR)
