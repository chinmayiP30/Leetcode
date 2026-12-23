class Solution:
    def canJump(self, nums: list[int]) -> bool:
        n=len(nums)
        max_ind=0
        for i in range(n):
            if(i>max_ind):
                return False
            else:
                max_ind=max(max_ind,i+nums[i])
        return True
        