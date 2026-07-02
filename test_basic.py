"""Basic test cases for string matching algorithms"""

from algorithms import naive_search, kmp_search, rabin_karp

def test_basic_example():
    """Test with the provided example"""
    text = 'AABAACAADAABAABA'
    pattern = 'AABA'
    
    print(f'Text:    {text}')
    print(f'Pattern: {pattern}')
    print()
    
    m1, c1 = naive_search(text, pattern)
    m2, c2 = kmp_search(text, pattern)
    m3, c3 = rabin_karp(text, pattern)
    
    print(f'Naive  -> Matches at: {m1}, Comparisons: {c1}')
    print(f'KMP    -> Matches at: {m2}, Comparisons: {c2}')
    print(f'RK     -> Matches at: {m3}, Comparisons: {c3}')
    print()
    
    # Verify all algorithms found the same matches
    assert m1 == m2 == m3 == [0, 9, 12], "Mismatch in results!"
    print("✓ All algorithms correctly identified matches at [0, 9, 12]")
    print()

def test_single_match():
    """Test with single match"""
    text = "ABCCDDEE"
    pattern = "CCDD"
    
    m1, _ = naive_search(text, pattern)
    m2, _ = kmp_search(text, pattern)
    m3, _ = rabin_karp(text, pattern)
    
    assert m1 == m2 == m3 == [2], f"Expected [2], got {m1}, {m2}, {m3}"
    print("✓ Single match test passed")

def test_no_match():
    """Test with no matches"""
    text = "ABCDEFGH"
    pattern = "XYZ"
    
    m1, _ = naive_search(text, pattern)
    m2, _ = kmp_search(text, pattern)
    m3, _ = rabin_karp(text, pattern)
    
    assert m1 == m2 == m3 == [], f"Expected [], got {m1}, {m2}, {m3}"
    print("✓ No match test passed")

def test_multiple_matches():
    """Test with multiple overlapping matches"""
    text = "AAAA"
    pattern = "AA"
    
    m1, _ = naive_search(text, pattern)
    m2, _ = kmp_search(text, pattern)
    m3, _ = rabin_karp(text, pattern)
    
    assert m1 == m2 == m3 == [0, 1, 2], f"Expected [0, 1, 2], got {m1}, {m2}, {m3}"
    print("✓ Multiple overlapping matches test passed")

def test_pattern_at_end():
    """Test with pattern at the end of text"""
    text = "ABCDEFGH"
    pattern = "FGH"
    
    m1, _ = naive_search(text, pattern)
    m2, _ = kmp_search(text, pattern)
    m3, _ = rabin_karp(text, pattern)
    
    assert m1 == m2 == m3 == [5], f"Expected [5], got {m1}, {m2}, {m3}"
    print("✓ Pattern at end test passed")

def test_single_character():
    """Test with single character pattern"""
    text = "ABCABC"
    pattern = "A"
    
    m1, _ = naive_search(text, pattern)
    m2, _ = kmp_search(text, pattern)
    m3, _ = rabin_karp(text, pattern)
    
    assert m1 == m2 == m3 == [0, 3], f"Expected [0, 3], got {m1}, {m2}, {m3}"
    print("✓ Single character test passed")

if __name__ == "__main__":
    print("=" * 60)
    print("BASIC FUNCTIONALITY TESTS")
    print("=" * 60)
    print()
    
    test_basic_example()
    test_single_match()
    test_no_match()
    test_multiple_matches()
    test_pattern_at_end()
    test_single_character()
    
    print("=" * 60)
    print("All tests passed! ✓")
    print("=" * 60)
