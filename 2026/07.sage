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

ignore = ['HFBCT', 'FF', 'DDJN', 'PTQ', 'PDGKNS', 'TT', 'FK', 'KVNWBF', 'BHH', 'RJN', 'TGQVTV', 'FJ', 'PWJ', 'KCNMT', 'WSKN', 'NH', 'SSVFPP', 'FRCHTN', 'HNBBTN', 'WTMMS', 'C', 'MQQQ', 'VVHHT', 'RDWVSD', 'NR', 'VVGRTJ', 'VQ', 'JSVT', 'K', 'BHK', 'SHOVEL', 'WTWQC', 'QDSB', 'MFH', 'CHTHDT', 'TSWGFV', 'TRPJBQ', 'GMJ', 'PDMN', 'MPWMN', 'NJCCFD', 'G', 'VQW', 'FH', 'BJKGRP', 'PQNV', 'FPK', 'GMG', 'PRC', 'HRK', 'TNJKH', 'WPHK', 'QR', 'NDDGTJ', 'HK', 'DJPMG', 'S', 'GNKQT', 'FWMMD', 'QTMMN', 'HNCGNW', 'BTQ', 'CHHJ', 'D', 'KNN', 'VQTRFD', 'FHBB', 'SHBJPD', 'N', 'CT', 'HDR', 'VVW', 'PDWJG', 'MPMFRC', 'KHMNJ', 'DBF', 'GRJCDV', 'DVB', 'BKSP', 'CTCN', 'F', 'VWTTM', 'KVQNT', 'MDBPG', 'BQSNM', 'DKTJP', 'TBC', 'BJVPC', 'NMDT', 'P', 'SDBSMF', 'QPJWP', 'R', 'PKR', 'JJ', 'RHMV', 'HJ', 'PCVQMM', 'WKDC', 'FG', 'BGP', 'FFQTBR', 'MDMFGM', 'DPM', 'KRHPDH', 'SSNHK', 'PNJWR', 'CS', 'T', 'Q', 'VTGG', 'BP', 'BB', 'GWSF', 'HGV', 'QM', 'GWNTTS', 'KF', 'KPFRW', 'HJH', 'WWRCS', 'BJBJJH', 'H', 'SN', 'PSTDH', 'WK', 'BRFBBC', 'PDRQ', 'SK', 'J', 'KD', 'CNRTQQ', 'NVHDCW', 'DBHHS', 'NJRRMS', 'KSS', 'SMQHF', 'CMHV', 'PMJQFC', 'PGGVBT', 'HD', 'RH', 'GDWSQH', 'M', 'VNB', 'TMTTM', 'FKJKC', 'TD', 'CSWJ', 'V', 'HNCNV', 'NVDC', 'JW']

names = {}
eqs1 = []
eqs2 = []
g = nx.Graph()
for line in lines:
    parts = line.split()
    name = parts[0]

    if name in ignore:
        continue

    if name not in names:
        names[name] = (var(name + "_x"), var(name + "_y"))

    if parts[2] == "at":
        x, y = [int(n) for n in parts[3].split(",")]
        eqs1.append(names[name][0] == x)
        eqs2.append(names[name][1] == y)
    elif parts[2] == "between":
        point1 = parts[3]
        point2 = parts[5]
        g.add_edge(name, point1)
        g.add_edge(name, point2)
        if point1 not in names:
            names[point1] = (var(point1 + "_x"), var(point1 + "_y"))
        if point2 not in names:
            names[point2] = (var(point2 + "_x"), var(point2 + "_y"))
        eqs1.append(names[name][0] == (names[point1][0] + names[point2][0]) / 2)
        eqs2.append(names[name][1] == (names[point1][1] + names[point2][1]) / 2)
    elif parts[3] == "from":
        point = parts[4]
        g.add_edge(name, point)
        if point not in names:
            names[point] = (var(point + "_x"), var(point + "_y"))
        dx, dy = [int(n) for n in parts[2].split(",")]
        eqs1.append(names[name][0] == names[point][0] + dx)
        eqs2.append(names[name][1] == names[point][1] + dy)

# for comp in nx.connected_components(g):
#     print(comp, len(comp), "SHOVEL" in comp, "X" in comp)

sol1 = solve(eqs1, solution_dict=True)[0]
# print(sol1)
sol2 = solve(eqs2, solution_dict=True)[0]
# print(sol2)
x = sol1[names["X"][0]]
y = sol2[names["X"][1]]
ans = f"{x},{y}"
print(ans)
