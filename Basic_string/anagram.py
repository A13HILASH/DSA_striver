import sys

class Sol:
 @staticmethod
 def anagram(s:str, t:str) -> bool:
  if len(s) != len(t): return False
  chcount = {}
  for i in range(0, len(s)):
   chcount[s[i]] = chcount.get(s[i], 0) + 1
   chcount[t[i]] = chcount.get(t[i], 0) - 1
  for count in chcount:
   if chcount[count] != 0: return False
  return True

if __name__=="__main__":
 source, target = map(str, sys.argv[1:])
 print(f"Strings are anagram: {Sol.anagram(source,target)}")
