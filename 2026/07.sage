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

vars = {}
var_num = 0
for line in lines:
    parts = line.split()

    if parts[2] == "at":
        names = [parts[0]]
    elif parts[2] == "between":
        names = [parts[0], parts[3], parts[5]]
    elif parts[3] == "from":
        names = [parts[0], parts[4]]
    for name in names:
        if name not in vars:
            vars[name] = var_num
            var_num += 1

vector_x = []
vector_y = []
matrix_x = []
matrix_y = []
for line in lines:
    parts = line.split()
    row_x = [0] * var_num
    row_y = [0] * var_num

    if parts[2] == "at":
        x, y = [int(n) for n in parts[3].split(",")]
        row_x[vars[parts[0]]] = 1
        vector_x.append(x)
        row_y[vars[parts[0]]] = 1
        vector_y.append(y)
    elif parts[2] == "between":
        row_x[vars[parts[0]]] = 2
        row_x[vars[parts[3]]] = -1
        row_x[vars[parts[5]]] = -1
        vector_x.append(0)
        row_y[vars[parts[0]]] = 2
        row_y[vars[parts[3]]] = -1
        row_y[vars[parts[5]]] = -1
        vector_y.append(0)
    elif parts[3] == "from":
        dx, dy = [int(n) for n in parts[2].split(",")]
        row_x[vars[parts[0]]] = 1
        row_x[vars[parts[4]]] = -1
        vector_x.append(dx)
        row_y[vars[parts[0]]] = 1
        row_y[vars[parts[4]]] = -1
        vector_y.append(dy)
    
    matrix_x.append(row_x)
    matrix_y.append(row_y)

A_x = matrix(QQ, matrix_x)
b_x = vector(QQ, vector_x)
A_y = matrix(QQ, matrix_y)
b_y = vector(QQ, vector_y)
sol_x = A_x.solve_right(b_x)
sol_y = A_y.solve_right(b_y)

x = sol_x[vars["SHOVEL"]]
y = sol_y[vars["SHOVEL"]]
print(f"{x},{y}")

x = sol_x[vars["X"]]
y = sol_y[vars["X"]]
print(f"{x},{y}")
