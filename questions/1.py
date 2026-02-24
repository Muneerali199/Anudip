import math
from typing import List, Dict

# ===== Basic (1–20) =====

def q1_greatest_of_two(a, b):
    return a if a > b else b

def q2_even_or_odd(n):
    return "even" if n % 2 == 0 else "odd"

def q3_swap(a, b):
    return b, a

def q4_simple_interest(p, r, t):
    return (p * r * t) / 100

def q5_area_circle(r):
    return math.pi * r * r

def q6_pos_neg_zero(n):
    if n > 0:
        return "positive"
    if n < 0:
        return "negative"
    return "zero"

def q7_c_to_f(c):
    return (c * 9 / 5) + 32

def q8_square_cube(n):
    return n * n, n * n * n

def q9_greatest_of_three(a, b, c):
    return max(a, b, c)

def q10_is_prime(n):
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    i = 3
    while i * i <= n:
        if n % i == 0:
            return False
        i += 2
    return True

def q11_is_leap_year(y):
    return (y % 4 == 0 and y % 100 != 0) or (y % 400 == 0)

def q12_grade(marks):
    if marks >= 90:
        return "A+"
    if marks >= 80:
        return "A"
    if marks >= 70:
        return "B"
    if marks >= 60:
        return "C"
    if marks >= 50:
        return "D"
    return "F"

def q13_vowel_or_consonant(ch):
    ch = ch.lower()
    if ch in "aeiou":
        return "vowel"
    if ch.isalpha():
        return "consonant"
    return "invalid"

def q14_digit_or_alpha(ch):
    if ch.isdigit():
        return "digit"
    if ch.isalpha():
        return "alphabet"
    return "other"

def q15_divisible_by_3_and_5(n):
    return n % 3 == 0 and n % 5 == 0

def q16_validate_user_pass(u, p, valid_u, valid_p):
    return u == valid_u and p == valid_p

def q17_triangle_type(a, b, c):
    if a + b <= c or a + c <= b or b + c <= a:
        return "not_triangle"
    if a == b == c:
        return "equilateral"
    if a == b or b == c or a == c:
        return "isosceles"
    return "scalene"

def q18_bmi_category(weight_kg, height_m):
    bmi = weight_kg / (height_m ** 2)
    if bmi < 18.5:
        return "underweight"
    if bmi < 25:
        return "normal"
    if bmi < 30:
        return "overweight"
    return "obese"

def q19_in_range(n, low, high):
    return low <= n <= high

def q20_greatest_of_four(a, b, c, d):
    return max(a, b, c, d)

# ===== While Loop (21–29) =====

def q21_print_1_to_n(n):
    i, out = 1, []
    while i <= n:
        out.append(i)
        i += 1
    return out

def q22_factorial_while(n):
    res, i = 1, 1
    while i <= n:
        res *= i
        i += 1
    return res

def q23_reverse_number_while(n):
    rev = 0
    while n > 0:
        rev = rev * 10 + (n % 10)
        n //= 10
    return rev

def q24_count_digits(n):
    if n == 0:
        return 1
    count = 0
    n = abs(n)
    while n > 0:
        count += 1
        n //= 10
    return count

def q25_sum_even_upto_n(n):
    s, i = 0, 2
    while i <= n:
        s += i
        i += 2
    return s

def q26_is_armstrong(n):
    digits = str(n)
    p = len(digits)
    total = sum(int(d) ** p for d in digits)
    return total == n

def q27_fib_while(n):
    a, b = 0, 1
    out = []
    i = 0
    while i < n:
        out.append(a)
        a, b = b, a + b
        i += 1
    return out

def q28_table_while(n):
    i, out = 1, []
    while i <= 10:
        out.append(n * i)
        i += 1
    return out

def q29_gcd_while(a, b):
    while b != 0:
        a, b = b, a % b
    return abs(a)

# ===== For Loop (30–40) =====

def q30_sum_until_zero(nums):
    s = 0
    for x in nums:
        if x == 0:
            break
        s += x
    return s

def q31_primes_1_to_n(n):
    return [i for i in range(2, n + 1) if q10_is_prime(i)]

def q32_factorial_for(n):
    res = 1
    for i in range(1, n + 1):
        res *= i
    return res

def q33_star_pattern(n):
    return ["*" * i for i in range(1, n + 1)]

def q34_sum_first_n(n):
    return n * (n + 1) // 2

def q35_count_vowels(s):
    return sum(1 for ch in s.lower() if ch in "aeiou")

def q36_divisors(n):
    return [i for i in range(1, n + 1) if n % i == 0]

def q37_fib_for(n):
    a, b = 0, 1
    out = []
    for _ in range(n):
        out.append(a)
        a, b = b, a + b
    return out

def q38_reverse_string_for(s):
    out = []
    for i in range(len(s) - 1, -1, -1):
        out.append(s[i])
    return "".join(out)

def q39_power_no_exp(base, exp):
    res = 1
    for _ in range(exp):
        res *= base
    return res

def q40_tables_1_to_10():
    return {i: [i * j for j in range(1, 11)] for i in range(1, 11)}

# ===== Functions (41–50) =====

def q41_is_prime_func(n):
    return q10_is_prime(n)

def q42_factorial_func(n):
    return q32_factorial_for(n)

def q43_is_palindrome_str(s):
    return s == s[::-1]

def q44_max_of_three_func(a, b, c):
    return max(a, b, c)

def q45_sum_digits_func(n):
    return sum(int(d) for d in str(abs(n)))

def q46_fib_func(n):
    return q37_fib_for(n)

def q47_count_vowels_func(s):
    return q35_count_vowels(s)

def q48_gcd_func(a, b):
    return q29_gcd_while(a, b)

def q49_unique_elements(lst):
    seen = set()
    out = []
    for x in lst:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out

def q50_power_recursive(base, exp):
    if exp == 0:
        return 1
    return base * q50_power_recursive(base, exp - 1)

# ===== Lists (51–65) =====

def q51_largest(lst):
    return max(lst)

def q52_smallest(lst):
    return min(lst)

def q53_remove_duplicates(lst):
    return q49_unique_elements(lst)

def q54_sort_no_sort(lst):
    out = lst[:]
    for i in range(len(out)):
        for j in range(i + 1, len(out)):
            if out[j] < out[i]:
                out[i], out[j] = out[j], out[i]
    return out

def q55_second_largest(lst):
    uniq = sorted(set(lst))
    return uniq[-2] if len(uniq) >= 2 else None

def q56_frequency(lst):
    freq = {}
    for x in lst:
        freq[x] = freq.get(x, 0) + 1
    return freq

def q57_reverse_list_no_reverse(lst):
    out = []
    for i in range(len(lst) - 1, -1, -1):
        out.append(lst[i])
    return out

def q58_merge_no_dups(a, b):
    return q49_unique_elements(a + b)

def q59_separate_even_odd(lst):
    evens = [x for x in lst if x % 2 == 0]
    odds = [x for x in lst if x % 2 != 0]
    return evens, odds

def q60_common_elements(a, b):
    return list(set(a) & set(b))

def q61_rotate_list(lst, k):
    if not lst:
        return []
    k = k % len(lst)
    return lst[-k:] + lst[:-k]

def q62_sum_list(lst):
    return sum(lst)

def q63_avg_list(lst):
    return sum(lst) / len(lst) if lst else 0

def q64_replace_negative_zero(lst):
    return [x if x >= 0 else 0 for x in lst]

def q65_is_list_palindrome(lst):
    return lst == lst[::-1]

# ===== Tuples (66–70) =====

def q66_tuple_max(t):
    return max(t)

def q67_tuple_min(t):
    return min(t)

def q68_tuple_to_list(t):
    return list(t)

def q69_tuple_count(t, x):
    return t.count(x)

def q70_tuple_unique(t):
    return len(set(t)) == len(t)

# ===== Sets (71–75) =====

def q71_union(a, b):
    return a | b

def q72_intersection(a, b):
    return a & b

def q73_difference(a, b):
    return a - b

def q74_is_subset(a, b):
    return a.issubset(b)

def q75_symmetric_diff(a, b):
    return a ^ b

# ===== Dictionaries (76–85) =====

def q76_topper(marks: Dict[str, int]):
    return max(marks, key=marks.get)

def q77_char_freq(s):
    freq = {}
    for ch in s:
        freq[ch] = freq.get(ch, 0) + 1
    return freq

def q78_merge_dicts_manual(a, b):
    out = {}
    for k, v in a.items():
        out[k] = v
    for k, v in b.items():
        out[k] = v
    return out

def q79_sort_dict_by_keys(d):
    return dict(sorted(d.items(), key=lambda kv: kv[0]))

def q80_sort_dict_by_values(d):
    return dict(sorted(d.items(), key=lambda kv: kv[1]))

def q81_key_with_max_value(d):
    return max(d, key=d.get)

def q82_safe_remove_key(d, key):
    if key in d:
        del d[key]
    return d

def q83_key_exists(d, key):
    return key in d

def q84_dict_from_lists(keys, values):
    return {k: v for k, v in zip(keys, values)}

def q85_sum_dict_values(d):
    return sum(d.values())

# ===== Strings (86–97) =====

def q86_reverse_string_no_slice(s):
    return q38_reverse_string_for(s)

def q87_is_palindrome_string(s):
    return s == s[::-1]

def q88_count_words(s):
    return len(s.split())

def q89_char_frequency(s):
    return q77_char_freq(s)

def q90_remove_spaces(s):
    return "".join(ch for ch in s if ch != " ")

def q91_title_case_manual(s):
    words = s.split()
    return " ".join(w[:1].upper() + w[1:].lower() for w in words)

def q92_longest_word(s):
    words = s.split()
    return max(words, key=len) if words else ""

def q93_replace_vowels_with_star(s):
    out = []
    for ch in s:
        if ch.lower() in "aeiou":
            out.append("*")
        else:
            out.append(ch)
    return "".join(out)

def q94_are_anagrams(a, b):
    return sorted(a.replace(" ", "").lower()) == sorted(b.replace(" ", "").lower())

def q95_remove_duplicate_chars(s):
    seen = set()
    out = []
    for ch in s:
        if ch not in seen:
            seen.add(ch)
            out.append(ch)
    return "".join(out)

def q96_first_non_repeating(s):
    freq = q77_char_freq(s)
    for ch in s:
        if freq[ch] == 1:
            return ch
    return None

def q97_count_upper_lower(s):
    upper = sum(1 for ch in s if ch.isupper())
    lower = sum(1 for ch in s if ch.islower())
    return upper, lower

# ===== Mini Projects / Logic Based (98–100) =====

def q98_student_marks_analyzer(marks: Dict[str, int]):
    valid = {k: v for k, v in marks.items() if 0 <= v <= 100}
    avg = sum(valid.values()) / len(valid) if valid else 0
    topper = max(valid, key=valid.get) if valid else None
    grades = {k: q12_grade(v) for k, v in valid.items()}
    return {"valid": valid, "average": avg, "topper": topper, "grades": grades}

def q99_bank_transaction_analyzer(transactions: List[float], opening_balance=0.0):
    balance = opening_balance + sum(transactions)
    withdrawals = [t for t in transactions if t < 0]
    deposits = [t for t in transactions if t > 0]
    largest_withdrawal = min(withdrawals) if withdrawals else 0.0
    deposit_count = len(deposits)
    return {"balance": balance, "largest_withdrawal": largest_withdrawal, "deposit_count": deposit_count}

def q100_inventory_management(stock: Dict[str, int], updates: Dict[str, int], restock_level=5, restock_amount=10):
    for item, delta in updates.items():
        stock[item] = stock.get(item, 0) + delta
    restocked = []
    for item, qty in stock.items():
        if qty < restock_level:
            stock[item] = qty + restock_amount
            restocked.append(item)
    total_count = sum(stock.values())
    return {"stock": stock, "restocked": restocked, "total_count": total_count}
