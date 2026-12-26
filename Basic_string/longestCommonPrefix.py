import sys

class Sol:
 @staticmethod
 def longest_common_prefix(input:[str]) -> str:
  prefix = input[0]
  preflen = len(prefix)
  for word in input[1:]:
   while prefix != word[0:preflen]:
    preflen -= 1
    if preflen == 0: return ""
    prefix = prefix[0:preflen]
  return prefix

if __name__ == "__main__":
  input =list(map(str,sys.argv[1:]))
  print(f"Longest Common Prefix: {Sol.longest_common_prefix(input)}")
 
