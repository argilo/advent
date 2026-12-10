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
import random
import networkx as nx

YEAR = 2026
DAY = 10

data = aocd.get_data(day=DAY, year=YEAR)
# data = """###################
# #@#...#@....#@....#
# #.#.#.#.###.#.#####
# #...#.#.#.#.#.#...#
# #.#####.#.#.#.#.#.#
# #....S#...#S#...#S#
# ###################

# #########################
# #@..#.#@....#@..#.#@....#
# #.###.#.#####.#.#.#####.#
# #.....#.#...#.#.#.#.#...#
# #####.#.#.###.###.#.#.###
# #....S#....S#....S#....S#
# #########################

# #########################
# #@..#...#@....#.#@......#
# #.#.#.#.#.#####.#.#.#####
# #.#...#.#.#.....#.#.....#
# #.#######.#.###.#.#####.#
# #...#...#.#...#.#.#...#.#
# #.#.#.###.###.#.#.###.#.#
# #.#....S#.....#S#...#..S#
# #########################"""

boards = data.split("\n\n")

prod = 1
for board in boards:
    spaces = set()
    robots = set()
    shelters = set()
    for r, row in enumerate(board.splitlines()):
        for c, col in enumerate(row):
            if col == "#":
                pass
            else:
                spaces.add((r, c))

                if col == "@":
                    robots.add((r, c))
                elif col == "S":
                    shelters.add((r, c))

    G = nx.Graph()
    for r, c in spaces:
        if (r+1, c) in spaces:
            G.add_edge((r, c), (r+1, c))
        if (r, c+1) in spaces:
            G.add_edge((r, c), (r, c+1))
    sm = 0
    p2 = 1
    for comp in nx.connected_components(G):
        print(len(comp))
        p2 *= len(comp)
        robot = list(comp & robots)[0]
        shelter = list(comp & shelters)[0]
        sm += nx.shortest_path_length(G, source=robot, target=shelter)
    print(p2)
    prod *= sm
    # print()

ans = prod
print(ans)

# aocd.submit(ans, part="a", day=DAY, year=YEAR)


moves = {
    "U": (-1, 0),
    "D": (1, 0),
    "L": (0, -1),
    "R": (0, 1)
}

prod = 1
for board in boards:
    spaces = set()
    robots = list()
    shelters = list()
    for r, row in enumerate(board.splitlines()):
        for c, col in enumerate(row):
            if col == "#":
                pass
            else:
                spaces.add((r, c))

                if col == "@":
                    robots.append((r, c))
                elif col == "S":
                    shelters.append((r, c))
    robots = tuple(robots)
    shelters = tuple(shelters)

    # if len(robots) == 12:
    #     continue

    max_len = 0
    success = False
    while not success:
        seen = {robots}
        qu = collections.deque([("", robots)])
        while qu:
            seq, curr = qu.popleft()
            if len(seq) > max_len:
                max_len = len(seq)
                print("up to", max_len)
            if curr == shelters:
                print(len(seq), seq)
                prod *= len(seq)
                success = True
                break
            for dir, (dr, dc) in moves.items():
                if dir in ("U", "L") and random.random() < 0.60:
                    continue
                nxt = tuple((r+dr, c+dc) if (r+dr, c+dc) in spaces else (r, c) for r, c in curr)
                if nxt not in seen:
                    seen.add(nxt)
                    qu.append((seq + dir, nxt))

ans = prod * 35
print(ans)


# aocd.submit(ans, part="b", day=DAY, year=YEAR)
