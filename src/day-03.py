import sys
import os
sys.path.append(os.path.abspath("../lib/py-common"))
import helpers as hlp

filename = "../inputs/day-03.txt"
input_lines = hlp.get_file_content_as_lines(filename)
# input = hlp.get_file_content_raw(filename)
input_lines = hlp.get_file_content_as_lines(filename)
test_input = """#####
#####
#####
#####
#####"""
test_input_lines = hlp.raw_to_lines(test_input)

class Rectangle() :
  def __init__(self, p1, p2) :
    x1, y1 = p1
    x2, y2 = p2
    self.p1 = min(x1, x2), min(y1, y2)
    self.p2 = max(x1, x2), max(y1, y2)
  def __init__(self, x1, y1, x2, y2) :
    self.p1 = min(x1, x2), min(y1, y2)
    self.p2 = max(x1, x2), max(y1, y2)
  def __str__(self) :
    return f"({self.p1[0]}, {self.p1[1]}) -> ({self.p2[0]}, {self.p2[1]})"
  def __hash__(self) :
    return hash((self.p1, self.p2))

def get_trees_set(lines) :
  trees_set = set()
  for y in range(len(lines)) :
    for x in range(len(lines[0])) :
      if lines[y][x] == "#" :
        trees_set.add((x, y))
  return trees_set

def get_four_corners(tree_1, tree_2) :
  return set([(tree_1[0], tree_1[1]), (tree_2[0], tree_1[1]), (tree_1[0], tree_2[1]), (tree_2[0], tree_2[1])])

def get_squares(trees_set) :
  squares_set = set()
  for tree_1 in trees_set :
    for tree_2 in trees_set :
      x1, y1 = tree_1
      x2, y2 = tree_2
      if (x1 < x2) and (y1 < y2) and ((x2 - x1) == (y2 - y1)) :
        if get_four_corners(tree_1, tree_2).issubset(trees_set) :
          squares_set.add(Rectangle(tree_1[0], tree_1[1], tree_2[0], tree_2[1]))
  return squares_set

t = get_trees_set(input_lines)
s = get_squares(t)

print(f"Number of squares found : {len(s)}")

## PART 2

test_input_2 = """#.###
.##.#
##.##
.#.#.
.##.#"""
test_lines_2 = hlp.raw_to_lines(test_input_2)

test_input_3 = """#######
#######
#######
#######
#######
#######
#######"""
test_lines_3 = hlp.raw_to_lines(test_input_3)

def get_rotated_squares(trees_set) :
  squares_set = set()
  for tree_1 in trees_set :
    for tree_2 in trees_set :
      x1, y1 = tree_1
      x2, y2 = tree_2
      if (x1 < x2) and (y1 <= y2) :
        d_x = x2 - x1
        d_y = y2 - y1
        p3 = (x2 - d_y, y2 + d_x)
        p4 = (x1 - d_y, y1 + d_x)
        if p3 in trees_set and p4 in trees_set :
          squares_set.add((tree_1, tree_2, p3, p4))
  return squares_set

rs_t2 = get_rotated_squares(get_trees_set(test_lines_2))
rs_t3 = get_rotated_squares(get_trees_set(test_lines_3))
rs = get_rotated_squares(t)

print(f"Number of rotated squares found : {len(rs)}")