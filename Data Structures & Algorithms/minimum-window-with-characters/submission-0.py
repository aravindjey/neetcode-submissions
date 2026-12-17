from collections import Counter

class Solution:
    def minWindow(self, s: str, t: str) -> str:

        if not s or not t:
            return ""

        need = Counter(t)
        window = {}

        have = 0
        need_count = len(need)

        left = 0

        result = [-1, -1]
        result_length = float("inf")

        for right in range(len(s)):

            char = s[right]

            window[char] = window.get(char, 0) + 1

            if char in need and window[char] == need[char]:
                have += 1

            while have == need_count:

                current_length = right - left + 1

                if current_length < result_length:
                    result = [left, right]
                    result_length = current_length

                left_char = s[left]

                window[left_char] -= 1

                if left_char in need and window[left_char] < need[left_char]:
                    have -= 1

                left += 1

        l, r = result

        if result_length == float("inf"):
            return ""

        return s[l:r + 1]


# Test the solution
sol = Solution()

s = "OUZODYXAZV"
t = "XYZ"

print(sol.minWindow(s, t))