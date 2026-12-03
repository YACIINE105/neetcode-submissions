class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        hashmap = {}
        sorted_strs = ["".join(sorted(item)) for item in strs]
        for idx, item in enumerate(sorted_strs):
            if item in hashmap:
                hashmap[item].append(strs[idx])
            else:
                hashmap[item] = [strs[idx]]

        return list(hashmap.values())
