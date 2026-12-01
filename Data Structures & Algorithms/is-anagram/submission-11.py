class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        if len(s) != len(t):
            return False
        
        hashmap_s = {}
        hashmap_t = {}
        
        for letter in s:
            hashmap_s[letter] = hashmap_s.get(letter, 0) + 1

        for letter in t:
            hashmap_t[letter] = hashmap_t.get(letter, 0) + 1


        if hashmap_s == hashmap_t:
            return True
        
        
        
        return False