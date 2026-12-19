# Name: Kuljeet Choure
# Roll Number: RU-25-10712
# Unit: Unit 2
# Question Number: 2.2 - Functional Data Pipeline & Recursive Toolkit

"""Menu-driven utility demonstrating recursion (Fibonacci, factorial, sum,
binary search), default/keyword arguments, local vs. global scope, and a
lambda/filter/map data-transformation pipeline."""

TOTAL_OPERATIONS = 0


def increment_global_operations(step: int = 1) -> int:
    """Increment and return the module-level global operation counter."""
    global TOTAL_OPERATIONS
    TOTAL_OPERATIONS += step
    return TOTAL_OPERATIONS


def recursive_fibonacci(n: int) -> int:
    """Return the n-th Fibonacci number (0-indexed) recursively."""
    if n <= 1:
        return n
    return recursive_fibonacci(n - 1) + recursive_fibonacci(n - 2)


def recursive_factorial(n: int) -> int:
    """Return n! recursively for non-negative integers."""
    if n <= 1:
        return 1
    return n * recursive_factorial(n - 1)


def recursive_sum(numbers: list[float]) -> float:
    """Compute the sum of a list of numbers recursively."""
    if not numbers:
        return 0.0
    return numbers[0] + recursive_sum(numbers[1:])


def recursive_binary_search(sorted_nums: list[int], target: int, low: int, high: int) -> int:
    """Return index of target in sorted_nums using recursive binary search, or -1."""
    if low > high:
        return -1
    mid = (low + high) // 2
    if sorted_nums[mid] == target:
        return mid
    if sorted_nums[mid] > target:
        return recursive_binary_search(sorted_nums, target, low, mid - 1)
    return recursive_binary_search(sorted_nums, target, mid + 1, high)


def format_report_entry(label: str, value: object, prefix: str = "[TOOLKIT]", decimals: int = 2) -> str:
    """Demonstrate default and keyword arguments when formatting output."""
    if isinstance(value, float):
        formatted = f"{value:.{decimals}f}"
    else:
        formatted = str(value)
    return f"{prefix} {label}: {formatted}"


def demonstrate_scope_and_arguments() -> None:
    """(b) Demonstrate default arguments, keyword arguments, and local vs. global scope."""
    TOTAL_OPERATIONS = 999  # Local variable shadowing global variable inside this function
    print("\n--- Scope & Arguments Demonstration ---")
    print(f"Local shadowed TOTAL_OPERATIONS inside function : {TOTAL_OPERATIONS}")
    print(f"Actual global TOTAL_OPERATIONS via globals()    : {globals()['TOTAL_OPERATIONS']}")

    # Default arguments call (uses default prefix and decimals)
    print(format_report_entry("Default Args Sample", 123.4567))
    # Keyword arguments call (overrides parameters in arbitrary order)
    print(format_report_entry(decimals=3, value=98.76543, label="Keyword Args Sample", prefix="[CUSTOM]"))

    updated_global = increment_global_operations()
    print(f"Global TOTAL_OPERATIONS after increment()       : {updated_global}")


def run_recursive_menu() -> None:
    """(a) Execute recursive algorithms on user input."""
    print("\n--- Recursive Algorithms ---")
    print("  1. Fibonacci Sequence")
    print("  2. Factorial")
    print("  3. Recursive List Sum")
    print("  4. Recursive Binary Search")
    sub = input("Select recursive tool (1-4): ").strip()

    try:
        if sub == "1":
            terms = int(input("Enter number of Fibonacci terms (1-25): ").strip())
            if terms < 1 or terms > 25:
                print("Please enter a value between 1 and 25.")
                return
            seq = [recursive_fibonacci(i) for i in range(terms)]
            increment_global_operations()
            print(format_report_entry("Fibonacci Sequence", seq, prefix="[RECURSION]"))
        elif sub == "2":
            num = int(input("Enter non-negative integer (0-20): ").strip())
            if num < 0 or num > 20:
                print("Please enter a value between 0 and 20.")
                return
            ans = recursive_factorial(num)
            increment_global_operations()
            print(format_report_entry(f"{num}!", ans, prefix="[RECURSION]"))
        elif sub == "3":
            raw = input("Enter space-separated numbers: ").strip()
            nums = [float(x) for x in raw.split()]
            total = recursive_sum(nums)
            increment_global_operations()
            print(format_report_entry("Recursive Sum", total, prefix="[RECURSION]", decimals=2))
        elif sub == "4":
            raw = input("Enter space-separated integers: ").strip()
            arr = sorted(int(x) for x in raw.split())
            if not arr:
                print("List cannot be empty.")
                return
            target = int(input("Enter target integer to search: ").strip())
            idx = recursive_binary_search(arr, target, 0, len(arr) - 1)
            increment_global_operations()
            print(f"Sorted List : {arr}")
            print(f"Search Result: {'Found at index ' + str(idx) if idx != -1 else 'Not found (-1)'}")
        else:
            print("Invalid recursive option.")
    except ValueError:
        print("Invalid numeric input provided.")


def run_functional_pipeline() -> None:
    """(c) Apply lambda, filter(), and map() transformations to a user-supplied list."""
    raw = input("\nEnter space-separated integers (include negatives, positives, evens/odds): ").strip()
    try:
        user_list = [int(x) for x in raw.split()]
        if not user_list:
            print("Input list cannot be empty.")
            return
        discount_pct = float(input("Enter discount percentage (e.g. 10 for 10%): ").strip())
    except ValueError:
        print("Invalid numeric input.")
        return

    non_negative_vals = list(filter(lambda x: x >= 0, user_list))
    even_vals = list(filter(lambda x: x % 2 == 0, non_negative_vals))
    discounted_vals = list(map(lambda x: round(x * (1.0 - discount_pct / 100.0), 2), non_negative_vals))
    squared_evens = list(map(lambda x: x ** 2, even_vals))

    increment_global_operations()
    print("\n--- Lambda / Filter / Map Pipeline Results ---")
    print(f"Original Input         : {user_list}")
    print(f"Cleaned (Non-Negative) : {non_negative_vals}")
    print(f"Extracted Evens        : {even_vals}")
    print(f"Discounted ({discount_pct:.1f}%)    : {discounted_vals}")
    print(f"Squared Evens          : {squared_evens}")


def main() -> None:
    """Run main menu loop tracking global operation count."""
    while True:
        print("\n" + "=" * 58)
        print("   UNIT 2.2: FUNCTIONAL PIPELINE & RECURSIVE TOOLKIT")
        print(f"   Total Global Operations Executed: {TOTAL_OPERATIONS}")
        print("=" * 58)
        print("  1 (a). Recursive Toolkit (Fibonacci, Factorial, Sum, Binary Search)")
        print("  2 (b). Default/Keyword Args & Local vs. Global Scope Demo")
        print("  3 (c). Functional Pipeline (lambda, filter, map)")
        print("  4 (q). Exit")
        print("=" * 58)

        choice = input("Select an option (1-4): ").strip().lower()
        if choice in ("1", "a"):
            run_recursive_menu()
        elif choice in ("2", "b"):
            demonstrate_scope_and_arguments()
        elif choice in ("3", "c"):
            run_functional_pipeline()
        elif choice in ("4", "q", "exit"):
            print(f"\nExiting toolkit. Total operations recorded: {TOTAL_OPERATIONS}")
            break
        else:
            print("Invalid option. Please choose 1-4.")


if __name__ == "__main__":
    main()
