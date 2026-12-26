import sys

class Sol:
 @staticmethod
 def revstr(inp: str) -> str:
   inp = list(inp)
   left = 0
   right = len(inp) - 1
   while left < right:
     inp[left], inp[right] = inp[right], inp[left]
     left += 1
     right -= 1
   return "".join(inp)

if __name__=="__main__":
 input = sys.argv[1]
 print(f"Reversed: {Sol.revstr(input)}")
