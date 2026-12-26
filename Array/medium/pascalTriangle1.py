import sys

class Sol:
 @staticmethod
 def pascal_1(n:int) -> list[list[int]]:
   res = []
   for i in range(n):
     row =[] 
     for j in range(i+1):
       if j == 0 or j== i:
         row.append(1)
       else:
         row.append(res[i-1][j-1] + res[i-1][j])
     res.append(row)
   return res
   
if __name__=="__main__":
 n =  int(sys.argv[1])
 print(Sol.pascal_1(n))
