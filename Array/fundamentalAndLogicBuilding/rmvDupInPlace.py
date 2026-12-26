import sys

class Sol:
 @staticmethod
 def rmdup(arr:[int]) -> tuple[int, list[int]]:
  k = 1
  for i in range(len(arr)-1):
   if arr[i] != arr[i+1]:
     arr[k] = arr[i+1]
     k += 1
  return k, arr[:k]

if __name__=="__main__":

 arr = list(map(int, sys.argv[1:]))
 k, arr =Sol.rmdup(arr)
 print(k, arr)
