class Solution:
    def divide(self, dividend: int, divisor: int) -> int:
        maxi = (2 ** 31) - 1
        mini = -(2 ** 31)

        # if dividend == mini and divisor == -1:
        #     return maxi

        factor = -1 if (dividend < 0) ^ (divisor < 0) else 1

        dividend = abs(dividend)
        divisor = abs(divisor)
        quotient = 0

        while dividend >= divisor:
            i = 0
            # Double the shifted divisor only while the NEXT shift still fits
            while dividend >= (divisor << (i + 1)):
                print(divisor << (i + 1), i + 1)
                i += 1

            quotient += (1 << i)
            dividend -= (divisor << i)

        res = -quotient if factor < 0 else quotient
        return max(mini, min(maxi, res))

# LEFT SHIFT operator working
# A << B meaning is ( A * 2 ^ B) A into 2 power B
# 1 << 5 meaning is ( 1 * 2 ^ 5) 1 * 32 = 32
# 4 << 3 meaning is ( 4 * 2 ^ 3) 4 * 8 = 32



# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna