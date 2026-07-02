"""String Matching Algorithms: Naive, KMP, and Rabin-Karp"""

def naive_search(text, pattern):
    """
    Naive string matching algorithm.
    Time Complexity: O(n*m) worst case
    Space Complexity: O(1)
    
    Args:
        text: The text to search in
        pattern: The pattern to search for
    
    Returns:
        Tuple of (matches list, number of comparisons)
    """
    n, m = len(text), len(pattern)
    matches, comparisons = [], 0
    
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


def compute_lps(pattern):
    """
    Compute the Longest Proper Prefix which is also Suffix (LPS) array.
    This is the failure function used by KMP algorithm.
    
    Args:
        pattern: The pattern string
    
    Returns:
        LPS array of size len(pattern)
    """
    m = len(pattern)
    lps = [0] * m
    length, i = 0, 1
    
    while i < m:
        if pattern[i] == pattern[length]:
            length += 1
            lps[i] = length
            i += 1
        elif length != 0:
            length = lps[length - 1]
        else:
            lps[i] = 0
            i += 1
    
    return lps


def kmp_search(text, pattern):
    """
    Knuth-Morris-Pratt string matching algorithm.
    Time Complexity: O(n+m)
    Space Complexity: O(m) for LPS array
    
    Args:
        text: The text to search in
        pattern: The pattern to search for
    
    Returns:
        Tuple of (matches list, number of comparisons)
    """
    n, m = len(text), len(pattern)
    lps = compute_lps(pattern)
    matches, comparisons = [], 0
    i = j = 0
    
    while i < n:
        comparisons += 1
        if pattern[j] == text[i]:
            i += 1
            j += 1
        
        if j == m:
            matches.append(i - j)
            j = lps[j - 1]
        elif i < n and pattern[j] != text[i]:
            if j != 0:
                j = lps[j - 1]
            else:
                i += 1
    
    return matches, comparisons


def rabin_karp(text, pattern, q=101):
    """
    Rabin-Karp string matching algorithm using rolling hash.
    Time Complexity: O(n+m) average case, O(n*m) worst case
    Space Complexity: O(1)
    
    Args:
        text: The text to search in
        pattern: The pattern to search for
        q: Prime number for modulo operation (default: 101)
    
    Returns:
        Tuple of (matches list, number of comparisons)
    """
    n, m = len(text), len(pattern)
    d = 256  # Number of characters in the alphabet
    h = pow(d, m - 1, q)
    p_hash = t_hash = 0
    matches, comparisons = [], 0
    
    # Calculate hash of pattern and first window of text
    for i in range(m):
        p_hash = (d * p_hash + ord(pattern[i])) % q
        t_hash = (d * t_hash + ord(text[i])) % q
    
    # Slide the pattern over text
    for s in range(n - m + 1):
        if p_hash == t_hash:
            # Verify character by character when hashes match
            for k in range(m):
                comparisons += 1
                if text[s + k] != pattern[k]:
                    break
            else:
                matches.append(s)
        
        # Calculate rolling hash for next window
        if s < n - m:
            t_hash = (d * (t_hash - ord(text[s]) * h) + ord(text[s + m])) % q
            if t_hash < 0:
                t_hash += q
    
    return matches, comparisons
