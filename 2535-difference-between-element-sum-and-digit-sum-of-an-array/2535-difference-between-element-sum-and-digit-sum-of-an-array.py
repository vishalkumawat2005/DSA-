class Solution:
    def differenceOfSum(self, nums: list[int]) -> int:
        total=0
        total_sec=0
        for i in nums:
            total+=i
            while i!=0:
                digit=i%10
                total_sec=total_sec+digit
                i//=10
        return total-total_sec
