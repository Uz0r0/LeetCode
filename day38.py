# 500 Keyboard Row
# Runtime: 0ms
# Memory: 12.18MB

def findWords(words):
  line1, line2, line3 = set('qwertyuiop'), set('asdfghjkl'), set('zxcvbnm')
  ret = []
  for word in words:
    w = set(word.lower())
    if w <= line1 or w <= line2 or w <= line3:
      ret.append(word)
  return ret