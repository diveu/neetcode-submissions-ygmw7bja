from collections import Counter
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False # for sure is not anagram
        s_cnt = Counter(s)
        t_cnt = Counter(t)
        return s_cnt == t_cnt
