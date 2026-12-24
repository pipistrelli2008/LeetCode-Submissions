class Solution:
    def romanToInt(self, s: str) -> int:
        RomanLetters = {
        'I' : 1,
        'V' : 5,
        'X' : 10,
        'L' : 50,
        'C' : 100,
        'D' : 500,
        'M' : 1000
    }
    
        keys = list(RomanLetters)
        output = 0
        for i in range(len(s)):
            if i != len(s) - 1 and s[i] != 'M':
                for j in range(len(keys)):
                    if keys[j] == s[i]:
                        keyindex = j
                if keyindex % 2 == 0 and s[i + 1] in (keys[keyindex + 1], keys[keyindex + 2]):
                    output -= 2 * RomanLetters[keys[keyindex]]
            output += RomanLetters[s[i]]
        return output