# 476 Number Complement
# Runtime: 1ms
# Memory: 12.12MB


def findComplement(num):
  num = format(num, "b")
  ans = []

  for i in range(len(num)):
    if num[i] == "0":
      ans.append("1")
    else:
      ans.append("0")

  return int("".join(ans), 2)
