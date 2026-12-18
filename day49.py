# 657 Robot Return to Origin
# Runtime: 20ms
# Memory: 12.19MB


def judgeCircle(moves):
  y, x = 0, 0

  for move in moves:
    if move == "U":
      y += 1
    elif move == "D":
      y -= 1
    elif move == "L":
      x -= 1
    else:
      x += 1

  return y == 0 and x == 0
