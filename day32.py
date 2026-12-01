# 389 Find the Difference
# Runtime: 1ms
# Memory: 12.03MB

def findTheDifference(s, t):
  ans = 0

  for i in s:
    ans ^= ord(i)

  for j in t:
    ans ^= ord(j)

  return chr(ans)