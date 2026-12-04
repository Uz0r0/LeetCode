# 3884 First Matching Character From Both Ends
# Runtime: 0ms
# Memory: 12.24MB

def firstMatchingIndex(s):
  n = len(s)

  for i in range((n + 1) // 2):
    if s[i] == s[n - i - 1]:
      return i 

  return -1