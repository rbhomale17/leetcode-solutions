# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:

class Solution:
    def firstBadVersion(self, n: int) -> int:
        low = 1
        high = n
        mid = 0

        while low <= high:
            mid = low + (high - low) // 2

            # print(f"low: {low}, mid: {mid}, high:{high}")
            if isBadVersion(mid):
                if mid == low:
                    return mid
                elif mid > low:
                    high = mid - 1
                else:
                    low = mid + 1
            else:
                low = mid + 1

        return low
        # print(f"OUTSIDE: low: {low}, mid: {mid}, high:{high}")

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna