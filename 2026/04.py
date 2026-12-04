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
DAY = 4

data = aocd.get_data(day=DAY, year=YEAR)
# data = """rgbrgbrgbr
# ?rv
# o??v???y
# ??bg?v??
# ??b?????
# ???"""

ans = 0
for line in data.splitlines():
    for n in range(1, 9):
        seq = [None] * n
        for i, c in enumerate(line):
            if c != "?":
                if seq[i % n] == c:
                    pass
                elif seq[i % n] is None:
                    seq[i % n] = c
                else:
                    break
        else:
            # print(line, n)
            ans += n
            break
print(ans)

# aocd.submit(ans, part="a", day=DAY, year=YEAR)


# data = """rro??
# ?g
# ?g???
# ??r?????
# ??g?
# ??
# yy?v?o
# ???v
# b?g??
# ?y??v?or
# ????r?o
# ??
# ?????
# ?r??v?r"""

data = "".join(data.splitlines())
print(data)

n = 1
while True:
    seq = [None] * n
    for i, c in enumerate(data):
        if c != "?":
            if seq[i % n] == c:
                pass
            elif seq[i % n] is None:
                seq[i % n] = c
            else:
                break
    else:
        ans = n
        break
    n += 1

print(ans)

# aocd.submit(ans, part="b", day=DAY, year=YEAR)
