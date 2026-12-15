# 728 Self Dividing Numbers
# Runtime: 7ms
# Memory: 11.98MB


def selfDividingNumbers(left, right):
  result = []

  while left <= right:
    num = left
    isSelfDividingNumber = True
    while num != 0:
      digit = num % 10
      num /= 10

      if digit == 0 or left % digit != 0:
        isSelfDividingNumber = False
        break

    if isSelfDividingNumber:
      result.append(left)

    left += 1

  return result
