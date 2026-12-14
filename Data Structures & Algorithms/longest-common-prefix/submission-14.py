class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        for letter in range(len(strs[0])):
            for word in strs:
                if len(word) == letter or word[letter] != strs[0][letter]:
                    return strs[0][:letter]
        return strs[0]