import sys

class Sol:
 @staticmethod
 def moveZero(nums:[int]) -> [int]:
  k = 0
  for i in range(len(nums)):
   if nums[i] != 0:
     nums[k] = nums[i]
     if k != i:
      nums[i] = 0
     k += 1
  return nums

if __name__=="__main__":
 arr = list(map(int, sys.argv[1:]))
 print(Sol.moveZero(arr))
  
