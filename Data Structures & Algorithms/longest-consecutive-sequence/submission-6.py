class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numbers = set(nums)
        lengths = []
        for i in numbers:
            length = 1
            if i-1 not in numbers:
                current = i
                while current + 1 in numbers:
                    length += 1
                    current += 1
                lengths.append(length)
        if not lengths:
            return 0
        else:
            return max(lengths)
   