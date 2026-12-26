import sys

class Sol:
 @staticmethod
 def pascal_2(row:int) -> list[int]:
   ans = 1
   res = []
   res.append(ans)
   for col in range(1,row):
     ans = ans * (row - col)
     ans = ans // col
     res.append(ans)
   return res

if __name__=="__main__":
 row = int(sys.argv[1])
 print(Sol.pascal_2(row))
