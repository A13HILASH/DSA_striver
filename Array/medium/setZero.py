import sys
import ast

class Sol:
 @staticmethod
 def setzero(mat:list[list[int]]) -> list[list[int]]:
   row = len(mat)
   col = len(mat[0])
   firstRow = False
   firstCol = False
   #check if first row has zero
   for i in range(row):
     if mat[0][i] == 0:
       firstRow = True
   #check if first col has zero
   for i in range(col):
     if mat[i][0] == 0:
       firstCol = True
   #Use first row and col as memory to mark if rest of row and col has zero
   for i in range(1,row):
    for j in range(1,col):
      if mat[i][j] == 0:
        mat[i][0] = 0
        mat[0][j] = 0
   #set marked rows and col to zero
   for i in range(1, row):
     for j in range(1, col):
       if mat[i][0] == 0 or mat[0][j] == 0:
          mat[i][j] = 0
   #set first row to zero if initially row had zero
   if firstRow:
    for i in range(row):
     mat[0][i] = 0
   #set forst col to zero if initially it had zero
   if firstCol:
    for i in range(col):
      mat[i][0] = 0
   return mat
if __name__=="__main__":
 matrix = ast.literal_eval(sys.argv[1])
 print(Sol.setzero(matrix))
