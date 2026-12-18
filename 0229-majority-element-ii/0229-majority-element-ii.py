class Solution:
    def majorityElement(self, nums: list[int]) -> list[int]:
        freq={}
        n=len(nums)
        for i in nums:
            if i in freq:
                freq[i]+=1
            else:
                freq[i]=1
        list1=[]
        for key,value in freq.items():
            if value>n//3:
                list1.append(key)
        return list1