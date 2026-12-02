class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        nums_sorted = sorted(nums)
        prev=0

        for i in range(len(nums_sorted)):
            if i == 0:
                prev=nums_sorted[i]
                continue
            if nums_sorted[i] == prev:
                return True
            prev=nums_sorted[i]

        return False