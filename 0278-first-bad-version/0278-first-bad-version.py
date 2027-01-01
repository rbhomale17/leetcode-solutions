# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:

class Solution:
    def firstBadVersion(self, n: int) -> int:
        # is_bad = False
        # idx = 0
        # vers = [i for i in range(1, n+1)]
        # print(vers)
        
        low = 1
        high = n
        mid = 0
        # print(low, high)
        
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