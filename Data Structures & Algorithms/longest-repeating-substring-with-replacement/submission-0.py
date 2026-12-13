class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        seen = set(s)
        longest = 0
        
        for char in seen:
            count = 0
            left = 0
            for right in range(len(s)):
                if (s[right] == char):
                    count += 1

                while ((right - left + 1) - count > k):
                    if (s[left] == char):
                        count -= 1

                    left += 1

                longest = max(longest, right - left + 1)
            

        return longest
            
