class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        results = []
        path = []

        # we are going to go through each number in nums
        # each path will try a new number in any combination
        # once we pass the target, we exit
        def backTrack(index, total):
            # success case - if total is reach, add to results
            if total == target:
                results.append(path.copy())
                return

            # base case - once the index is too high or we passed the target, exit
            if index == len(nums) or total > target:
                return

            currentNum = nums[index]
            # choose: take the current number
            path.append(currentNum)
            # explore: see what we can do with the currentNUm
            backTrack(index, currentNum + total)
            # undo: we're going back on this call. remove the currentNum we added
            path.pop()
            # explore: the other choice: skip this number and see the other choice
            # path is restored, and this call still has the original total
            backTrack(index + 1, total)
            
        STARTING_INDEX = 0
        STARTING_TOTAL = 0
        backTrack(STARTING_INDEX, STARTING_TOTAL)
        return results