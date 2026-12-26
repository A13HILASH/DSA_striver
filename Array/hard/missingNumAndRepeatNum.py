import sys
import ast

class Sol:
    @staticmethod
    def misrep(nums:list[int]) -> list[int]:
        n = len(nums)
        sn = (n * (n + 1)) // 2
        s2n = (n * (n + 1) * (2 * n + 1)) // 6

        s = 0
        s2 = 0
        for i in range(n):
            s += nums[i]
            s2 += nums[i] * nums[i]

        val1 = s - sn # x - y
        val2 = s2 - s2n # x2 - y2
        val2 = val2 // val1 # x + y
        x = (val1 + val2) // 2 # repeating
        y = x - val1 # missing
        return[x, y]

if __name__=="__main__":
 nums = ast.literal_eval(sys.argv[1])
 print(Sol.misrep(nums))
