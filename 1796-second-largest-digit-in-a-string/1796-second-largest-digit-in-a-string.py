class Solution(object):
    def secondHighest(self, s):
        number = "".join(char for char in s if char.isdigit())
        k=[]
        for num in number:
          if num not in k:
             k.append(num)
        k.sort()
        if len(k)<2:
            return -1
        return int(k[-2])



        