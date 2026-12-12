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
import networkx as nx

YEAR = 2026
DAY = 12

data = aocd.get_data(day=DAY, year=YEAR)
# data = """Room "T":

# 92tt9
# 2929t
# TTt2T
# ttt29
# 99t9t

# ##.##
# ##..#
# ..#..
# #...#
# ##.##


# Room "t":

# t9tt9
# 9t2tt
# t9t9t
# tt22t
# 9tt29

# ##.##
# ##..#
# ..#..
# #..##
# ##.##


# Room "9":

# 92229
# ttt9t
# t2ttt
# t9t29
# 9tt9t

# ##.##
# ###.#
# ..#..
# #.###
# ##.##


# Room "2":

# 92299
# 222t2
# 222t2
# 9t222
# 29229

# ##.##
# #..##
# ..#..
# ##..#
# ##.##"""

rooms = {}
for room in data.split("\n\n\n"):
    parts = room.split("\n\n")
    letter = parts[0][6]
    recursive = parts[1].split()
    mundane = parts[2].split()

    dim = len(mundane)
    half = dim // 2

    mundane_set = set()
    for r, row in enumerate(mundane):
        for c, col in enumerate(row):
            if col == ".":
                mundane_set.add((r, c))

    # print(letter, recursive, mundane_set)

    G = nx.Graph()
    for r, c in mundane_set:
        if (r+1, c) in mundane_set:
            G.add_edge((r, c), (r+1, c))
        if (r, c+1) in mundane_set:
            G.add_edge((r, c), (r, c+1))

    dirs = {
        "left": (half, 0),
        "right": (half, dim-1),
        "up": (0, half),
        "down": (dim-1, half)
    }
    costG = nx.Graph()
    for dir in dirs:
        costG.add_node(dir)

    for a, b in itertools.combinations(dirs.keys(), 2):
        try:
            length = nx.shortest_path_length(G, source=dirs[a], target=dirs[b])
        except nx.NetworkXNoPath:
            length = None
        except nx.NodeNotFound:
            length = None
        if length is not None:
            costG.add_edge(a, b, weight=length)
    # print(letter, costG, print(costG.nodes()), print(costG.edges(data=True)))

    rooms[letter] = [
        dim,
        recursive,
        mundane_set,
        costG
    ]


def expand(letter):
    dim, recursive, mundane_set, _ = rooms[letter]

    G = nx.Graph()
    for r, row in enumerate(recursive):
        for c, col in enumerate(row):
            costG = rooms[col][3]
            mapping = {
                "left": (r, c, "left"),
                "right": (r, c, "right"),
                "up": (r, c, "up"),
                "down": (r, c, "down")
            }
            expand_G = nx.relabel_nodes(costG, mapping)
            G.update(expand_G)

    for r in range(dim):
        for c in range(dim):
            if r < dim - 1:
                G.add_edge((r, c, "down"), (r+1, c, "up"), weight=1)
            if c < dim - 1:
                G.add_edge((r, c, "right"), (r, c+1, "left"), weight=1)

    # for r in range(dim):
    #     G.add_edge("left", (r, 0, "left"), weight = 0)
    #     G.add_edge("right", (r, dim-1, "right"), weight = 0)
    # for c in range(dim):
    #     G.add_edge("up", (0, c, "up"), weight = 0)
    #     G.add_edge("down", (dim-1, c, "down"), weight = 0)

    dirs = {
        "left": [(n, 0, "left") for n in range(dim)],
        "right": [(n, dim-1, "right") for n in range(dim)],
        "up": [(0, n, "up") for n in range(dim)],
        "down": [(dim-1, n, "down") for n in range(dim)]
    }

    # for row_a in range(dim):
    #     for row_b in range(dim):
    #         try:
    #             print(nx.shortest_path_length(G, source=(row_a, 0, "left"), target=(row_b, dim-1, "right"), weight="weight"))
    #         except nx.NetworkXNoPath:
    #             print(None)

    costG = nx.Graph()
    for dir in dirs:
        costG.add_node(dir)

    for a, b in itertools.combinations(dirs.keys(), 2):
        points_a = dirs[a]
        points_b = dirs[b]

        length = None

        for point_a in points_a:
            for point_b in points_b:
                # print(point_a, point_b)
                try:
                    length = nx.shortest_path_length(G, source=point_a, target=point_b, weight="weight")
                    # print(length)
                except nx.NetworkXNoPath:
                    pass

        if length is not None:
            costG.add_edge(a, b, weight=length)

    # print(costG.nodes())
    # print(costG.edges(data=True))

    # print(G)
    # print(nx.shortest_path_length(G, source="left", target="right", weight="weight"))

    return costG


for _ in range(9):
    costs = []
    for room in rooms:
        costs.append(expand(room))
    # print(costs)

    for i, room in enumerate(rooms):
        rooms[room][3] = costs[i]

G = rooms["T"][3]
print(nx.shortest_path_length(G, source="left", target="right", weight="weight"))

# aocd.submit(ans, part="a", day=DAY, year=YEAR)


# aocd.submit(ans, part="b", day=DAY, year=YEAR)
