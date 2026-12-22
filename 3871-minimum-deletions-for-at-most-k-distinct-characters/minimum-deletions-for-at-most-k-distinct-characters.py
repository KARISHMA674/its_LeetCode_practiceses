from collections import Counter


class Solution(object):
    def minDeletion(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: int
        """
        freq = Counter(s)
        distinct = len(freq)
        if distinct <= k:
            return 0

        counts = sorted(freq.values())  
        return sum(counts[: distinct - k])
