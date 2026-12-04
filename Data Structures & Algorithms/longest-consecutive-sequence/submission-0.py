class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        
        setted_nums = set(sorted(nums))
        count = 0
        longest = 0

        for item in setted_nums:
            if (item-1) not in setted_nums:
                count=1
                while (item+count) in setted_nums:
                    count+=1
                longest = max(longest, count)
            


        
        return longest