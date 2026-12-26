import sys

class Sol:
 @staticmethod
 def majority(nums:[int]) -> int:
   count = 0
   candidate = None
   for val in nums:
     if count == 0:
       candidate = val
     if candidate == val:
        count += 1
     else:
        count -= 1
   actualCount = 0
   for val in nums:
     if val == candidate:
       actualCount += 1
   if actualCount > len(nums) // 2:
     return candidate
   return None

if __name__=="__main__":
  nums = list(map(int, sys.argv[1:]))
  print(f"Majority element: {Sol.majority(nums)}")
  
