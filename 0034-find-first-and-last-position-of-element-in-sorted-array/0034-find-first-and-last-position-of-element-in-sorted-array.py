class Solution(object):
    def searchRange(self, nums, target):
        low = 0
        high = len(nums)
        result = []


        while low < high:
            mid = low + (high - low) // 2
            if nums[mid] >= target:
                high = mid
            else:
                low = mid + 1
        result.append(low)
        first = low

        low = 0
        high = len(nums)

        while low < high:
            mid = low +(high - low) // 2
            if nums[mid] > target:
                high = mid
            else:
                low = mid + 1
        result.append(low - 1)

        if first  == len(nums) or target != nums[first]:
            return [-1, -1]

        return result
