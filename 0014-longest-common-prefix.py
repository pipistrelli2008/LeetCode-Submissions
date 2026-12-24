class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        output = ''
        sorted_strs = sorted(strs, key=len)
        
        for letter in range(len(sorted_strs[0])):
            for string in range(len(strs)):
                if strs[string][letter] != sorted_strs[0][letter]:
                    return output
            output += sorted_strs[0][letter]
        return output