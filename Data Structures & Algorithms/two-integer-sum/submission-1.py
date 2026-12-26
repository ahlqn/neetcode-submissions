class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = dict()
        for i in range(len(nums)):
            for key in seen:
                if (target - seen[key] == nums[i]):
                    return [key, i]
            if nums[i] not in seen:
                seen[i] = nums[i]