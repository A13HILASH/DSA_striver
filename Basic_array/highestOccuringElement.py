import sys

class Sol:
 @staticmethod
 def highest_occuring_element(nums:[int]) -> int:
  if not nums: return -1
  freq = {}
  maxfreq = 0
  res = nums[0]
  for num in nums:
   freq[num] = freq.get(num, 0) + 1
   currfreq = freq[num]
   if currfreq > maxfreq or (currfreq == maxfreq and num < res):
     maxfreq = currfreq
     ans = num
  return ans

if __name__=="__main__":
 input = list(map(int, sys.argv[1:]))
 print(f"Highest frequency element: {Sol.highest_occuring_element(input)}")
