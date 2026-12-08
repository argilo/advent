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
import math

YEAR = 2026
DAY = 8

data = aocd.get_data(day=DAY, year=YEAR)
# data = """Seed: abcde
# Password start: 60
# Password length: 8"""

parts = data.splitlines()
seed = parts[0][6:]
start = int(parts[1][16:]) - 1
length = int(parts[2][17:])

i = 1
while len(seed) < start + length:
    seed = seed + seed[i-1:i-1+i][::-1]
    i += 1
# print(seed)

ans = seed[start:start+length]
print(ans)

# aocd.submit(ans, part="a", day=DAY, year=YEAR)

seed = parts[0][6:]


def letter_at(n):
    if n < len(seed):
        return seed[n]
    iter = math.floor(math.sqrt((n-len(seed)) * 2) - 1)

    while True:
        begin = len(seed) + iter * (iter + 1) // 2
        end = len(seed) + (iter + 1) * (iter + 2) // 2
        if begin <= n < end:
            break
        else:
            iter += 1

    offset = n - begin
    # print(offset, iter, iter, iter-offset)
    return letter_at(iter + (iter - offset))


start += 100000000000000

ans = ""
for n in range(start, start + length):
    ans += letter_at(n)
print(ans)

# aocd.submit(ans, part="b", day=DAY, year=YEAR)
