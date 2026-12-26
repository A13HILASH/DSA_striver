import sys

class Sol:
 @staticmethod
 def max_consec_one(input:[int]) -> int:
   currcount = 0
   maxcount = 0 
   for val in input:
     if val == 1:
       currcount += 1
       maxcount = max(currcount, maxcount)
     else:
       currcount = 0
   return maxcount

if __name__=="__main__":
 input = list(map(int, sys.argv[1:]))
 print(f"Max consecutive ones: {Sol.max_consec_one(input)}")
