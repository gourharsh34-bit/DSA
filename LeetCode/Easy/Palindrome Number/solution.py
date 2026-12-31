class Solution:
    def isPalindrome(self, x: int) -> bool:
      n=x
      num=x
      rev=0
      while num>0:
        ld=num%10
        rev=(rev*10)+ld
        num//=10
      return n==rev  