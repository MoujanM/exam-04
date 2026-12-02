"""
Given a string `s`, find the minimum number of cuts needed to partition it such that
every resulting substring is a palindrome.

A cut divides the string between two characters.
With `c` cuts, the string is split into `c + 1` substrings.
We want the minimum number of cuts `c` such that all parts are palindromes.

Return this minimum number of cuts (an integer).

Constraints:
- An empty string or a string of length 1 is already a palindrome -> 0 cuts.
- If the entire string is already a palindrome -> 0 cuts.
- In the worst case (all characters are distinct), the result is len(s) - 1 cuts.
"""

def _is_palin(s: str) -> list[list[bool]]:
    slen = len(s)

    palin_grid = [[False] * slen for _ in range(slen)]
    
    for i in range(slen):
        palin_grid[i][i] = True
    
    for leng in range(2, slen + 1):
        for i in range(slen - leng + 1):
            j = i + leng - 1

            if (s[i] == s[j]) and (leng == 2 or palin_grid[i + 1][j - 1]):
                palin_grid[i][j] = True
    return palin_grid

def palindrome_partitioner(s: str) -> int:
    slen = len(s)
    if 0 <= slen <= 1:
        return 0
    if all(s[i] == s[-i - 1] for i in range(slen // 2)):
        return 0

    cuts_req = [slen] * slen
    cuts_req[0] = 0
    # print(cuts_req)
    palin = _is_palin(s)
    # print(palin)

    for i in range(1, slen):
        if palin[0][i]:
            cuts_req[i] = 0

        else:
            for j in range(i, 0, -1):
                if palin[j][i]:
                    cuts_req[i] = min(cuts_req[i], (1 + cuts_req[j - 1]))
    
    return cuts_req[slen - 1]


if __name__ == "__main__":
    print(palindrome_partitioner("aab"))  # Expected: 1
    print(palindrome_partitioner("aba"))  # Expected: 0
    print(palindrome_partitioner("abc"))  # Expected: 2
    print(palindrome_partitioner("abcd"))  # Expected: 3
    print(palindrome_partitioner("abacd"))  # Expected: 2
