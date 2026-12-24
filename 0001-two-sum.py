class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        appeared = {}
        for i in range(len(nums)):
            secondnumber = target - nums[i]
            if secondnumber in appeared:
                return [i, appeared[secondnumber]]
            appeared[nums[i]] = i