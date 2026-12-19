# 2591 Distribute Money to Maximum Children
# Runtime: 6ms
# Memory: 12.09MB

def distMoney(money, children):
  count = 0

  if money < children:
    return -1
  if money > children * 8:
    return children - 1

  while money > 0 and money - 8 >= children - 1:
    count += 1
    money -= 8
    children -= 1

  if money == 4 and children == 1:
    count -= 1

  return count
