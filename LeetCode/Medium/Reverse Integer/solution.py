class Solution:
    def reverse(self, x: int) -> int:
        INT_MAX = 2**31 - 1  # 2147483647
        num = abs(x)
        rev = 0
        
        while num != 0:
            digit = num % 10
            num //= 10
            
           
            if rev > (INT_MAX - digit) // 10:
                return 0
                
            rev = rev * 10 + digit
            
        return -rev if x < 0 else rev