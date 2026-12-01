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
import collections

YEAR = 2026
DAY = 1

data = aocd.get_data(day=DAY, year=YEAR)
# data = """57
# 57
# 55
# 57
# 76
# 78
# 57
# 45
# 43
# 78
# 43
# 76
# 43
# 78
# 57
# 45
# 57
# 76
# 43
# 43
# 76"""

data = [int(n) for n in data.splitlines()]
c = collections.Counter(data)
most = [n for n, cnt in c.most_common(3)]
ans = most[0] * most[1] * most[2]
print(ans)

# aocd.submit(ans, part="a", day=DAY, year=YEAR)


least = [n for n, cnt in c.most_common()[-3:]]
ans = least[0] * least[1] * least[2]
print(ans)

# aocd.submit(ans, part="b", day=DAY, year=YEAR)
