class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        """
        Given two strings s1 and s2, return true if s2 contains a permutation of s1, or false otherwise.
        Idea: we can iterate thorh the sting with the window size of s1 and check if the substring is a permutation of s1. We can use a frequency counter
        to check if the two strings have the same character counts.
        """

        if len(s1) > len(s2):
            return False

        # Create frequency counter for s1
        s1_count = [0] * 26
        for char in s1:
            s1_count[ord(char) - ord('a')] += 1

        # Create frequency counter for the first window of s2
        window_count = [0] * 26
        for i in range(len(s1)):
            window_count[ord(s2[i]) - ord('a')] += 1

        # Check if the first window is a permutation
        if window_count == s1_count:
            return True

        # Slide the window over s2
        for i in range(len(s1), len(s2)):
            # Add the new character to the window
            window_count[ord(s2[i]) - ord('a')] += 1
            # Remove the character that is no longer in the window
            window_count[ord(s2[i - len(s1)]) - ord('a')] -= 1

            # Check if the current window is a permutation
            if window_count == s1_count:
                return True

        return False