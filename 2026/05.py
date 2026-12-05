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
import itertools

YEAR = 2026
DAY = 5

data = aocd.get_data(day=DAY, year=YEAR)
# data = "[9] [*9] [/2] [1->9] [oct] [bksp]"

parts = [part[1:-1] for part in data.split(" ")]


def append(n, a):
    return n*10 + a


def mult(n, a):
    return n*a


def div(n, a):
    return n//a


def replace(n, a, b):
    return int(str(n).replace(str(a), str(b)))


def octal(n):
    return int(f"{n:o}")


def bksp(n):
    return n // 10


def apply(n, s):
    if s.startswith("*"):
        return mult(n, int(s[1:]))
    elif s.startswith("/"):
        return div(n, int(s[1:]))
    elif "->" in s:
        a, b = [int(part) for part in s.split("->")]
        return replace(n, a, b)
    elif s == "oct":
        return octal(n)
    elif s == "bksp":
        return bksp(n)
    else:
        return append(n, int(s))


values = set()
for num in range(4):
    for presses in itertools.product(parts, repeat=num):
        val = 0
        for press in presses:
            val = apply(val, press)
        # print(val, presses)
        values.add(val)

ans = sum(values)
print(ans)

# aocd.submit(ans, part="a", day=DAY, year=YEAR)


def apply(n, s):
    if s.startswith("*"):
        ans = mult(n, int(s[1:]))
    elif s.startswith("/"):
        ans = div(n, int(s[1:]))
    elif "->" in s:
        a, b = [int(part) for part in s.split("->")]
        ans = replace(n, a, b)
    elif s == "oct":
        ans = octal(n)
    elif s == "bksp":
        ans = bksp(n)
    else:
        ans = append(n, int(s))

    if ans > 9999:
        ans = n
    return ans


values = set([0])
while True:
    new_values = set(values)
    for value in values:
        for part in parts:
            # print(value, part)
            new_value = apply(value, part)
            new_values.add(new_value)
    if new_values == values:
        break
    values = new_values

ans = sum(values)
print(ans)

# aocd.submit(ans, part="b", day=DAY, year=YEAR)
