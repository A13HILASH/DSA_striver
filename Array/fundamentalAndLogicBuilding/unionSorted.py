import sys

class Sol:
 @staticmethod
 def union(nums1:[int], nums2:[int]) -> [int]:
  i = 0
  j = 0
  union = []
  while i < len(nums1) and j < len(nums2):
   if nums1[i] < nums2[j]:
     if not union or union[-1] != nums1[i]:
       union.append(nums1[i])
     i += 1
   elif nums2[j] < nums1[i]:
     if not union or union[-1] != nums2[j]:
       union.append(nums2[j])
     j += 1
   else:
     if not union or union[-1] != nums1[i]:
       union.append(nums1[i])
     i += 1
     j += 1
     
  while i < len(nums1):
    if union[-1] != nums1[i]:
      union.append(nums1[i])
    i += 1
  while j < len(nums2):
    if union[-1] != nums2[j]:
      union.append(nums2[j])
    j += 1
  return union

if __name__=="__main__":
 lists = [[int(x) for x in arg.split(",") if x ] for arg in sys.argv[1:]]
 print(f" Union: {Sol.union(lists[0], lists[1])}")
