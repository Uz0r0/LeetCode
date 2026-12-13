# 1844 Replace All Digits with Characters
# Runtime: 0ms
# Memory: 12.20MB

def replaceDigits(s):
  chars = list(s)

  for i in range(1, len(chars), 2):
    chars[i] = chr(ord(chars[i - 1]) + int(chars[i]))

  return "".join(chars)
