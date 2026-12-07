import sys
import os
sys.path.append(os.path.abspath("../lib/py-common"))
import helpers as hlp
import copy
from fractions import Fraction

filename = "../inputs/day-06.txt"
input_lines = hlp.get_file_content_as_lines(filename)
# input = hlp.get_file_content_raw(filename)
test_input = """7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3"""
test_lines = test_input.splitlines()

class Connection :
  def __init__(self, first, second) :
    self.first = min(first, second)
    self.second = max(first, second)
  def __repr__(self) :
    return f"({self.first}, {self.second})"
  def __str__(self) :
    return f"({self.first}, {self.second})"
  def __hash__(self) :
    return hash((self.first, self.second))
  def __iter__(self):
      return iter((self.first, self.second))

# class LightInfo :
#   def __init__(self, light_id, connections) :
#     self.light_id = light_id
#     self.connections = connections
#   def __hash__(self) :
#     return hash(self.light_id)
#   def add(self, light_id) :
#     self.connections.add(light_id)
#   def pop(self, light_id) :
#     self.connections.pop(light_id)
#   def __repr__(self) :
#     return f"({self.light_id}: {self.connections})"

def get_connections(line) :
  connections = set()
  first_part, second_part = line.split("-")[0], line.split("-")[1]
  for light_str in second_part.split(",") :
    connections.add(Connection(int(first_part), int(light_str)))
  return connections

def get_all_connections(lines) :
  all_connections = set()
  for line in lines :
    all_connections |= get_connections(line)
  return all_connections

def get_light_infos(connections) :
  light_ids = set()
  for c in connections :
    light_ids.add(c.first)
    light_ids.add(c.second)
  light_infos = {c:set() for c in light_ids}
  for c in connections :
    a, b = c
    light_infos[a].add(b)
    light_infos[b].add(a)
  return light_infos
  

# def get_connection_counts(connections) :
#   counts = dict()
#   lights = set()
#   for c in connections :
#     lights.add(c.first)
#     lights.add(c.second)
#   for light in lights :
#     counts[light] = 0
#   for c in connections :
#     counts[c.first] += 1
#     counts[c.second] += 1
#   return counts

# def get_outer_layer(connection_counts) :
#   outer_layer = set()
#   for c in connection_counts :
#     if connection_counts[c] == 2 or connection_counts[c] == 3 :
#       outer_layer.add(c)
#   return outer_layer

def get_outer_layer(light_infos) :
  outer_layer = set()
  for li in light_infos :
    li_nc = len(light_infos[li])
    if li_nc < 4 :
      outer_layer.add(li)
  return outer_layer

def remove_light(light_infos, light_id) :
  neighbors = light_infos[light_id]
  for neighbor in neighbors :
    light_infos[neighbor].discard(light_id)
  del light_infos[light_id]
  return light_infos

def remove_outer_layer(light_infos) :
  cc = copy.deepcopy(light_infos)
  outer_layer = get_outer_layer(light_infos)
  for c in outer_layer :
    remove_light(cc, c)
  #   del cc[c]
  # for c in outer_layer :
  #   neighbors = light_infos[c]
  #   for neighbor in neighbors :
  #     cc[neighbor].discard(c)
  return cc

def get_center(connections) :
  while len(connections) > 1 :
    connections = remove_outer_layer(connections)
  return connections

tc = get_all_connections(test_lines)
tli = get_light_infos(tc)
tcenter = list(get_center(tli).keys())

c = get_all_connections(input_lines)
li = get_light_infos(c)
center = list(get_center(li).keys())

print(f"Center candidates (there should only be one) : {center}")

## PART 2

EXTRA_CHECKS = True

def keep_only_lights(light_infos, light_ids) :
  select_light_infos = dict()
  for light_id in light_ids :
    select_light_infos[light_id] = light_infos[light_id].intersection(light_ids)
  return select_light_infos

def get_ordered_outer_layer(light_infos, outer_layer, starting_corner_id, second_light_id,
                            starting_coord = (0, 0), starting_dir = (1, 0)) :
  # ordered_layer = [(starting_corner_id, starting_coord)]
  ordered_layer = [starting_corner_id]
  explored = {starting_corner_id}
  to_explore = {second_light_id}
  while len(to_explore) > 0 :
    # print(f"explored : {explored}")
    # print(f"to_explore : {to_explore}")
    if len(to_explore) > 1 :
      raise ValueError(f"There should only be one next light to explore at most ! {to_explore}")
    next_light_id = next(iter(to_explore))
    next_candidates = light_infos[next_light_id].intersection(outer_layer).difference(explored)
    ordered_layer.append(next_light_id)
    to_explore.discard(next_light_id)
    explored.add(next_light_id)
    to_explore.update(next_candidates)
  return ordered_layer

def get_next_corner_and_second_light_id(light_infos, corner_id, second_light_id) :
  """
  Disclaimer : assumes lights associated with corner_id and second_light_id are on outer layer
  """
  # Illustration of what we're doing here :
  # | A | B | C |...|
  # | D | E | F |...|
  # | G |...|...|...|
  # A is the corner light, associated with corner_id
  # B is the second light, associated with second_light_id
  # We're trying to determine and return the IDs of lights E and F
  light_a = corner_id
  light_b = second_light_id
  light_d_set = light_infos[light_a].difference({light_b})
  if EXTRA_CHECKS and len(light_d_set) != 1 :
    raise ValueError(f"Error : D set should be of length equal to 1 ! {light_d_set}")
  light_d = next(iter(light_d_set))
  # Intersection of neighbors of lights B and D minus light A gives us light E
  light_e_set = light_infos[light_b].intersection(light_infos[light_d]).difference({light_a})
  if EXTRA_CHECKS and len(light_e_set) != 1 :
    raise ValueError(f"Error : E set should be of length equal to 1 ! {light_e_set}")
  light_e = next(iter(light_e_set)) # light E
  # Now, we use lights C and E to find light F, same way we used B and D to find E
  light_c_set = light_infos[light_b].difference({light_a, light_e})
  if EXTRA_CHECKS and len(light_c_set) != 1 :
    raise ValueError(f"Error : C set should be of length equal to 1 ! {light_c_set}")
  light_c = next(iter(light_c_set))
  light_f_set = light_infos[light_c].intersection(light_infos[light_e]).difference({light_b})
  if EXTRA_CHECKS and len(light_f_set) != 1 :
    raise ValueError(f"Error : F set should be of length equal to 1 ! {light_f_set}")
  light_f = next(iter(light_f_set))
  return (light_e, light_f)

def populate_layer_coordinates(coordinates, ordered_outer_layer, starting_coord, starting_dir) :
  # useful for special case where len(ordered_outer_layer) = 1 :
  coordinates[ordered_outer_layer[0]] = starting_coord
  side_length = len(ordered_outer_layer) // 4
  curr_coord = starting_coord
  curr_dir = starting_dir
  for i in range(4) :
    dx, dy = curr_dir
    for j in range(side_length) :
      x, y = curr_coord
      idx = i * side_length + j
      coordinates[ordered_outer_layer[idx]] = curr_coord
      curr_coord = (x + dx, y + dy)
    curr_dir = (-dy, dx)
  return
  

def get_coordinates(light_infos) :
  outer_layer = get_outer_layer(light_infos)
  side_length = len(outer_layer) // 4
  coordinates = dict()
  corner_id = -1
  for outer_light in outer_layer :
    if len(light_infos[outer_light]) == 2 :
      corner_id = outer_light
      break
  if EXTRA_CHECKS and corner_id == -1 :
    raise ValueError("get_coordinates() error : corner not found !")
  curr_li = light_infos.copy()
  curr_outer_layer = outer_layer
  curr_a = corner_id
  curr_b = next(iter(light_infos[corner_id]))
  curr_side_length = side_length
  curr_corner_coordinates = (0, 0)
  starting_dir = (1, 0)
  curr_ordered_layer = []
  while (curr_side_length > 1) :
    curr_ordered_layer = get_ordered_outer_layer(curr_li, curr_outer_layer, curr_a, curr_b)
    populate_layer_coordinates(coordinates, curr_ordered_layer, curr_corner_coordinates, starting_dir)
    curr_a, curr_b = get_next_corner_and_second_light_id(curr_li, curr_a, curr_b)
    curr_li = remove_outer_layer(curr_li)
    curr_outer_layer = get_outer_layer(curr_li)
    curr_side_length -= 2
    curr_corner_coordinates = (curr_corner_coordinates[0] + 1, curr_corner_coordinates[1] + 1)
  populate_layer_coordinates(coordinates, curr_ordered_layer, curr_corner_coordinates, starting_dir)
  return coordinates
  
ol = get_outer_layer(li)
ool = get_ordered_outer_layer(li, ol, 1060, 665)
coord = get_coordinates(tli)
coord = get_coordinates(li)

# Taken directly from the instructions
desired_x_1, desired_y_1 = (11, 20)
desired_x_2, desired_y_2 = (10, 22)
desired_x_3, desired_y_3 = (12, 20)
desired_x_1, desired_y_1 = (47, 30)
desired_x_2, desired_y_2 = (29, 59)
desired_x_3, desired_y_3 = (56, 35)
# Now it's time to do some math
desired_x_2026, desired_y_2026 = (-1, -1)

curr_x_1, curr_y_1 = coord[1]
curr_x_2, curr_y_2 = coord[2]
curr_x_3, curr_y_3 = coord[3]
curr_x_2026, curr_y_2026 = coord[7]
curr_x_2026, curr_y_2026 = coord[2026]

delta_curr_x_2_1, delta_curr_y_2_1 = curr_x_2 - curr_x_1, curr_y_2 - curr_y_1
delta_curr_x_3_1, delta_curr_y_3_1 = curr_x_3 - curr_x_1, curr_y_3 - curr_y_1
delta_curr_x_2026_1, delta_curr_y_2026_1 = curr_x_2026 - curr_x_1, curr_y_2026 - curr_y_1

delta_desired_x_2_1, delta_desired_y_2_1 = desired_x_2 - desired_x_1, desired_y_2 - desired_y_1
delta_desired_x_3_1, delta_desired_y_3_1 = desired_x_3 - desired_x_1, desired_y_3 - desired_y_1

# Linear equation to solve :
# alpha * delta_curr_2_1 + beta * delta_curr_3_1 = delta_curr_2026_1
# With :
# delta_B_A = P_B - P_A, where A and B are points, and P_A and P_B their coordinates
# Once we have that, we should have (well I think, at least) :
# desired_2026 = desired_1 + alpha * delta_desired_2_1 + beta * delta_desired_3_1

alpha = Fraction(delta_curr_y_3_1 * delta_curr_x_2026_1 - delta_curr_x_3_1 * delta_curr_y_2026_1,
                 delta_curr_y_3_1 * delta_curr_x_2_1 - delta_curr_x_3_1 * delta_curr_y_2_1)
beta = Fraction(delta_curr_y_2_1 * delta_curr_x_2026_1 - delta_curr_x_2_1 * delta_curr_y_2026_1,
                delta_curr_y_2_1 * delta_curr_x_3_1 - delta_curr_x_2_1 * delta_curr_y_3_1)

desired_x_2026 = desired_x_1 + alpha * delta_desired_x_2_1 + beta * delta_desired_x_3_1
desired_y_2026 = desired_y_1 + alpha * delta_desired_y_2_1 + beta * delta_desired_y_3_1

print(f"Coordinates for light number 2026 : ({desired_x_2026}, {desired_y_2026})")