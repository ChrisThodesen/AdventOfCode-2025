DIAL_MAX_COUNT = 100

def index_out_of_bounds(index):
  if index >= DIAL_MAX_COUNT:
    return True
  elif index < 0:
    return True
  return False

def wrap_dial(index):
  if index >= DIAL_MAX_COUNT:
    return index - DIAL_MAX_COUNT
  elif index < 0:
    return index + DIAL_MAX_COUNT
  return index

def turn_dial(index, turn):
  zero_counter = 0
  if turn < 0 and index == 0:
    zero_counter = -1
  
  index += turn
  
  while index_out_of_bounds(index):
    zero_counter += 1
    index = wrap_dial(index)
    if index == 0 and turn > 0:
      zero_counter -= 1
  
  if index == 0:
    zero_counter += 1
  
  return index, zero_counter

with open('input.txt') as f:
  lines = [line.strip() for line in f]

  index = 50
  total_count = 0

  for i,l in enumerate(lines):
    if l:
      turn = int(l[1:])
      if l[0] == 'L':
        turn = -turn
      
      index, count = turn_dial(index, turn)
      total_count += count

  print('The total times the dial passed or landed on 0 was: ',total_count)