class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        already_appeared = set()
        for i in nums:
            if i in already_appeared:
                return True
            already_appeared.add(i)
        return False