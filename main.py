# 25. Parol kuchliligi
def password_strength(password):
    length = len(password)
    has_upper = any(c.isupper() for c in password)
    has_lower = any(c.islower() for c in password)
    has_digit = any(c.isdigit() for c in password)
    has_special = any(not c.isalnum() for c in password)
    
    score = length + (10 if has_upper else 0) + (10 if has_lower else 0) + \
            (15 if has_digit else 0) + (20 if has_special else 0)
    
    if score >= 60:
        return "Kuchli"
    elif score >= 35:
        return "O‘rta"
    return "Zaif"

# 26. Fibonachchi
def fibonacci(n):
    if n <= 0:
        return 0
    if n == 1:
        return 1
    a, b = 0, 1
    for _ in range(2, n+1):
        a, b = b, a + b
    return b

# 27. Sezar shifri
def caesar_cipher(text, key=3):
    result = ""
    for char in text:
        if char.isupper():
            result += chr((ord(char) - 65 + key) % 26 + 65)
        elif char.islower():
            result += chr((ord(char) - 97 + key) % 26 + 97)
        else:
            result += char
    return result

# 28. Eng ko‘p uchraydigan harf
def most_frequent_letter(text):
    text = text.lower()
    count = {}
    for char in text:
        if char.isalpha():
            count[char] = count.get(char, 0) + 1
    if not count:
        return None
    max_char = max(count, key=count.get)
    return (max_char, count[max_char])

# 29. Raqamlarni saralash
def sort_numbers(numbers):
    return sorted(numbers)

# 30. Fayldagi so‘zlar soni
def count_words_in_file(filename):
    try:
        with open(filename, "r", encoding="utf-8") as f:
            text = f.read()
            return len(text.split())
    except FileNotFoundError:
        return "Xato: Fayl topilmadi!"

# Testlar
print(password_strength("Python2025!"))   # Kuchli
print(fibonacci(10))                      # 55
print(caesar_cipher("Hello", 3))          # Khoor
print(most_frequent_letter("banana"))     # ('a', 3)
print(sort_numbers([5, 2, 8, 1, 9]))      # [1, 2, 5, 8, 9]
print(count_words_in_file("salom.txt"))
