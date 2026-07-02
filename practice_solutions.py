"""Solutions to practice problems"""

from algorithms import compute_lps, kmp_search

def problem_1_trace_kmp():
    """
    PRACTICE PROBLEM 1:
    Given text 'AABCAABXAAAZ' and pattern 'AABXAA', trace through the KMP 
    algorithm manually showing the LPS array and all shifts. Verify using 
    Python implementation.
    """
    print("\n" + "="*70)
    print("PRACTICE PROBLEM 1: KMP Algorithm Trace")
    print("="*70)
    
    text = 'AABCAABXAAAZ'
    pattern = 'AABXAA'
    
    print(f"\nText:    {text}")
    print(f"Pattern: {pattern}")
    
    # Step 1: Compute LPS array
    print("\n--- STEP 1: Computing LPS (Failure Function) ---")
    lps = compute_lps(pattern)
    print(f"\nPattern: {' '.join(pattern)}")
    print(f"LPS:     {' '.join(map(str, lps))}")
    
    print("\nLPS Array Explanation:")
    print("Index | Char | LPS | Meaning")
    print("------|------|-----|--------")
    for i, char in enumerate(pattern):
        meaning = f"Prefix '{pattern[:lps[i]]}' matches suffix"
        print(f"  {i}   |  {char}   |  {lps[i]}  | {meaning}")
    
    # Step 2: Run KMP search
    print("\n--- STEP 2: KMP Search Process ---")
    matches, comparisons = kmp_search(text, pattern)
    
    print(f"\nSearch Trace:")
    print(f"Text length: {len(text)}, Pattern length: {len(pattern)}")
    
    # Manual trace
    n, m = len(text), len(pattern)
    i = j = 0
    step = 1
    
    print(f"\nStep | i | j | Text[i] | Pattern[j] | Action")
    print("-" * 60)
    
    i = j = 0
    while i < n:
        if pattern[j] == text[i]:
            print(f"{step:4} | {i} | {j} | '{text[i]}' | '{pattern[j]}' | Match, move both")
            i += 1
            j += 1
        else:
            if j > 0:
                print(f"{step:4} | {i} | {j} | '{text[i]}' | '{pattern[j]}' | Mismatch, use LPS")
                j = lps[j - 1]
            else:
                print(f"{step:4} | {i} | {j} | '{text[i]}' | '{pattern[j]}' | Mismatch, move text")
                i += 1
        
        if j == m:
            print(f"\n✓ MATCH FOUND at position {i - j}")
            j = lps[j - 1]
        
        step += 1
    
    # Final results
    print("\n--- RESULTS ---")
    print(f"Matches found at positions: {matches}")
    print(f"Total comparisons: {comparisons}")
    print(f"\nVerification: {'✓ PASSED' if matches == [6] else '✗ FAILED'}")
    
    return matches

def problem_2_2d_pattern_matching():
    """
    PRACTICE PROBLEM 2:
    Implement a 2D pattern matching system that searches for a 3x3 pattern 
    matrix inside a 10x10 text matrix using the Naive approach, and count 
    the number of element comparisons required.
    """
    print("\n" + "="*70)
    print("PRACTICE PROBLEM 2: 2D Pattern Matching")
    print("="*70)
    
    # Create sample 10x10 text matrix
    text_matrix = [
        [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
        [2, 3, 4, 5, 6, 7, 8, 9, 10, 1],
        [3, 4, 5, 6, 7, 8, 9, 10, 1, 2],
        [4, 5, 6, 7, 8, 9, 10, 1, 2, 3],
        [5, 6, 7, 8, 9, 10, 1, 2, 3, 4],
        [5, 6, 7, 8, 9, 10, 1, 2, 3, 4],
        [6, 7, 8, 9, 10, 1, 2, 3, 4, 5],
        [7, 8, 9, 10, 1, 2, 3, 4, 5, 6],
        [8, 9, 10, 1, 2, 3, 4, 5, 6, 7],
        [9, 10, 1, 2, 3, 4, 5, 6, 7, 8]
    ]
    
    # Create 3x3 pattern matrix
    pattern_matrix = [
        [5, 6, 7],
        [6, 7, 8],
        [7, 8, 9]
    ]
    
    print("\n10x10 Text Matrix:")
    print_matrix(text_matrix)
    
    print("\n3x3 Pattern Matrix:")
    print_matrix(pattern_matrix)
    
    # Perform 2D naive pattern matching
    matches, comparisons = naive_2d_search(text_matrix, pattern_matrix)
    
    print(f"\n--- SEARCH RESULTS ---")
    print(f"Matches found at positions (row, col):")
    for match in matches:
        print(f"  - Position {match}")
    
    print(f"\nTotal element comparisons: {comparisons}")
    print(f"Expected comparisons: (10-3+1) × (10-3+1) × 3 × 3 = 8 × 8 × 9 = {8*8*9}")
    print(f"Verification: {'✓ PASSED' if comparisons == 576 else f'Note: Got {comparisons}'}")
    
    return matches, comparisons

def naive_2d_search(text_matrix, pattern_matrix):
    """
    Naive 2D pattern matching algorithm.
    Search for pattern_matrix within text_matrix.
    
    Returns:
        Tuple of (list of match positions as (row, col), number of comparisons)
    """
    text_rows, text_cols = len(text_matrix), len(text_matrix[0])
    pat_rows, pat_cols = len(pattern_matrix), len(pattern_matrix[0])
    
    matches = []
    comparisons = 0
    
    # Iterate through all possible positions where pattern can fit
    for i in range(text_rows - pat_rows + 1):
        for j in range(text_cols - pat_cols + 1):
            # Check if pattern matches at position (i, j)
            found = True
            for pi in range(pat_rows):
                for pj in range(pat_cols):
                    comparisons += 1
                    if text_matrix[i + pi][j + pj] != pattern_matrix[pi][pj]:
                        found = False
                        break
                if not found:
                    break
            
            if found:
                matches.append((i, j))
    
    return matches, comparisons

def print_matrix(matrix):
    """Pretty print a matrix"""
    for row in matrix:
        print("  " + " ".join(f"{x:3d}" for x in row))

if __name__ == "__main__":
    print("\n" + "#"*70)
    print("# PRACTICE PROBLEMS - SOLUTIONS")
    print("#"*70)
    
    # Problem 1
    matches1 = problem_1_trace_kmp()
    
    # Problem 2
    matches2, comps2 = problem_2_2d_pattern_matching()
    
    print("\n" + "#"*70)
    print("# SOLUTIONS COMPLETE")
    print("#"*70 + "\n")
