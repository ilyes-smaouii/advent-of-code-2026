import sys
import os
sys.path.append(os.path.abspath("../lib/py-common"))
import helpers as hlp

input_str = hlp.get_file_content_raw("../inputs/day-02.txt")
test_input = """roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv"""

colors = "roygbv"
colors_index = {c:i for i, c in enumerate(colors)}

def get_next_distance(current_color, next_color):
  current_index = colors_index[current_color]
  next_index = colors_index[next_color]
  return -((current_index - next_index) % len(colors)) + len(colors)

def total_distance(program_str) :
  current_color = colors[0]
  total_distance = 0
  for next_color in program_str:
    total_distance += get_next_distance(current_color, next_color)
    current_color = next_color
  return total_distance

print("Total distance for input : " + str(total_distance(input_str)))

# PART 2

colors_aux = colors[0] + colors[:0:-1]

def get_rearranged(program_str):
  colors_count = {c:0 for c in colors_aux}
  for c in program_str:
    colors_count[c] += 1
  rearranged_str = ""
  for c in colors_aux:
    rearranged_str += c * colors_count[c]
  return rearranged_str

print("Rearranged string for input : " + get_rearranged(input_str))

new_distance = total_distance(get_rearranged(input_str))

print("Total distance for rearranged input : " + str(new_distance))