import sys

class Sol:
 @staticmethod
 def rotleft(arr:[int], k:int) -> [int]:
  n = len(arr)
  k = k % n

  arr = arr[::-1]
  
  left, right = 0, k-1
  while left < right:
    arr[left], arr[right] = arr[right], arr[left]
    left += 1
    right -= 1
 
  left, right = k, n - 1
  while left < right:
    arr[left], arr[right] = arr[right], arr[left]
    left += 1
    right -= 1
  
  
  return arr

if __name__=="__main__":
 k = int(sys.argv[1])
 arr = list(map(int, sys.argv[2:]))
 print(f"Right rotated array by {k}: {Sol.rotleft(arr, k)}") 
