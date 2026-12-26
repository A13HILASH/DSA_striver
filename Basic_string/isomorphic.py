import sys

class Sol:
 @staticmethod
 def isomorphic(source, target) -> bool:
  if len(source) != len(target): return False
  sTot = {}
  tTos = {}
  for i in range(0,len(source)):
   a = source[i]
   b = target[i]
   if a in sTot and sTot[a] != b: return False
   if b in tTos and tTos[b] != a: return False
   sTot[a] = b
   tTos[b]= a
  return True

if __name__=="__main__":
 source, target = map(str,sys.argv[1:])
 print(f"Isomarphic strings: {Sol.isomorphic(source, target)}")
   
