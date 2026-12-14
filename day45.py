# 338 Counting Bits
# Runtime: 7ms
# Memory: 17.43MB

def countBits(n):
  dp = [0] * (n + 1)
  sub = 1

  for i in range(1, n + 1):
    if sub * 2 == i:
      sub = i
            
    dp[i] = dp[i - sub] + 1
        
  return dp
