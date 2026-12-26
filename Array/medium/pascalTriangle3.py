import sys

class Sol:
 @staticmethod
 def pascal_3(row:int,col:int) -> int:
   n = row - 1
   c = col -1
   c = min(c, n - c)
   res = 1
   for i in range(c):
     res = res*(n-i)//(i + 1)
   return res

if __name__=="__main__":
 row, col = map(int, sys.argv[1:3])
 print(Sol.pascal_3(row,col))
