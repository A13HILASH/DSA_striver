import sys
import ast

class Sol:
 @staticmethod
 def maxsub(nums:list[int]) -> list[int]:
  sum = 0
  maxsum = nums[0]
  start = end = tempStart = 0

  for i in range(len(nums)):
   if sum < 0:
     sum = 0
     tempStart = i
   sum += nums[i]
   if sum > maxsum:
    maxsum = sum
    start = tempStart
    end = i
  return nums[start: end+1]

if __name__=="__main__":
 nums = ast.literal_eval(sys.argv[1])
 print(Sol.maxsub(nums))
