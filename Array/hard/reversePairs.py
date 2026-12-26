import ast
import sys
class Sol:
    @staticmethod
    def ms(nums:list[int], left:int, right:int):
        if left >= right: return 0
        count = 0
        mid = (left + right) // 2
        count += Sol.ms(nums, left, mid)
        count += Sol.ms(nums, mid + 1, right)
        count += Sol.countpairs(nums, left, mid, right)
        Sol.merge(nums, left, mid, right)
        return count

    @staticmethod
    def countpairs(nums:list[int], left:int, mid:int, right:int):
        count = 0
        j = mid + 1
        for i in range(left, mid + 1):
            while j <= right and nums[i] > 2 * nums[j]:
                j += 1
            count += (j - (mid + 1))
        return count
         
    @staticmethod
    def merge(nums:list[int], low:int, mid:int, end:int):
        count = 0
        temp = []
        left = low
        right = mid + 1
        while left <= mid and right <= end:
            if nums[left] <= nums[right]:
                temp.append(nums[left])
                left += 1
            else:
                temp.append(nums[right])
                count += (mid - left) +  1
                right += 1
        while left <= mid:
            temp.append(nums[left])
            left += 1
        while right <= end:
            temp.append(nums[right])
            right += 1
        nums[low: end + 1] = temp
        return count
if __name__=="__main__":
    nums = ast.literal_eval(sys.argv[1])
    left, right = 0, len(nums) - 1
    print(Sol.ms(nums, left, right))
    print(nums)
