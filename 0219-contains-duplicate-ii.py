class Solution:
    def containsNearbyDuplicate(self, nums: list[int], k: int) -> bool:
        indexes = {}
        for i in range(len(nums)):
            if nums[i] in indexes:
                indexes[nums[i]].append(i)
            else:
                indexes[nums[i]] = [i]
                
        for i in list(indexes.keys()):
            if len(indexes[i]) <= 1:
                del indexes[i]
        
        for i in indexes:
            for j in range(len(indexes[i]) - 1):
                if abs(indexes[i][j] - indexes[i][j + 1]) <= k:
                    return True
        return False