class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        maximum_length = 0
        left = 0
        char_set = set()

        for right in range(len(s)):
            while s[right] in char_set:
                char_set.remove(s[left])
                left += 1

            char_set.add(s[right])
            maximum_length = max(maximum_length, right - left + 1)

        return maximum_length