class Solution:
    def search(self, nums: List[int], target: int) -> int:
        lo, hi = 0, len(nums) - 1
        mid = (hi - lo) // 2
        while not (lo > hi):
            if nums[mid] == target:
                return mid
            elif nums[mid] < target:
                lo = mid + 1
                mid = ((hi - lo) // 2) + lo
            else:
                hi = mid - 1
                mid = ((hi - lo) // 2) + lo
        return -1