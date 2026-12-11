# 1493. Longest Subarray of 1's After Deleting One Element
# https://leetcode.com/problems/longest-subarray-of-1s-after-deleting-one-element/
# Idea: two methods.
#       Method 1 (commented out, reused from 1004): sliding window that allows at most
#       one 0 (k = 1), starting from an empty window (j = -1). The window always holds
#       one element to delete, either its one 0 or, if there are no zeros, any 1.
#       So the answer is the longest window - 1.
#       Method 2 (run-length): compress nums into cnt, where each run of 1s becomes its
#       length and each 0 stays as its own 0, e.g. [1,1,0,1] -> [2,0,1]. Deleting a 0
#       joins its left and right runs, so for each 0 in cnt, total = left count +
#       right count (count 0 if that side is a 0 or the end). Two counts are never
#       next to each other, so each side has at most one count: an if is enough, no
#       while needed. If cnt has no 0, nums is all 1s, so the answer is n - 1.
# Learnt: Faster trick: itertools.groupby builds the runs in C. Drop the single-zero
#         groups, sum each group, then take max(map(sum, pairwise(arr))). Groups of 2+
#         zeros become 0 and act as walls.
# Time: O(n) for both   Space: O(1) for Method 1, O(n) for Method 2 (cnt array)

class Solution:
    def longestSubarray(self, nums: list[int]) -> int:
        # longest = 0
        # i = 0
        # j = -1
        # k = 1
        # while (j < len(nums) - 1):
        #     if (nums[j + 1] == 1):
        #         j += 1
        #     elif (nums[j+1] == 0):
        #         if (k > 0):
        #             k -= 1
        #             j += 1
        #         else:
        #             while(nums[i] != 0):
        #                 i += 1
        #             i += 1
        #             k += 1
        #     if ( j - i + 1 > longest):
        #         longest = j - i + 1
        # return longest - 1
        cnt = []
        tmp = 0
        for i in nums:
            if (i == 0):
                if(tmp == 0):
                    cnt.append(0)
                else:
                    cnt.append(tmp)
                    cnt.append(0)
                    tmp = 0
            else:
                tmp += 1
        if (tmp):
            cnt.append(tmp)
        if 0 not in cnt:
            return cnt[0] -1
        total = 0
        largest = 0
        for i in range(len(cnt)):
            if (cnt[i] == 0):
                total = 0
                left = i - 1
                right = i + 1
                if ((left >= 0) and (cnt[left] != 0)):
                    total += cnt[left]
                if ((right < len(cnt)) and (cnt[right] != 0)):
                    total += cnt[right]
                if (total > largest):
                    largest = total
        return largest
