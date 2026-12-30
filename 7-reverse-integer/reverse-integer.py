
class Solution:
    def reverse(self, x):
        result = 0

        while x != 0:
            digit = abs(x) % 10
            if x < 0:
                digit = -digit

            x = -(abs(x) // 10) if x < 0 else x // 10

            if result > 214748364 or (result == 214748364 and digit > 7):
                return 0
            if result < -214748364 or (result == -214748364 and digit < -8):
                return 0

            result = result * 10 + digit

        return result
