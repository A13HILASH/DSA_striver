import sys 

class Sol:
 @staticmethod
 def intersect(n1:[int],n2:[int]) -> [int]:
  i, j = 0, 0
  res = []
  while i < len(n1) and j < len(n2):
    if n1[i] < n2[j]:
      i += 1
    elif n2[j] < n1[i]:
      j += 1
    else:
      if not res or res[-1] != n1[i]:
        res.append(n1[i])
      i += 1
      j += 1
  return res
  
if __name__=="__main__":
 lists = [[int(x) for x in arg.split(",") if x ] for arg in sys.argv[1:]]
 print(f" Intersection: {Sol.intersect(lists[0], lists[1])}")


