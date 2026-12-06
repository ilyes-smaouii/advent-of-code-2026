import sys
import os
sys.path.append(os.path.abspath("../lib/py-common"))
import helpers as hlp

filename = "../inputs/day-05.txt"
input = hlp.get_file_content_raw(filename)
test_input = """[9] [*9] [/2] [1->9] [oct] [bksp]"""

def get_buttons(buttons_str) :
  buttons = []
  for button_str in buttons_str.split(" ") :
    buttons.append(button_str)
  return buttons


def apply_button(button_str, number) :
  if button_str.find("->") != -1 :
    a_str, b_str = button_str.split("->")
    a = a_str[1:]
    b = b_str[:-1]
    return int(str(number).replace(a, b))
  elif button_str.startswith("[*") :
    mul = int(button_str[2:-1])
    return number*mul
  elif button_str.startswith("[/") :
    div = int(button_str[2:-1])
    return number//div
  elif button_str == "[oct]" :
    oct_str = oct(number)[2:]
    return int(oct_str)
  elif button_str == "[bksp]" :
    return number//10
  elif button_str[1:-1].isdigit() :
    return number*10 + ord(button_str[1])-ord('0')
  else:
    raise ValueError(f"Unknown button : {button_str}")

def get_next_possible_states(current_states, buttons) :
  next_states = current_states.copy()
  for state in current_states :
    for button in buttons :
      next_states.add(apply_button(button, state))
  return next_states

res = 0
states = {0}
bt = get_buttons(input)
for i in range(3) :
  states = get_next_possible_states(states, bt)

print(f"Sum of all possible states after 3 button presses : {sum(states)}")

## PART 2

def apply_button_limited(button_str, number) :
  tentative_res = apply_button(button_str, number)
  if tentative_res > 9999 :
    return number
  return tentative_res

def get_next_possible_states_limited(current_states, buttons) :
  next_states = current_states.copy()
  for state in current_states :
    for button in buttons :
      next_states.add(apply_button_limited(button, state))
  return next_states

res_p2 = 0
states_p2 = {0}
prev_len = -1
while len(states_p2) != prev_len :
  prev_len = len(states_p2)
  states_p2 = get_next_possible_states_limited(states_p2, bt)

print(f"Sum of all possible states after any number of button presses : {sum(states_p2)}")