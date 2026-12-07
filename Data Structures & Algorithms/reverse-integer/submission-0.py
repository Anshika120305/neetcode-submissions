class Solution:
    def reverse(self, x: int) -> int:
        MIN_INT = -2147483648  # -2^31
        MAX_INT = 2147483647   # 2^31 - 1
        
        res = 0
        
        while x != 0:
            # Pop the last digit (handles negative numbers carefully)
            if x > 0:
                digit = x % 10
                x //= 10
            else:
                # In Python, -123 % 10 is 7 and -123 // 10 is -13.
                # Using int(math.fmod(x, 10)) or truncating division toward zero avoids this.
                digit = -(abs(x) % 10)
                x = -(abs(x) // 10)
            
            # Check overflow BEFORE updating res
            if res > MAX_INT // 10 or (res == MAX_INT // 10 and digit > 7):
                return 0
            # Note: in Python, -2147483648 // 10 is -214748365, so use int(MIN_INT / 10) = -214748364
            min_div_10 = int(MIN_INT / 10)
            if res < min_div_10 or (res == min_div_10 and digit < -8):
                return 0
            
            res = res * 10 + digit
            
        return res