import sys

class Sol:
 @staticmethod
 def foursum(nums:list[list[int]], target) -> list[list[int]]:
   nums.sort()
   res = []
   for i in range(len(nums) - 3):
     if i > 0 and nums[i] == nums[i - 1]: continue
     for j in range(i + 1, len(nums) - 2):
       if j > i+1 and nums[j] == nums[j - 1]: continue
       left = j + 1
       right = len(nums) - 1
       while left < right:
        total = nums[i] + nums[j] + nums[left] + nums[right]
        if total < target: left += 1
        elif total > target: right -= 1
        else:
         res.append([nums[i],nums[j],nums[left],nums[right]])
         left += 1
         right -= 1
         while left < right and nums[left] == nums[left - 1]:
           left += 1
         while left < right and nums[right] == nums[right + 1]:
           right -= 1
   return res

if __name__=="__main__":
 target = int(sys.argv[1])
 nums = list(map(int,sys.argv[2:]))
 print(Sol.foursum(nums,target))
