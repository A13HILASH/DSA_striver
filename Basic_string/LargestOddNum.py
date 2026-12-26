import sys

class Sol:
 @staticmethod
 def largest_odd_no(num: str) -> str:
  for i in range(len(num)-1, -1, -1):
   if int(num[i]) & 1:
     return num[0:i+1]

  return ""

if __name__=="__main__":
 input = sys.argv[1]
 print(f"Largest odd number: {Sol.largest_odd_no(input)}")
