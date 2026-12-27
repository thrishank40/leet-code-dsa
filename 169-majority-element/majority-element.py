class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        s={}

        for num in nums:
            s[num] = s.get(num, 0) + 1
        for key,value in s.items():
            if value > (len(nums)//2):
                return key
                 





         

        