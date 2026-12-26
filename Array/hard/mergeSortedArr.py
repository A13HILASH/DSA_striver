import ast
import sys

class Sol:
    @staticmethod
    def merge(nums1:list[int], nums2:list[int], m:int, n:int) -> list[int]:
        k = m + n - 1
        m = m - 1
        n = n - 1
        while m >= 0 and n >= 0:
            if nums1[m] > nums2[n]:
                nums1[k] = nums1[m]
                k -= 1
                m -= 1
            else:
                nums1[k] = nums2[n]
                k -= 1
                n -= 1
        while n >= 0:
            nums1[k] = nums2[n]
            k -= 1
            n -= 1
        return nums1

if __name__=="__main__":
 nums1, nums2, m, n = map(ast.literal_eval, (sys.argv[1:5]))
 print(Sol.merge(nums1, nums2, m, n))
