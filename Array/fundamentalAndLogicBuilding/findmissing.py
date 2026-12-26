import sys

class Sol: 
 @staticmethod
 def find_missing(nums:[int]) -> int:
  n = len(nums)
  result = n
  for i in range(n):
   result = result ^ i ^ nums[i]
  return result

if __name__=="__main__":
 nums = list(map(int,sys.argv[1:]))
 print(f"Missing num: {Sol.find_missing(nums)}")

