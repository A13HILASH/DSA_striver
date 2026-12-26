import sys

class Sol:
 @staticmethod
 def nxtperm(nums:list[int]) -> list[int]:
  i = len(nums) - 2
  while i >= 0 and nums[i] >= nums[i + 1]: i -= 1
  if i >= 0:
   j = len(nums) - 1
   while nums[j] <= nums[i]:
     j -= 1
   nums[i],nums[j] = nums[j], nums[i]
  left = i + 1
  right = len(nums) - 1
  while left < right:
    nums[left], nums[right] = nums[right], nums[left]
    left += 1
    right -= 1
  return nums
if __name__=="__main__":
 nums =list(map(int,sys.argv[1:]))
 print(Sol.nxtperm(nums))
