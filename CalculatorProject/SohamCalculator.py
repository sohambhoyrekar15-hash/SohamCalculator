import math

# ---------------- BASIC CALCULATOR ----------------
def basic_calculator():
    print("\n--- Basic Calculator ---")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")

    choice = int(input("Enter choice (1-4): "))
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))

    if choice == 1:
        print("Result =", a + b)
    elif choice == 2:
        print("Result =", a - b)
    elif choice == 3:
        print("Result =", a * b)
    elif choice == 4:
        if b != 0:
            print("Result =", a / b)
        else:
            print("Error: Division by zero")
    else:
        print("Invalid choice!")


# ---------------- SCIENTIFIC CALCULATOR ----------------
def scientific_calculator():
    print("\n--- Scientific Calculator ---")
    print("1. Square Root")
    print("2. Power")
    print("3. Sine")
    print("4. Cosine")
    print("5. Tangent")
    print("6. Logarithm (base e)")

    choice = int(input("Enter choice (1-6): "))
    x = float(input("Enter value: "))

    if choice == 1:
        print("Result =", math.sqrt(x))
    elif choice == 2:
        y = float(input("Enter power: "))
        print("Result =", pow(x, y))
    elif choice == 3:
        print("Result =", math.sin(math.radians(x)))
    elif choice == 4:
        print("Result =", math.cos(math.radians(x)))
    elif choice == 5:
        print("Result =", math.tan(math.radians(x)))
    elif choice == 6:
        print("Result =", math.log(x))
    else:
        print("Invalid choice!")


# ---------------- SIP CALCULATOR ----------------
# Formula: A = P * [(1+r)^n - 1]/r  where P = monthly investment
def sip_calculator():
    print("\n--- SIP Calculator ---")
    P = float(input("Monthly Investment Amount (₹): "))
    r = float(input("Expected Annual Return (%): ")) / 100 / 12
    n = int(input("Investment Period (years): ")) * 12

    A = P * ((1 + r) ** n - 1) / r
    invested = P * n
    gain = A - invested

    print(f"Total Invested Amount = ₹{invested:.2f}")
    print(f"Future Value = ₹{A:.2f}")
    print(f"Total Gain = ₹{gain:.2f}")


# ---------------- EMI CALCULATOR ----------------
# EMI = [P*r*(1+r)^n] / [(1+r)^n - 1]
def emi_calculator():
    print("\n--- EMI Calculator ---")
    P = float(input("Loan Amount (₹): "))
    annual_rate = float(input("Interest Rate (% per year): "))
    years = int(input("Loan Tenure (years): "))

    r = annual_rate / (12 * 100)
    n = years * 12

    EMI = (P * r * (1 + r) ** n) / ((1 + r) ** n - 1)

    print(f"Monthly EMI = ₹{EMI:.2f}")


# ---------------- INSURANCE PREMIUM (Simple Estimate) ----------------
def insurance_calculator():
    print("\n--- Insurance Premium Calculator ---")
    SI = float(input("Sum Assured (₹): "))
    age = int(input("Age: "))
    term = int(input("Policy Term (years): "))

    base_rate = 0.01  # 1% of sum assured
    age_loading = (age - 30) * 0.0005 if age > 30 else 0
    final_rate = base_rate + age_loading

    annual_premium = SI * final_rate
    total = annual_premium * term

    print(f"Annual Premium = ₹{annual_premium:.2f}")
    print(f"Total Premium Paid Over Term = ₹{total:.2f}")


# ---------------- MAIN MENU ----------------
def main():
    while True:
        print("\n========== Multi Calculator ==========")
        print("1. Basic Calculator")
        print("2. Scientific Calculator")
        print("3. SIP Calculator")
        print("4. EMI Calculator")
        print("5. Insurance Calculator")
        print("6. Exit")

        choice = int(input("Enter your choice (1-6): "))

        if choice == 1:
            basic_calculator()
        elif choice == 2:
            scientific_calculator()
        elif choice == 3:
            sip_calculator()
        elif choice == 4:
            emi_calculator()
        elif choice == 5:
            insurance_calculator()
        elif choice == 6:
            print("Thank you for using the calculator. Goodbye!")
            break
        else:
            print("Invalid choice! Please select again.")


if __name__ == "__main__":
    main()
