# The isBadVersion API is already defined for you.
# @param version, an integer
# @return a bool
# def isBadVersion(version):

class Solution(object):
    def firstBadVersion(self, n):
        left,right=1,n
        while left<right:
            r=left+(right-left)//2
            if isBadVersion(r):
              right=r
            else:
                left=r+1
        return left
              