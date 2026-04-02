"""
PROBLEM: Two Sum
SOURCE: LeetCode #1
DIFFICULTY: Easy
DATE: 02-02-2026

--- LOGIC/PATTERN ---
Hashing (One-Pass Hash Map): Instead of searching for "two numbers that add up to TARGET",
search for "the complement (TARGET - current element) that I’ve already seen."

"Hash Map" to trade space for O(1) lookup time.

--- COMPLEXITY ---
Time: O(n) - We traverse the list exactly once.
Space: O(n) - In the worst case, we store every element in the map.
"""

class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:  # noqa: F821

        # Hash map (dictionary) to store complements of elements (TARGET - element)
        complement = dict()
        for i in range(len(nums)):
            num = nums[i]

            # We deal with indices as the output wants indices
            if num in complement:
                return i, complement[num]
            complement[target - num] = i

# --- TEST CASES ---
# nums = [2,7,11,15], target = 9 | Output: [0,1]