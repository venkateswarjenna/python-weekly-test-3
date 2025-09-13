# Q1. Compute Geometric Values (Math Module)
import math
def circle_geometry(radius):
    area = round(math.pi * radius ** 2, 2)
    circumference = round(2 * math.pi * radius, 2)
    return (area, circumference)

# Test
print(circle_geometry(7))     # (153.94, 43.98)
print(circle_geometry(2.5))   # (19.63, 15.71)


# Q2. Random Team Picker (Random Module)
import random
def pick_random_team(members, team_size):
    return random.sample(members, team_size)

# Test
print(pick_random_team(["Alice", "Bob", "Charlie", "David"], 2))
print(pick_random_team(["A", "B", "C", "D", "E"], 3))


# Q3. Temperature Alert (Lambda + Filter)
def temperature_alert(temps):
    return list(filter(lambda x: x > 40, temps))

# Test
print(temperature_alert([36, 42, 39, 45, 41]))   # [42, 45, 41]
print(temperature_alert([30, 32, 38]))           # []


# Q4. Identify Prime Numbers (Recursion)
def is_prime(n, i=2):
    if n <= 2:
        return True if n == 2 else False
    if n % i == 0:
        return False
    if i * i > n:
        return True
    return is_prime(n, i + 1)

# Test
print(is_prime(11))   # True
print(is_prime(15))   # False


# Q5. Reverse Digits (Recursion)
def reverse_number(n, rev=0):
    if n == 0:
        return rev
    return reverse_number(n // 10, rev * 10 + n % 10)

# Test
print(reverse_number(1234))   # 4321
print(reverse_number(450))    # 54


# Q6. Filter by Starting Letter (Lambda + Filter)
def filter_by_letter(words, letter):
    return list(filter(lambda x: x.startswith(letter), words))

# Test
print(filter_by_letter(["cat", "car", "bat", "apple"], "c"))  
print(filter_by_letter(["apple", "banana", "apricot"], "a"))  


# Q7. Create Your Own Utility Module (User-Defined Module)
# ---- string_utils.py ----
def is_palindrome(word):
    return word == word[::-1]

def capitalize_words(text):
    return " ".join([w.capitalize() for w in text.split()])

# ---- main program ----
import string_utils
print(string_utils.is_palindrome("madam"))       # True
print(string_utils.capitalize_words("hello world"))  # Hello World


# Q8. Remove Duplicates Case-Insensitive (Set + Lambda)
def remove_duplicates(words):
    return list({w.lower() for w in words})

# Test
print(remove_duplicates(["Apple", "apple", "Banana", "BANANA", "Cherry"]))


# Q9. Countdown Timer (Generator)
def countdown(n):
    while n >= 0:
        yield n
        n -= 1

# Test
print(list(countdown(3)))  # [3, 2, 1, 0]
print(list(countdown(5)))  # [5, 4, 3, 2, 1, 0]


# Q10. Nested Sum (Recursion)
def nested_sum(lst):
    total = 0
    for item in lst:
        if isinstance(item, list):
            total += nested_sum(item)
        else:
            total += item
    return total

# Test
print(nested_sum([1, [2, 3], 4]))          # 10
print(nested_sum([1, 2, [3, [4, 5]]]))    # 15
