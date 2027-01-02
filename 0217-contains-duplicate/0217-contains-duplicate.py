class Solution(object):
    def containsDuplicate(self, nums):
        lef=set(nums)
        if len(lef)!=len(nums):
            return True
        else:
            return False