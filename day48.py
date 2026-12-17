# 455 Assign Cookies
# Runtime: 28ms
# Memory: 13.79MB

def findContentChildren(g, s):
  g.sort()
  s.sort()
  child = 0
  for cookie in s:
    if child < len(g) and cookie >= g[child]:
      child += 1
  return child
