class Solution:
    def hasDuplicate(self, nums):
        seen = set()

        for num in nums:
            if num in seen:
                return True
            seen.add(num)

        return False

sol = Solution()
print(sol.hasDuplicate([1, 2, 3, 3]))
