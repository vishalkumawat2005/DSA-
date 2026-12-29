class Solution:
    def thirdMax(self, nums: list[int]) -> int:
        fir,sec,third=float("-inf"),float("-inf"),float("-inf")
        for i in nums:
            if i >fir:
                third=sec
                sec=fir
                fir=i
            elif i>sec and i!=fir:
                third=sec
                sec=i
            elif i>third and i!=fir and i!=sec:
                third=i
        if third==float("-inf"):
            return fir
        return third