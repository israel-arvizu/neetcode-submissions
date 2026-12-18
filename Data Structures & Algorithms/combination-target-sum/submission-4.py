class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        results = []

        def backtrack(index, path):
            # Each call gets its total from the current path.
            total = sum(path)

            # Success: save a copy because we'll keep changing path.
            if total == target:
                results.append(path.copy())
                return

            # Stop if we're out of candidates or already over the target.
            if index == len(nums) or total > target:
                return

            # CHOOSE: take the current number.
            path.append(nums[index])

            # EXPLORE: keep the same index so we can take it again.
            backtrack(index, path)

            # UNDO: remove the number this call added.
            path.pop()

            # SKIP: try the next number with the path we started with.
            backtrack(index + 1, path)

        backtrack(0, [])
        return results