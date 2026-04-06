# SAMI'S PROFESSIONAL CALCULATOR (DAY 1-2)

try:
    # 1. INPUT: Taking the 'letters' and turning them into 'math numbers'
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))

    operation = input(
        "Choose: add, subtract, multiply, divide: ").strip().lower()

    # 2. LOGIC: Handling the math and Edge Cases
    if operation == "add":
        result = num1 + num2
    elif operation == "subtract":
        result = num1 - num2
    elif operation == "multiply":
        result = num1 * num2
    elif operation == "divide":
        # EDGE CASE: Checking for math crimes (Division by Zero)
        if num2 == 0:
            result = "Error: You can't divide by zero!"
        else:
            result = num1 / num2
    else:
        result = "Invalid Operation!"

    # 3. FORMATTING: Returning a clean, professional result
    print(f"--- [CALCULATION RESULT] ---")
    print(f"Answer: {result}")

except ValueError:
    # EDGE CASE: Catching when a user types text instead of numbers
    print("CRITICAL ERROR: Please enter actual numbers, not words!")
