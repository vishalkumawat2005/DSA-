class Solution:
    def differenceOfSum(self, nums: list[int]) -> int:
        total=0
        total_sec=0
        for i in nums:
            total+=i
        for i in nums:
            num=i
            while num>0:
                digit=num%10
                total_sec=total_sec+digit
                num//=10
        return total-total_sec
