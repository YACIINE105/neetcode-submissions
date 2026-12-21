class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = []
        c = len(temperatures)
        result = [0] * c
        idx = 0

        while idx < c:
            while stack and temperatures[stack[-1]] < temperatures[idx]:
                prev = stack.pop()
                result[prev] = idx - prev
            stack.append(idx)
            idx += 1

        return result