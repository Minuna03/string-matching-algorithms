"""Performance analysis and comparison of string matching algorithms"""

import time
import random
import string
from algorithms import naive_search, kmp_search, rabin_karp

def generate_random_text(size, alphabet='ABCD'):
    """Generate random text of given size"""
    return ''.join(random.choices(alphabet, k=size))

def benchmark_algorithms(text, pattern):
    """Benchmark all three algorithms on given text and pattern"""
    _, c1 = naive_search(text, pattern)
    _, c2 = kmp_search(text, pattern)
    _, c3 = rabin_karp(text, pattern)
    
    return c1, c2, c3

def performance_test_1():
    """Test 1: Performance on 10,000 character text with varying pattern lengths"""
    print("\n" + "="*70)
    print("TEST 1: Performance on 10,000 character random text")
    print("="*70)
    
    text_large = generate_random_text(10000)
    patterns = ['AB', 'ABCD', 'ABCDAB', 'ABCDABCD']
    
    print(f"\n{'Pattern':>12} {'Naive':>12} {'KMP':>12} {'Rabin-Karp':>12}")
    print("-" * 52)
    
    for p in patterns:
        c1, c2, c3 = benchmark_algorithms(text_large, p)
        print(f"{p:>12} {c1:>12} {c2:>12} {c3:>12}")
        
        # Calculate efficiency gain
        naive_vs_kmp = ((c1 - c2) / c1 * 100) if c1 > 0 else 0
        naive_vs_rk = ((c1 - c3) / c1 * 100) if c1 > 0 else 0
        print(f"             KMP: {naive_vs_kmp:.1f}% ↓  RK: {naive_vs_rk:.1f}% ↓")

def performance_test_2():
    """Test 2: Scalability with increasing text size"""
    print("\n" + "="*70)
    print("TEST 2: Scalability with increasing text size (pattern='ABCD')")
    print("="*70)
    
    pattern = 'ABCD'
    sizes = [1000, 5000, 10000, 50000]
    
    print(f"\n{'Text Size':>12} {'Naive':>12} {'KMP':>12} {'Rabin-Karp':>12}")
    print("-" * 52)
    
    for size in sizes:
        text = generate_random_text(size)
        c1, c2, c3 = benchmark_algorithms(text, pattern)
        print(f"{size:>12} {c1:>12} {c2:>12} {c3:>12}")

def performance_test_3():
    """Test 3: Performance with repeating patterns (worst case for some algorithms)"""
    print("\n" + "="*70)
    print("TEST 3: Repeating patterns (potential worst-case scenarios)")
    print("="*70)
    
    # Create text with repeating pattern
    base_pattern = 'AB'
    text = base_pattern * 5000  # 10,000 characters
    
    search_patterns = ['AB', 'ABA', 'ABAB', 'ABABAB']
    
    print(f"\n{'Search Pattern':>16} {'Naive':>12} {'KMP':>12} {'Rabin-Karp':>12}")
    print("-" * 56)
    
    for p in search_patterns:
        c1, c2, c3 = benchmark_algorithms(text, p)
        print(f"{p:>16} {c1:>12} {c2:>12} {c3:>12}")

def performance_test_4():
    """Test 4: Long pattern search"""
    print("\n" + "="*70)
    print("TEST 4: Long pattern search (pattern length varies)")
    print("="*70)
    
    text = generate_random_text(10000)
    pattern_lengths = [5, 10, 20, 50, 100]
    
    print(f"\n{'Pattern Len':>12} {'Naive':>12} {'KMP':>12} {'Rabin-Karp':>12}")
    print("-" * 52)
    
    for length in pattern_lengths:
        pattern = text[:length]  # Use actual substring as pattern
        c1, c2, c3 = benchmark_algorithms(text, pattern)
        print(f"{length:>12} {c1:>12} {c2:>12} {c3:>12}")

def execution_time_comparison():
    """Compare actual execution time (not just comparisons)"""
    print("\n" + "="*70)
    print("EXECUTION TIME COMPARISON (milliseconds)")
    print("="*70)
    
    text = generate_random_text(50000)
    patterns = ['AB', 'ABCD', 'ABCDABCD']
    
    print(f"\n{'Pattern':>12} {'Naive':>12} {'KMP':>12} {'Rabin-Karp':>12}")
    print("-" * 52)
    
    for p in patterns:
        # Naive
        start = time.time()
        for _ in range(100):
            naive_search(text, p)
        naive_time = (time.time() - start) * 10
        
        # KMP
        start = time.time()
        for _ in range(100):
            kmp_search(text, p)
        kmp_time = (time.time() - start) * 10
        
        # Rabin-Karp
        start = time.time()
        for _ in range(100):
            rabin_karp(text, p)
        rk_time = (time.time() - start) * 10
        
        print(f"{p:>12} {naive_time:>12.3f} {kmp_time:>12.3f} {rk_time:>12.3f}")

if __name__ == "__main__":
    print("\n" + "#"*70)
    print("# STRING MATCHING ALGORITHMS - PERFORMANCE ANALYSIS")
    print("#"*70)
    
    performance_test_1()
    performance_test_2()
    performance_test_3()
    performance_test_4()
    execution_time_comparison()
    
    print("\n" + "#"*70)
    print("# ANALYSIS COMPLETE")
    print("#"*70)
    print("\nKEY OBSERVATIONS:")
    print("-" * 70)
    print("1. KMP provides consistent O(n+m) performance")
    print("2. Rabin-Karp excels with longer patterns (rolling hash reduces comparisons)")
    print("3. Naive search is O(n*m) and becomes impractical for large texts")
    print("4. For single-pattern matching: KMP is optimal")
    print("5. For multi-pattern matching: Rabin-Karp is preferred")
    print("="*70 + "\n")
