class Solution:
    def partition(self, s: str) -> List[List[str]]:
        res = []

        def isPalindrome(ss):
            l, r = 0, len(ss) - 1
            while l <= r:
                if ss[l] != ss[r]:
                    return False
                l += 1
                r -= 1
            return True

        def dfs(prt, i, ss):
            if i > len(s):
                return

            if i == len(s):
                if ss != "" and isPalindrome(ss):
                    prt.append(ss)
                    res.append(prt.copy())
                    prt.pop()
                return

            # close current substring only if it's a palindrome
            if ss != "" and isPalindrome(ss):
                prt.append(ss)
                dfs(prt, i + 1, s[i])
                prt.pop()

            # keep extending current substring
            dfs(prt, i + 1, ss + s[i])

        dfs([], 0, "")
        return res