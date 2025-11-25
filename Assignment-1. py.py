1. Addition of two numbers

def add2(a, b): return a + b

2. Biggest of two numbers

def comparing2(a, b): if a > b: return f”{a} is greater than {b}” elif
b > a: return f”{b} is greater than {a}” return “Both numbers are equal”

3. Even or odd

def evenOdd(a): return f”{a} is even” if a % 2 == 0 else f”{a} is odd”

4. Grade through average of three subjects

def avggrade(a, b, c): avg = (a + b + c) / 3 if avg >= 90: grade = “A+”
elif avg >= 80: grade = “A” elif avg >= 70: grade = “A-” elif avg >= 60:
grade = “B+” elif avg >= 50: grade = “B” else: return f”Failed with
average {avg}” return f”Grade: {grade}, Average: {avg}”

5. Natural numbers 1 to 10

def naturalnumbers10(): return list(range(1, 11))

6. Natural numbers 10 to 1

def naturalnumbers10rev(): return list(range(10, 0, -1))

7. First ten even natural numbers

def evennaturalnumbers10(): return [i * 2 for i in range(1, 11)]

8. Numbers in range

def inrange(initial, final): return list(range(initial, final + 1))

9. Multiplication table

def mathtable(x): return “”.join([f”{x} x {i} = {x * i}” for i in
range(1, 11)])

10. Prime or not

def primeornot(a): if a <= 1: return “Not a prime number” for i in
range(2, int(a ** 0.5) + 1): if a % i == 0: return “Not prime” return
“Prime”

11. Sum of digits

def sumofdigits(a): a = abs(a) total = 0 while a > 0: total += a % 10 a
//= 10 return total

12. First 100 prime numbers

def primestill100(): primes = [] num = 2 while len(primes) < 100:
is_prime = True for i in range(2, int(num ** 0.5) + 1): if num % i == 0:
is_prime = False break if is_prime: primes.append(num) num += 1 return
primes

13. Lucky number (digital root)

def lucky_number(a): while a > 9: s = 0 while a > 0: s += a % 10 a //=
10 a = s return a

14. Reverse a number

def revnum(a): return int(str(a)[::-1])

15. Palindrome number

def palindromenum(a): return “Palindrome” if a == revnum(a) else “Not a
palindrome”

16. Factorial

def factorial(a): if a < 0: return “Not defined” fact = 1 for i in
range(1, a + 1): fact *= i return fact

17. NCR combinations

def fact(n): f = 1 for i in range(1, n + 1): f *= i return f

def ncr(n, r): if r > n: return 0 return fact(n) // (fact(r) * fact(n -
r))

18. Convert number to words (0–999)

def number_to_words(n): ones = [“Zero”, “One”, “Two”, “Three”, “Four”,
“Five”, “Six”, “Seven”, “Eight”, “Nine”] teens = [“Ten”, “Eleven”,
“Twelve”, “Thirteen”, “Fourteen”, “Fifteen”, “Sixteen”, “Seventeen”,
“Eighteen”, “Nineteen”] tens = [““,”“,”Twenty”, “Thirty”, “Forty”,
“Fifty”, “Sixty”, “Seventy”, “Eighty”, “Ninety”]

    if n < 10:
        return ones[n]
    if n < 20:
        return teens[n - 10]
    if n < 100:
        return tens[n // 10] + (f" {ones[n % 10]}" if n % 10 != 0 else "")
    if n < 1000:
        hundred_part = ones[n // 100] + " Hundred"
        remainder = n % 100
        return hundred_part if remainder == 0 else f"{hundred_part} {number_to_words(remainder)}"
