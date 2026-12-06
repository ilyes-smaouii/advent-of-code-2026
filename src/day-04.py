import sys
import os
sys.path.append(os.path.abspath("../lib/py-common"))
import helpers as hlp

filename = "../inputs/day-04.txt"
input_lines = hlp.get_file_content_as_lines(filename)
test_input = """rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???"""
test_lines = hlp.raw_to_lines(test_input)

colors = "roygbv"
undef = "?"

def has_cycle(line, n) :
  ll = len(line)
  cycle_colors = dict()
  for i in range(ll) :
    if line[i] in colors :
      if (i%n) in cycle_colors and cycle_colors[i%n] != line[i] :
          return False
      else :
        cycle_colors[i%n] = line[i]
  return True

def find_shorted_cycle(line) :
  ll = len(line)
  for i in range(1, ll) :
    if has_cycle(line, i) :
      return i
  return ll

def find_required_instructions(lines) :
  res = 0
  for l in lines :
    res += find_shorted_cycle(l)
  return res

print(f"Required number of instructions : {find_required_instructions(input_lines)}")

## PART 2

test_input_2 = "rro???g?g?????r???????g???yy?v?o???vb?g???y??v?or????r?o????????r??v?r"
input_lines_2 = "".join(input_lines)

print(f"Required number of instructions for part 2 : {find_shorted_cycle(input_lines_2)}")