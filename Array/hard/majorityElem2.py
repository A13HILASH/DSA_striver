import sys
import ast

class Sol:
 @staticmethod
 def majority(nums:list[int]) -> list[int]:
  candidate1 = None
  candidate2 = None 
  count1 = 0
  count2 = 0
  for val in nums:
   if val == candidate1: count1 += 1
   elif val == candidate2: count2 += 1
   elif count1 == 0:
     candidate1 = val
     count1 = 1
   elif count2 == 0:
     candidate2 = val
     count2 = 1
   else:
     count1 -= 1
     count2 -= 1
  actualcount1 = 0
  actualcount2 = 0
  for val in nums:
    if val == candidate1: actualcount1 += 1
    elif val == candidate2: actualcount2 += 1
  n = len(nums) // 3
  res = []
  if actualcount1 > n: res.append(candidate1)
  if actualcount2 > n: res.append(candidate2)
  return res

if __name__=="__main__":
 nums = ast.literal_eval(sys.argv[1])
 print(Sol.majority(nums))
