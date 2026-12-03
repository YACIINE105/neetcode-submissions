class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hashmap = {}

        for item in nums:
            if item in hashmap:
                hashmap[item].append(item)

            else:
                hashmap[item]= [item]
        
        sorted_vals = sorted(hashmap.values(), key=len, reverse=True)

        result = []
        for i in range(k):
            result.append(sorted_vals[i][0])

        return result