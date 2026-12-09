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
DAY = 9

data = aocd.get_data(day=DAY, year=YEAR)
# data = """...#..
# ......
# F...F.
# L..7..
# ......
# ...#.."""
# data = """..........
# .|.F..|...
# ..|....-..
# ...L.F-..J
# L...#...-.
# .....-...|
# ..7#L..|..
# |.........
# ..||..-.-.
# .........."""

# corr = """F7F-.....7
# |||F..|L..
# ..||FJL-..
# ...LJF-..J
# L..7#L..-7
# F..JF-.F7|
# |F7#L..|||
# |||F...JLJ
# ||||..---7
# LJLJL----J"""

box_draw = {
    ".": " ",
    "#": "█",
    "|": "│",
    "-": "─",
    "F": "┌",
    "7": "┐",
    "L": "└",
    "J": "┘"
}

connections = {
    " ": (False, False, False, False),
    ".": (None, None, None, None),
    "#": (False, False, False, False),
    "|": (True, True, False, False),
    "-": (False, False, True, True),
    "F": (False, True, False, True),
    "7": (False, True, True, False),
    "L": (True, False, False, True),
    "J": (True, False, True, False)
}

board = {}
for r, row in enumerate(data.splitlines()):
    for c, col in enumerate(row):
        board[(r, c)] = col
    width = c + 1
height = r + 1

# correct = {}
# for r, row in enumerate(corr.splitlines()):
#     for c, col in enumerate(row):
#         correct[(r, c)] = col


while True:
    new_board = {}
    for r in range(height):
        for c in range(width):
            new_board[(r, c)] = board[(r, c)]
            if board[(r, c)] != ".":
                continue

            out_connections = (
                connections[board.get((r-1, c), " ")][1],
                connections[board.get((r+1, c), " ")][0],
                connections[board.get((r, c-1), " ")][3],
                connections[board.get((r, c+1), " ")][2]
            )

            if out_connections.count(True) == 2:
                if out_connections[0] and out_connections[1]:
                    new_board[(r, c)] = "|"
                elif out_connections[2] and out_connections[3]:
                    new_board[(r, c)] = "-"
                elif out_connections[0] and out_connections[2]:
                    new_board[(r, c)] = "J"
                elif out_connections[0] and out_connections[3]:
                    new_board[(r, c)] = "L"
                elif out_connections[1] and out_connections[2]:
                    new_board[(r, c)] = "7"
                elif out_connections[1] and out_connections[3]:
                    new_board[(r, c)] = "F"

            if out_connections.count(False) == 2:
                if out_connections[0] is False and out_connections[1] is False:
                    new_board[(r, c)] = "-"
                elif out_connections[2] is False and out_connections[3] is False:
                    new_board[(r, c)] = "|"
                elif out_connections[0] is False and out_connections[2] is False:
                    new_board[(r, c)] = "F"
                elif out_connections[0] is False and out_connections[3] is False:
                    new_board[(r, c)] = "7"
                elif out_connections[1] is False and out_connections[2] is False:
                    new_board[(r, c)] = "L"
                elif out_connections[1] is False and out_connections[3] is False:
                    new_board[(r, c)] = "J"

    if new_board == board:
        break

    board = new_board

    # for r in range(height):
    #     for c in range(width):
    #         if board[(r, c)] != "." and board[(r, c)] != correct[(r, c)]:
    #             print(f"error! {r} {c}")
    #             exit()

# print(board == correct)

base_ms = {
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13
}

ans = 0
for r in range(height):
    for c in range(width):
        # print(box_draw[board[(r, c)]], end="")
        ans += base_ms.get(board[(r, c)], 0) * (1 + r + c*1000)
    # print()
# print()
print(ans)

# aocd.submit(ans, part="a", day=DAY, year=YEAR)


for _ in range(12):
    G = nx.grid_graph(dim=(height, width))
    H = nx.grid_graph(dim=(height, width))
    H.clear_edges()
    empty = 0
    for r in range(height):
        for c in range(width):
            if board[(r, c)] == "#":
                G.remove_node((r, c))
                H.remove_node((r, c))
            if board[(r, c)] in ("-", "F", "7"):
                try:
                    G.remove_edge((r, c), (r-1, c))
                except nx.exception.NetworkXError:
                    pass
            if board[(r, c)] in ("-", "L", "J"):
                try:
                    G.remove_edge((r, c), (r+1, c))
                except nx.exception.NetworkXError:
                    pass
            if board[(r, c)] in ("|", "F", "L"):
                try:
                    G.remove_edge((r, c), (r, c-1))
                except nx.exception.NetworkXError:
                    pass
            if board[(r, c)] in ("|", "7", "J"):
                try:
                    G.remove_edge((r, c), (r, c+1))
                except nx.exception.NetworkXError:
                    pass
            if board[(r, c)] == ".":
                empty += 1

            if board[(r, c)] in ("|", "L", "J"):
                H.add_edge((r, c), (r-1, c))
            if board[(r, c)] in ("|", "F", "7"):
                H.add_edge((r, c), (r+1, c))
            if board[(r, c)] in ("-", "7", "J"):
                H.add_edge((r, c), (r, c-1))
            if board[(r, c)] in ("-", "F", "L"):
                H.add_edge((r, c), (r, c+1))
    # print("Empty cells:", empty)
    # print(G)
    # print(H)

    for comp in nx.connected_components(H):
        ends = [node for node in comp if H.degree(node) == 1]
        if ends:
            r1, c1 = ends[0]
            r2, c2 = ends[1]
            if abs(r2-r1) + abs(c2-c1) == 1:
                G.remove_edge((r1, c1), (r2, c2))
    # print(G)

    out_map = {
        frozenset([(-1, 0), (1, 0)]): "|",
        frozenset([(0, -1), (0, 1)]): "-",
        frozenset([(1, 0), (0, 1)]): "F",
        frozenset([(1, 0), (0, -1)]): "7",
        frozenset([(-1, 0), (0, 1)]): "L",
        frozenset([(-1, 0), (0, -1)]): "J"
    }

    board = {}
    for r in range(height):
        for c in range(width):
            if (r, c) not in G:
                board[(r, c)] = "#"
            else:
                outs = frozenset((new_r - r, new_c - c) for new_r, new_c in G.neighbors((r, c)))
                board[(r, c)] = out_map.get(outs, ".")

    new_board = {}
    for r in range(height):
        for c in range(width):
            new_board[(r, c)] = board[(r, c)]
            if board[(r, c)] != ".":
                continue

            out_connections = (
                connections[board.get((r-1, c), " ")][1],
                connections[board.get((r+1, c), " ")][0],
                connections[board.get((r, c-1), " ")][3],
                connections[board.get((r, c+1), " ")][2]
            )

            if out_connections.count(True) == 2:
                if out_connections[0] and out_connections[1]:
                    new_board[(r, c)] = "|"
                elif out_connections[2] and out_connections[3]:
                    new_board[(r, c)] = "-"
                elif out_connections[0] and out_connections[2]:
                    new_board[(r, c)] = "J"
                elif out_connections[0] and out_connections[3]:
                    new_board[(r, c)] = "L"
                elif out_connections[1] and out_connections[2]:
                    new_board[(r, c)] = "7"
                elif out_connections[1] and out_connections[3]:
                    new_board[(r, c)] = "F"

            if out_connections.count(False) == 2:
                if out_connections[0] is False and out_connections[1] is False:
                    new_board[(r, c)] = "-"
                elif out_connections[2] is False and out_connections[3] is False:
                    new_board[(r, c)] = "|"
                elif out_connections[0] is False and out_connections[2] is False:
                    new_board[(r, c)] = "F"
                elif out_connections[0] is False and out_connections[3] is False:
                    new_board[(r, c)] = "7"
                elif out_connections[1] is False and out_connections[2] is False:
                    new_board[(r, c)] = "L"
                elif out_connections[1] is False and out_connections[3] is False:
                    new_board[(r, c)] = "J"

    # if new_board == board:
    #     break

    board = new_board


ans = 0
for r in range(height):
    for c in range(width):
        # print(box_draw[board[(r, c)]], end="")
        ans += base_ms.get(board[(r, c)], 0) * (1 + r + c*1000)
    # print()
# print()
print(ans)

# aocd.submit(ans, part="b", day=DAY, year=YEAR)
