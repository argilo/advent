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
DAY = 2

data = aocd.get_data(day=DAY, year=YEAR)
# data = "obbvb"
# data = "roygbv"

order = list("roygbv")

pos = 0
ans = 0
for l in data:
    n = order.index(l)
    move = (n + 6 - pos) % len(order)
    if move == 0:
        move = len(order)
    ans += move
    pos = n

print(ans)
# aocd.submit(ans, part="a", day=DAY, year=YEAR)


# data = "rybryb"
# data = "roygbvroygbvroygbv"
counts = [0] * len(order)
for l in data:
    counts[order.index(l)] += 1

pos = 0
ans = 0
while sum(counts) > 0:
    for move_n in range(pos + len(order), pos, -1):
        move = move_n % len(order)
        if counts[move] > 0:
            counts[move] -= 1
            score = (move + 6 - pos) % len(order)
            if score == 0:
                score = len(order)
            ans += score
            pos = move
            break

print(ans)
# aocd.submit(ans, part="b", day=DAY, year=YEAR)
