class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        char_freq = [0] * 26
        longest_length = 0
        L = 0

        for R in range(len(s)):
            char_freq[ord(s[R]) - ord('A')] += 1

            while ((R - L) + 1) - max(char_freq) > k:
                char_freq[ord(s[L]) - ord('A')] -= 1
                L += 1
            
            longest_length = max(longest_length, (R - L) + 1)
        
        return longest_length