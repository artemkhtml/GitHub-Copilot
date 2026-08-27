# Write a function that checks if a number is prime
def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True 

# Напишите функцию, которая проверяет, является ли число простым
def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

# Write a program that converts a Roman numeral to an integer
def roman_to_int(roman):
    roman_values = {
        'I': 1, 'V': 5, 'X': 10, 'L': 50, 'C': 100, 'D': 500, 'M': 1000
    }
    total = 0
    prev_value = 0
    for char in reversed(roman):
        value = roman_values[char]
        if value < prev_value:
            total -= value
        else:
            total += value
        prev_value = value
    return total

# Write a program that calculates the factorial of a number
def factorial(n):
    if n == 0:
        return 1
    else:
        return n * factorial(n-1)

   # Write a program that generates a blog post based on a given topic
def generate_blog_post(topic):
    # This is a placeholder function. In a real implementation, you would use a language model or other methods to generate content.
    return f"This is a blog post about {topic}. It discusses various aspects of {topic} and provides insights and information." 

def add_numbers(a, b):
    """Складывает два числа и возвращает результат."""
    return a + b