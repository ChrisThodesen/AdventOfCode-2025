DIAL_MAX_COUNT = 100

def turn_dial(currentIndex, turn):
  
  counter = 0
  currentIndex += turn
  currentIndex %= DIAL_MAX_COUNT

  return currentIndex

with open('input.txt') as f:
  lines = [line.strip() for line in f]

  index = 50
  total_count = 0

  for i,l in enumerate(lines):
    if l:
      turn = int(l[1:])
      if l[0] == 'R':
        index = turn_dial(index,turn)
      elif l[0] == 'L':
        index = turn_dial(index,-turn)

      if index == 0:
        total_count += 1

  print('The total times the dial ended on 0 was: ',total_count)