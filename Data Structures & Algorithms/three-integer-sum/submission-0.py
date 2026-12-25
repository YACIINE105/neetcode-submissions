class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        sort_n = sorted(nums)
        n = len(sort_n)
        finals = []

        for i in range(n - 2):
            if i > 0 and sort_n[i] == sort_n[i - 1]:
                continue
            left, right = i + 1, n - 1
            while left < right:
                total = sort_n[i] + sort_n[left] + sort_n[right]
                if total == 0:
                    finals.append([sort_n[i], sort_n[left], sort_n[right]])
                    left += 1
                    right -= 1
                    while left < right and sort_n[left] == sort_n[left - 1]:
                        left += 1
                elif total > 0:
                    right -= 1
                else:
                    left += 1
        return finals
