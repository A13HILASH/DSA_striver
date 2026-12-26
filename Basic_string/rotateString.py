import sys

class Sol:
 @staticmethod
 def rotatestr(source:str, target:str) -> bool:
  n = len(source)
  if n != len(target): return False
  double = source + source
  for i in range(0, n):
   match = True
   for j in range(0, n):
    if double[i+j] != target[j]:
      match = False
      break
   if match: return True
  return False

if __name__=="__main__":
 source, target = map(str, sys.argv[1:])
 print(f"Target in Source after rotation: {Sol.rotatestr(source, target)}")

