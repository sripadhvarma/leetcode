class Solution(object):
    def twoSum(self, nums, target):
        res=[]
        n=len(nums)
        for i in range(n):
            for j in range(i+1,n):
                if (nums[i]+nums[j])==target:
                    res.append(i)
                    res.append(j) 
        return res        
        