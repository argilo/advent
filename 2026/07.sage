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

import aocd  # sage --pip install aocd
import networkx as nx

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

g = nx.Graph()
for line in lines:
    parts = line.split()
    name = parts[0]

    if parts[2] == "at":
        pass
    elif parts[2] == "between":
        point1 = parts[3]
        point2 = parts[5]
        g.add_edge(name, point1)
        g.add_edge(name, point2)
    elif parts[3] == "from":
        point = parts[4]
        g.add_edge(name, point)

for component in nx.connected_components(g):
    eqs_x = []
    eqs_y = []
    for line in lines:
        parts = line.split()
        name = parts[0]

        if name not in component:
            continue

        if parts[2] == "at":
            x, y = [int(n) for n in parts[3].split(",")]
            eqs_x.append(var(name + "_x") == x)
            eqs_y.append(var(name + "_y") == y)
        elif parts[2] == "between":
            point1 = parts[3]
            point2 = parts[5]
            eqs_x.append(var(name + "_x") == (var(point1 + "_x") + var(point2 + "_x")) / 2)
            eqs_y.append(var(name + "_y") == (var(point1 + "_y") + var(point2 + "_y")) / 2)
        elif parts[3] == "from":
            point = parts[4]
            dx, dy = [int(n) for n in parts[2].split(",")]
            eqs_x.append(var(name + "_x") == var(point + "_x") + dx)
            eqs_y.append(var(name + "_y") == var(point + "_y") + dy)

    sol_x = solve(eqs_x, solution_dict=True)[0]
    sol_y = solve(eqs_y, solution_dict=True)[0]
    for target in ("SHOVEL", "X"):
        if target in component:
            x = sol_x[var(target + "_x")]
            y = sol_y[var(target + "_y")]
            ans = f"{x},{y}"
            print(target, ans)
