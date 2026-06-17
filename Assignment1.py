print("from\nRubangakene Emmanuel Brady\t 24/U/10929/EVE\n")
print("===== BILL SPLIT CALCULATOR =====")

# Input validation for bill amount
while True:
    try:
        bill_amount = float(input("Enter total bill amount: "))
        if bill_amount > 0:
            break
        else:
            print("Bill amount must be greater than 0.")
    except ValueError:
        print("Please enter a valid number.")

# Input validation for number of people
while True:
    try:
        people = int(input("Enter number of people: "))
        if people > 0:
            break
        else:
            print("Number of people must be greater than 0.")
    except ValueError:
        print("Please enter a valid whole number.")

# Tip selection
print("\nChoose a tip percentage:")
print("1. 10%")
print("2. 15%")
print("3. 20%")
print("4. Custom")

choice = input("Select option (1-4): ")

if choice == "1":
    tip_percent = 10
elif choice == "2":
    tip_percent = 15
elif choice == "3":
    tip_percent = 20
elif choice == "4":
    while True:
        try:
            tip_percent = float(input("Enter custom tip percentage: "))
            if tip_percent >= 0:
                break
            else:
                print("Tip percentage cannot be negative.")
        except ValueError:
            print("Please enter a valid number.")
else:
    print("Invalid choice. Defaulting to 10%.")
    tip_percent = 10

# Calculations
tip_amount = bill_amount * (tip_percent / 100)
total_bill = bill_amount + tip_amount
per_person = total_bill / people

# Receipt
print("\n" + "=" * 35)
print("          RECEIPT")
print("=" * 35)
print(f"Bill Amount:      ${bill_amount:.2f}")
print(f"Tip Percentage:   {tip_percent}%")
print(f"Tip Amount:       ${tip_amount:.2f}")
print(f"Total Bill:       ${total_bill:.2f}")
print(f"Number of People: {people}")
print(f"Each Person Pays: ${per_person:.2f}")
print("=" * 35)
print("Thank you!")