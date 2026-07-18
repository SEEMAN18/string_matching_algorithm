import random

# ---------------- Naive String Matching ----------------
def naive_search(text, pattern):
    n = len(text)
    m = len(pattern)

    matches = []
    comparisons = 0

    if m > n:
        return matches, comparisons

    for i in range(n - m + 1):
        j = 0
        while j < m:
            comparisons += 1
            if text[i + j] != pattern[j]:
                break
            j += 1

        if j == m:
            matches.append(i)

    return matches, comparisons


# ---------------- Compute LPS Array ----------------
def compute_lps(pattern):
    m = len(pattern)
    lps = [0] * m

    length = 0
    i = 1

    while i < m:
        if pattern[i] == pattern[length]:
            length += 1
            lps[i] = length
            i += 1
        else:
            if length != 0:
                length = lps[length - 1]
            else:
                lps[i] = 0
                i += 1

    return lps


# ---------------- KMP Algorithm ----------------
def kmp_search(text, pattern):
    n = len(text)
    m = len(pattern)

    matches = []
    comparisons = 0

    if m > n:
        return matches, comparisons

    lps = compute_lps(pattern)

    i = 0
    j = 0

    while i < n:
        comparisons += 1

        if text[i] == pattern[j]:
            i += 1
            j += 1

            if j == m:
                matches.append(i - j)
                j = lps[j - 1]

        else:
            if j != 0:
                j = lps[j - 1]
            else:
                i += 1

    return matches, comparisons


# ---------------- Rabin-Karp Algorithm ----------------
def rabin_karp(text, pattern, q=101):
    d = 256

    n = len(text)
    m = len(pattern)

    matches = []
    comparisons = 0

    if m > n:
        return matches, comparisons

    h = pow(d, m - 1, q)

    p_hash = 0
    t_hash = 0

    # Initial Hash
    for i in range(m):
        p_hash = (d * p_hash + ord(pattern[i])) % q
        t_hash = (d * t_hash + ord(text[i])) % q

    # Sliding Window
    for s in range(n - m + 1):

        if p_hash == t_hash:
            for k in range(m):
                comparisons += 1
                if text[s + k] != pattern[k]:
                    break
            else:
                matches.append(s)

        if s < n - m:
            t_hash = (d * (t_hash - ord(text[s]) * h) + ord(text[s + m])) % q

            if t_hash < 0:
                t_hash += q

    return matches, comparisons


# ---------------- Example ----------------
text = "AABAACAADAABAABA"
pattern = "AABA"

print("Text    :", text)
print("Pattern :", pattern)

naive_matches, naive_comp = naive_search(text, pattern)
kmp_matches, kmp_comp = kmp_search(text, pattern)
rk_matches, rk_comp = rabin_karp(text, pattern)

print("\nNaive Search")
print("Matches     :", naive_matches)
print("Comparisons :", naive_comp)

print("\nKMP Search")
print("Matches     :", kmp_matches)
print("Comparisons :", kmp_comp)

print("\nRabin-Karp Search")
print("Matches     :", rk_matches)
print("Comparisons :", rk_comp)


# ---------------- Performance Comparison ----------------
print("\nPerformance Comparison")

text_large = ''.join(random.choices("ABCD", k=10000))
patterns = ["AB", "ABCD", "ABCDAB", "ABCDABCD"]

print(f'{"Pattern":<12} {"Naive":<10} {"KMP":<10} {"Rabin-Karp":<12}')
print("-" * 46)

for p in patterns:
    _, c1 = naive_search(text_large, p)
    _, c2 = kmp_search(text_large, p)
    _, c3 = rabin_karp(text_large, p)

    print(f'{p:<12} {c1:<10} {c2:<10} {c3:<12}')