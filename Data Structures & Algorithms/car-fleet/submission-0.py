class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        dic = {}
        
        for i in range(len(position)): 
            dic[position[i]] = speed[i]
        
        dic_sorted = sorted(dic, reverse=True)
        last_time = 0
        fleets=0

        for item in dic_sorted:

            timing = (target-item)/dic[item]

            if timing>last_time:
                fleets+=1
                last_time=timing
        return fleets


