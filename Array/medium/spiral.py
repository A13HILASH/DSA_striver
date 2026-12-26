import sys
import ast

class Sol:
 @staticmethod
 def spiralmat(mat:list[list[int]]) -> list[int]:
  top, bottom = 0, len(mat) - 1
  left, right = 0, len(mat[0]) -1
  res = []
  while top <= bottom and left <= right:
    # 1. Left -> Right along top row
    for col in range(left, right + 1):
      res.append(mat[top][col])
    top += 1
    # 2. Top -> Bottom along right column
    for row in range(top, bottom + 1):
      res.append(mat[row][right])
    right -= 1
    # 3. Right -> Left along bottom row (if a row remains)
    if top <= bottom:
      for col in range(right, left - 1, -1):
        res.append(mat[bottom][col])
      bottom -= 1
    # 4. Bottom -> Top along left column (if a column remains)
    if left <= right:
      for row in range(bottom, top -1, -1):
       res.append(mat[row][left])
      left += 1
  return res

if __name__=="__main__":
 matrix = ast.literal_eval(sys.argv[1])
 print(f"Spiral:{Sol.spiralmat(matrix)}") 
