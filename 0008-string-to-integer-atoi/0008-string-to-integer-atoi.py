class Solution(object):
    def myAtoi(self, s):
        i = 0
        n = len(s)
        # Step 1: Ignore leading spaces
        while i < n and s[i] == ' ':
            i += 1
        # Step 2: Determine sign
        sign = 1
        if i < n and s[i] == '-':
            sign = -1
            i += 1
        elif i < n and s[i] == '+':
            i += 1
        # Step 3: Convert digits manually
        result = 0
        limit = 2147483647 if sign == 1 else 2147483648
        while i < n and '0' <= s[i] <= '9':
            digit = ord(s[i]) - ord('0')
            # Step 4: Check overflow before conversion
            if result > limit // 10 or (result == limit // 10 and digit > limit % 10):
                return limit * sign
            result = result * 10 + digit
            i += 1
        return result * sign
