class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        seen = set(nums)
        best = 0

        for num in seen:
            if num - 1 in seen:       # not a start → skip
                continue

            length = 1                # the start number counts
            current = num + 1

            while current in seen:    # walk up the run
                length += 1
                current += 1

            best = max(best, length)  # keep the bigger one

        return best