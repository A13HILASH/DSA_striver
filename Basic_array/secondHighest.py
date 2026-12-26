import sys

class Sol:
 @staticmethod
 def second_highest_freq(nums: [int]) -> int:
  if len(nums) <  2: return -1
  freq = {}
  for num in nums:
   freq[num] = freq.get(num, 0) + 1
  ans = nums[0]
  secans = nums[0]
  maxfreq = 0
  secmaxfreq = 0
  for num, currfreq in freq.items():
   if currfreq > maxfreq or (currfreq == maxfreq and num < ans):
     secmaxfreq = maxfreq
     secans = ans
     maxfreq = currfreq
     ans = num
   elif (currfreq > secmaxfreq and currfreq < maxfreq) or (currfreq == secmaxfreq and num < secans):
     secmaxfreq = currfreq
     secans = num
  return secans

if __name__ == "__main__":
 input = list(map(int, sys.argv[1:]))
 print(f"Second highest frequent element: {Sol.second_highest_freq(input)}")
