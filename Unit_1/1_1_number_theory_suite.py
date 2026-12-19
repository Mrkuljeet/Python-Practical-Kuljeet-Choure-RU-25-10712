# Name: Kuljeet Choure
# Roll Number: RU-25-10712
# Unit: Unit 1
# Question Number: 1.1 - Menu-Driven Number Theory & Pattern Suite

"""Menu-driven console utility for prime factorization, Armstrong/palindrome
checks, GCD/LCM calculation, and nested-loop numeric pyramid patterns."""


def get_valid_int(prompt: str, min_value: int | None = None, max_value: int | None = None) -> int:
    """Prompt until the user enters a valid integer within optional bounds."""
    while True:
        raw_input_str = input(prompt).strip()
        try:
            value = int(raw_input_str)
        except ValueError:
            print("Invalid input: please enter a valid integer.")
            continue

        if min_value is not None and value < min_value:
            print(f"Value must be at least {min_value}.")
            continue
        if max_value is not None and value > max_value:
            print(f"Value must be at most {max_value}.")
            continue
        return value


def is_prime(num: int) -> bool:
    """Return True if num is prime, otherwise False."""
    if num <= 1:
        return False
    if num == 2:
        return True
    if num % 2 == 0:
        return False

    limit = int(num ** 0.5) + 1
    for divisor in range(3, limit, 2):
        if num % divisor == 0:
            return False
    return True


def prime_factors(num: int) -> list[int]:
    """Return the list of prime factors of a positive integer (> 1)."""
    factors: list[int] = []
    remaining = num

    while remaining % 2 == 0:
        factors.append(2)
        remaining //= 2

    divisor = 3
    while divisor * divisor <= remaining:
        while remaining % divisor == 0:
            factors.append(divisor)
            remaining //= divisor
        divisor += 2

    if remaining > 2:
        factors.append(remaining)
    return factors


def handle_prime_analysis() -> None:
    """(a) Perform prime check and prime factorization."""
    number = get_valid_int("Enter an integer (>= 0) to analyze: ", min_value=0)
    prime_status = is_prime(number)
    print(f"\nNumber: {number} (type: {type(number).__name__})")
    print(f"Prime Status: {'Prime' if prime_status else 'Not Prime'}")

    if number <= 1:
        print("Prime Factors: None (numbers <= 1 have no prime factors).")
    else:
        factors = prime_factors(number)
        factor_expr = " * ".join(str(f) for f in factors)
        print(f"Prime Factors: {factors} -> {number} = {factor_expr}")


def is_armstrong(num: int) -> bool:
    """Return True if non-negative integer num equals the sum of its digits^k."""
    if num < 0:
        return False
    digits_str = str(num)
    power = len(digits_str)
    total = 0
    temp = num
    while temp > 0:
        digit = temp % 10
        total += digit ** power
        temp //= 10
    return total == num


def is_palindrome_number(num: int) -> bool:
    """Return True if non-negative integer num reads the same forwards and backwards."""
    if num < 0:
        return False
    original = num
    reversed_num = 0
    temp = num
    while temp > 0:
        reversed_num = (reversed_num * 10) + (temp % 10)
        temp //= 10
    return original == reversed_num


def handle_armstrong_palindrome() -> None:
    """(b) Verify Armstrong and Palindrome properties."""
    number = get_valid_int("Enter a non-negative integer: ", min_value=0)
    armstrong_flag = is_armstrong(number)
    palindrome_flag = is_palindrome_number(number)

    print(f"\nVerification Results for {number}:")
    print(f"  Armstrong Number : {'Yes' if armstrong_flag else 'No'}")
    print(f"  Palindrome Number: {'Yes' if palindrome_flag else 'No'}")


def calculate_gcd(a: int, b: int) -> int:
    """Compute GCD using Euclidean division with the modulus (%) operator."""
    x, y = a, b
    while y != 0:
        x, y = y, x % y
    return x


def handle_gcd_lcm() -> None:
    """(c) Calculate GCD and LCM using arithmetic and modulus operators."""
    first = get_valid_int("Enter first positive integer : ", min_value=1)
    second = get_valid_int("Enter second positive integer: ", min_value=1)

    gcd_val = calculate_gcd(first, second)
    lcm_val = (first * second) // gcd_val

    print(f"\nResults for ({first}, {second}):")
    print(f"  GCD: {gcd_val}")
    print(f"  LCM: {lcm_val}")


def handle_numeric_pyramid() -> None:
    """(d) Print a centered symmetric numeric pyramid using nested loops."""
    rows = get_valid_int("Enter number of rows (1 to 15): ", min_value=1, max_value=15)
    print("\nNumeric Pyramid Pattern:")
    for row in range(1, rows + 1):
        # Print leading spacing for symmetric alignment
        for _ in range(rows - row):
            print("  ", end="")
        # Ascending sequence from 1 to row
        for num in range(1, row + 1):
            print(f"{num} ", end="")
        # Descending sequence from row - 1 down to 1
        for num in range(row - 1, 0, -1):
            print(f"{num} ", end="")
        print()


def display_menu() -> None:
    """Print the main console menu."""
    print("\n" + "=" * 54)
    print("   UNIT 1.1: NUMBER THEORY & PATTERN SUITE")
    print("=" * 54)
    print("  1 (a). Prime Check & Prime Factorization")
    print("  2 (b). Armstrong & Palindrome Verification")
    print("  3 (c). GCD & LCM Calculator")
    print("  4 (d). Nested-Loop Numeric Pyramid Pattern")
    print("  5 (e). Future Analytics Module (Placeholder)")
    print("  6 (q). Exit")
    print("=" * 54)


def main() -> None:
    """Run the main menu loop demonstrating continue, pass, and break."""
    while True:
        display_menu()
        choice = input("Select an option (1-6 or a-e/q): ").strip().lower()

        if choice in ("1", "a"):
            handle_prime_analysis()
        elif choice in ("2", "b"):
            handle_armstrong_palindrome()
        elif choice in ("3", "c"):
            handle_gcd_lcm()
        elif choice in ("4", "d"):
            handle_numeric_pyramid()
        elif choice in ("5", "e"):
            # Reserved placeholder for a future syllabus extension
            pass
            print("\n[Info] Option 5 is reserved as a future placeholder.")
        elif choice in ("6", "q", "exit"):
            print("\nExiting Number Theory & Pattern Suite. Goodbye!")
            break
        else:
            print("\nInvalid choice! Please select a valid option (1-6).")
            continue


if __name__ == "__main__":
    main()
