# 326 Power of Four
# Runtime: 2ms
# Memory: 12.05MB

def isPowerOfFour(n):
  if n <= 0:
    return False

  while n % 4 == 0:
    n = n // 4

  return n == 1