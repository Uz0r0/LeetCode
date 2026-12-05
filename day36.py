# 448 Find All Numbers Disappeared in an Array
# Runtime: 126ms
# Memory: 28.99MB

def findDisappearedNumbers(nums):
  for i in range(len(nums)):
    t = abs(nums[i]) - 1
    if nums[t] > 0:
      nums[t] *= -1
            
  return [x + 1 for x in range(len(nums)) if nums[x] > 0]