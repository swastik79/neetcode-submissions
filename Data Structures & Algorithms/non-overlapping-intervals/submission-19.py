class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort(key = lambda x : x[1])
        res = 0
        last = -float("inf")
        

        for i in intervals:
            if i[0] >= last:
                last = i[1] 
            else:
                res += 1
        
        return res