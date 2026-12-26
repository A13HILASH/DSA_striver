import ast
import sys

class Sol:
    @staticmethod
    def ms(nums:list[int], left:int, right:int):
        if left >= right: return
        mid = (left + right) // 2
        Sol.ms(nums, left, mid)
        Sol.ms(nums, mid + 1, right)
        Sol.merge(nums, left, mid, right)
        return nums
    @staticmethod
    def merge(nums:list[int], low:int, mid:int, end:int):
        temp = []
        left = low
        right = mid + 1
        while left <= mid and right <= end:
            if nums[left] <= nums[right]:
                temp.append(nums[left])
                left += 1
            else:
                temp.append(nums[right])
                right += 1
        while left <= mid:
            temp.append(nums[left])
            left += 1
        while right <= end:
            temp.append(nums[right])
            right += 1
        nums[low: end + 1] = temp

if __name__=="__main__":
    nums = ast.literal_eval(sys.argv[1])
    left, right = 0, len(nums) - 1
    print(Sol.ms(nums, left, right))
