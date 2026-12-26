import sys
import ast

class Sol:
    @staticmethod
    def maxprod(nums:list[int]) -> int:
        prefix = 1
        suffix = 1
        n = len(nums) - 1
        maxx = float('-inf')
        for i in range(len(nums)):
            if prefix == 0: prefix = 1
            if suffix == 0: suffix = 1
            prefix *= nums[i]
            suffix *= nums[n-i]
            maxx = max(maxx, suffix, prefix)
        return maxx

if __name__=="__main__":
 nums = ast.literal_eval(sys.argv[1])
 print(Sol.maxprod(nums))
