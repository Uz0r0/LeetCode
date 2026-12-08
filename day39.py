# 414 Third Maximum Number
# Runtime: 2ms
# Memory: 12.71MB

def thirdMax(nums):
  f = s = t = None
  for n in nums:
    if n == f or n == s or n == t:
      continue
    elif f is None or n > f:
      t = s
      s = f
      f = n
    elif s is None or n > s:
      t = s
      s = n
    elif t is None or n > t:
      t = n

  if t is None:
    return f
  else:
    return t
