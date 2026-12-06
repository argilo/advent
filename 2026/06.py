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
import networkx as nx

YEAR = 2026
DAY = 6

data = aocd.get_data(day=DAY, year=YEAR)
# data = """7-8
# 6-9,8
# 1-4,6
# 5-7,6,2
# 9-2,4
# 3-1
# 8-3"""

g = nx.Graph()
for line in data.splitlines():
    l, r = line.split("-")
    l = int(l)
    r = [int(n) for n in r.split(",")]
    for n in r:
        g.add_edge(l, n)
ans = nx.center(g)[0]
print(ans)

# aocd.submit(ans, part="a", day=DAY, year=YEAR)

size = 41

gg = nx.grid_graph(dim=(size, size))
iso = nx.vf2pp_isomorphism(g, gg)
iso2 = {k: (v[1] + 20, -v[0] + 66) for k, v in iso.items()}  # mapping found by hand
a, b = iso2[2026]
ans = f"{a},{b}"
print(ans)

# aocd.submit(ans, part="b", day=DAY, year=YEAR)
