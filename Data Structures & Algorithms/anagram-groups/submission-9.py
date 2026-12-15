class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        hashmap = {}

        for i in range(len(strs)):
            key = tuple(sorted(strs[i]))
            hashmap[key] = hashmap.get(key, []) + [strs[i]]
        
        res = []

        for val in hashmap:
            res.append(hashmap[val])
        
        return res