import sys
import ast

class Sol:
 @staticmethod
 def rotate(mat:list[list[int]]) -> list[list[int]]:
   row = len(mat)
   col = len(mat[0]) - 1
   #Transpose
   for i in range(row):
     for j in range(i+1, row):
       mat[i][j], mat[j][i] = mat[j][i], mat[i][j]
   #Reverse each row
   for i in range(row):
    left = 0
    right = col
    while left < right:
      mat[i][left], mat[i][right] = mat[i][right], mat[i][left]
      left += 1
      right -= 1
   return mat

if __name__=="__main__":
 matrix = ast.literal_eval(sys.argv[1])
 print(Sol.rotate(matrix)) 
