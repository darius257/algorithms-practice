# 2215. Find the Difference of Two Arrays
# https://leetcode.com/problems/find-the-difference-of-two-arrays/
# Idea: sort both arrays, then remove duplicates by keeping the last element of each run
#       of equal numbers. Then run a two-pointer merge on the two distinct sorted lists:
#       the smaller value can't be in the other list, so add it to that list's answer
#       and move on. Equal values are in both lists, so skip both. Anything left over
#       after one list runs out is unique to the other list.
# Learnt: Simpler: s1, s2 = set(nums1), set(nums2); return [list(s1 - s2), list(s2 - s1)]
# Time: O(n log n + m log m) (sorting)   Space: O(n + m)

class Solution:
    def findDifference(self, nums1: list[int], nums2: list[int]) -> list[list[int]]:
        nums1.sort()
        nums2.sort()
        distNums1 = []
        distNums2 = []
        answer = [[],[]]
        for i in range(len(nums1) - 1):
            if (nums1[i] != nums1[i + 1]):
                distNums1.append(nums1[i])
        if ((not distNums1) or (nums1[-1] != distNums1[-1])):
            distNums1.append(nums1[-1])
        for i in range(len(nums2) - 1):
            if (nums2[i] != nums2[i + 1]):
                distNums2.append(nums2[i])
        if ((not distNums2) or (nums2[-1] != distNums2[-1])):
            distNums2.append(nums2[-1])
        i = 0
        j = 0
        while ((i < len(distNums1)) and (j < len(distNums2))):
            if (distNums1[i] < distNums2[j]):
                answer[0].append(distNums1[i])
                i += 1
            elif (distNums1[i] > distNums2[j]):
                answer[1].append(distNums2[j])
                j += 1
            else:
                i += 1
                j += 1
        if (i < len(distNums1)):
            answer[0].extend(distNums1[i:len(distNums1)])
        if (j < len(distNums2)):
            answer[1].extend(distNums2[j:len(distNums2)])
        return answer
