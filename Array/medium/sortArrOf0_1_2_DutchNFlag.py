import sys

class Sol:
 @staticmethod
 def dutch(nums:list[int]) -> list[int]:
  left = 0
  curr = 0
  right = len(nums) - 1
  while curr <= right:
    if nums[curr] == 0:
      nums[left], nums[curr] = nums[curr], nums[left]
      curr += 1
      left += 1
    elif nums[curr] == 1:
      curr += 1
    else:
      nums[right], nums[curr] = nums[curr], nums[right]
      right -= 1
      curr += 1
  return nums

if __name__=="__main__":
 nums = list(map(int,sys.argv[1:]))
 print(Sol.dutch(nums))
