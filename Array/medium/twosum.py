import sys

class Sol:
 @staticmethod
 def twosum(nums:list[int], target) -> list[int]:
  map = {}
  for i in range(len(nums)):
   comp = target - nums[i]
   if comp in map:
     return [map[comp], i]
   map[nums[i]] = i
   
if __name__=="__main__":
 tar = int(sys.argv[1])
 nums = list(map(int, sys.argv[2:]))
 print(Sol.twosum(nums,tar ))
