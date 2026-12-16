# 1051 Height Checker
# Runtime: 0ms
# Memory: 12.16MB

def heightChecker(heights):
  sor = sorted(heights)
  count = 0
  for i in range(len(heights)):
    if heights[i] != sor[i]:
      count += 1
  return count
