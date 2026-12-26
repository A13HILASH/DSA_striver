import sys

class Sol:
 @staticmethod
 def sortchFreq(word:str) -> str:
  n = len(word)
  uniqchar = []
  charfreq = {}
  for char in word:
    if char not in charfreq:
      uniqchar.append(char)
    charfreq[char] = charfreq.get(char, 0) + 1
  buckets = [ [] for _ in range(n+1) ]
  for char in uniqchar:
   count = charfreq[char]
   buckets[count].append(char)
  result = []
  for count in range(n, 0, -1):
   for char in buckets[count]:
    result.append(char * count)
  return "".join(result)

if __name__=="__main__":
 input = sys.argv[1]
 print(f"Sorted by frequeny: {Sol.sortchFreq(input)}")
