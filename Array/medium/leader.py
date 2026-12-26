import sys

class Sol:
 @staticmethod
 def leader(nums:[int]) -> [int]:
  leaders = [nums[-1]]
  maxr = nums[-1]
  for i in range(len(nums)-2, -1, -1):
    if nums[i] > maxr:
      leaders.append(nums[i])
      maxr = nums[i]
  return leaders[::-1]

if __name__=="__main__":
  nums = list(map(int, sys.argv[1:]))
  print(f"Leaders: {Sol.leader(nums)}")
