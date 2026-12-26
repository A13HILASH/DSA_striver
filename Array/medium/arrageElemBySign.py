import sys 

class Sol:
 @staticmethod
 def arrange(nums:[int]) -> [int]:
   posIndex = 0
   negIndex = 1
   res = [0] * len(nums)
   for val in nums:
    if val > 0:
     res[posIndex] = val
     posIndex += 2
    else:
     res[negIndex] = val
     negIndex +=2
   return res
   
   
if __name__=="__main__":
 nums = list(map(int, sys.argv[1:]))
 print(Sol.arrange(nums)) 
