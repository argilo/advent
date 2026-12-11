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
DAY = 11

data = aocd.get_data(day=DAY, year=YEAR)
# data = """acc = acc + 48 if acc < 460
# acc = 1538 - acc
# acc = 2109 - acc if acc > 1055
# acc = acc + 513
# acc = acc + -8 if acc > 1554
# acc = 3937 - acc
# acc = 4773 - acc if acc > 2385
# acc = acc + 1 if acc > 2380
# acc = 4765 - acc if acc < 2382
# acc = acc + -1 if acc < 2384
# acc = 4769 - acc if acc < 2385
# acc = acc + -359"""

acc = 2026
for line in data.splitlines():
    parts = line.split()

    if len(parts) == 9:
        op = parts[7]
        n = int(parts[8])
        if op == "<" and acc >= n:
            continue
        elif op == ">" and acc <= n:
            continue

    op = parts[3]
    if op == "+":
        n = int(parts[4])
        acc = acc + n
    elif op == "-":
        n = int(parts[2])
        acc = n - acc
ans = acc
print(ans)

# aocd.submit(ans, part="a", day=DAY, year=YEAR)


def combine_ranges(ranges):
    ranges.sort()

    out_ranges = [ranges[0]]
    for a, b in ranges[1:]:
        if a <= out_ranges[-1][1] + 1:
            out_ranges[-1][1] = max(out_ranges[-1][1], b)
        else:
            out_ranges.append([a, b])

    return out_ranges


def len_ranges(ranges):
    return sum(b - a + 1 for a, b in ranges)


acc_ranges = [[2026, 2026]]
for line in reversed(data.splitlines()):
    parts = line.split()

    if len(parts) == 5:
        op = parts[3]
        if op == "+":
            n = int(parts[4])
            acc_ranges = [[a - n, b - n] for a, b in acc_ranges]
        elif op == "-":
            n = int(parts[2])
            acc_ranges = [[n - b, n - a] for a, b in acc_ranges]
    else:
        if_op = parts[7]
        if_n = int(parts[8])

        new_acc_ranges = []
        if if_op == "<":
            op = parts[3]
            if op == "+":
                n = int(parts[4])

                for a, b in acc_ranges:
                    if a >= if_n:
                        new_acc_ranges.append([a, b])
                    elif b >= if_n:
                        new_acc_ranges.append([if_n, b])

                    if b - n < if_n:
                        new_acc_ranges.append([a - n, b - n])
                    elif a - n < if_n:
                        new_acc_ranges.append([a - n, if_n - 1])
            elif op == "-":
                n = int(parts[2])

                for a, b in acc_ranges:
                    if a >= if_n:
                        new_acc_ranges.append([a, b])
                    elif b >= if_n:
                        new_acc_ranges.append([if_n, b])

                    if n - a < if_n:
                        new_acc_ranges.append([n - b, n - a])
                    elif n - b < if_n:
                        new_acc_ranges.append([n - b, if_n - 1])

        if if_op == ">":
            op = parts[3]
            if op == "+":
                n = int(parts[4])

                for a, b in acc_ranges:
                    if b <= if_n:
                        new_acc_ranges.append([a, b])
                    elif a <= if_n:
                        new_acc_ranges.append([a, if_n])

                    if a - n > if_n:
                        new_acc_ranges.append([a - n, b - n])
                    elif b - n > if_n:
                        new_acc_ranges.append([if_n + 1, b - n])

            elif op == "-":
                n = int(parts[2])

                for a, b in acc_ranges:
                    if b <= if_n:
                        new_acc_ranges.append([a, b])
                    elif a <= if_n:
                        new_acc_ranges.append([a, if_n])

                    if n - b > if_n:
                        new_acc_ranges.append([n - b, n - a])
                    elif n - a > if_n:
                        new_acc_ranges.append([if_n + 1, n - a])

        acc_ranges = combine_ranges(new_acc_ranges)

ans = len_ranges(acc_ranges)
print(ans)

# aocd.submit(ans, part="b", day=DAY, year=YEAR)
