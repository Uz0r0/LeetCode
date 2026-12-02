# 326 Power of Three
# Runtime: 21ms
# Memory: 12.21MB

def isPowerOfThree(n):
  if n <= 0:
    return False

  while n % 3 == 0:
    n = n // 3

  return n == 1