# Assignment 2: E-commerce Platform with Login System and Price Calculator
# Uses nested conditions, control structures, and user roles

# ─────────────────────────────────────────────
# USER CREDENTIALS AND ACCESS LEVELS
# ─────────────────────────────────────────────
users = {
    "admin":    {"password": "admin123",    "role": "Admin"},
    "john":     {"password": "cust456",     "role": "Customer"},
    "sarah":    {"password": "cust789",     "role": "Customer"},
    "cashier1": {"password": "cash321",     "role": "Cashier"},
}

# ─────────────────────────────────────────────
# VALID COUPON CODES AND THEIR DISCOUNTS
# ─────────────────────────────────────────────
coupon_codes = {
    "SAVE10":  10,   # 10% discount
    "SAVE20":  20,   # 20% discount
    "WELCOME": 15,   # 15% discount for new customers
}

# ─────────────────────────────────────────────
# TAX RATES BASED ON LOCATION
# ─────────────────────────────────────────────
tax_rates = {
    "Uganda":   0.18,   # 18% VAT
    "Kenya":    0.16,   # 16% VAT
    "Tanzania": 0.15,   # 15% VAT
    "Rwanda":   0.18,   # 18% VAT
    "Other":    0.20,   # 20% default
}

# ─────────────────────────────────────────────
# LOGIN SYSTEM
# ─────────────────────────────────────────────
def login():
    print("=" * 45)
    print("     WELCOME TO SHOPEASE E-COMMERCE")
    print("=" * 45)

    max_attempts = 3
    attempts = 0

    while attempts < max_attempts:
        username = input("\nEnter username: ").strip().lower()
        password = input("Enter password: ").strip()

        if username in users:
            if users[username]["password"] == password:
                role = users[username]["role"]
                print(f"\n✅ Login successful! Welcome, {username.capitalize()} ({role})")
                return username, role
            else:
                print("❌ Incorrect password.")
        else:
            print("❌ Username not found.")

        attempts += 1
        remaining = max_attempts - attempts
        if remaining > 0:
            print(f"   {remaining} attempt(s) remaining.")

    print("\n🚫 Maximum login attempts reached. Access denied.")
    return None, None


# ─────────────────────────────────────────────
# PRICE CALCULATOR
# ─────────────────────────────────────────────
def calculate_price():
    print("\n" + "─" * 45)
    print("         PRODUCT PRICE CALCULATOR")
    print("─" * 45)

    # --- Get subtotal ---
    while True:
        try:
            subtotal = float(input("\nEnter product subtotal (UGX): "))
            if subtotal <= 0:
                print("   Subtotal must be greater than 0.")
            else:
                break
        except ValueError:
            print("   Please enter a valid number.")

    # --- Automatic discount based on subtotal amount ---
    if subtotal >= 500000:
        auto_discount = 15
        print(f"   🎉 Bulk purchase! You get an automatic {auto_discount}% discount.")
    elif subtotal >= 200000:
        auto_discount = 10
        print(f"   🎉 Large order! You get an automatic {auto_discount}% discount.")
    elif subtotal >= 100000:
        auto_discount = 5
        print(f"   🎉 Good order! You get an automatic {auto_discount}% discount.")
    else:
        auto_discount = 0

    # --- Coupon code ---
    coupon_discount = 0
    coupon_input = input("\nEnter coupon code (or press Enter to skip): ").strip().upper()

    if coupon_input == "":
        print("   No coupon applied.")
    elif coupon_input in coupon_codes:
        coupon_discount = coupon_codes[coupon_input]
        print(f"   ✅ Coupon '{coupon_input}' applied! {coupon_discount}% off.")
    else:
        print(f"   ❌ Invalid coupon code '{coupon_input}'. No coupon discount applied.")

    # Total discount (use whichever is higher — can't stack)
    if coupon_discount > auto_discount:
        total_discount_pct = coupon_discount
        print(f"   Best discount applied: coupon ({coupon_discount}%)")
    else:
        total_discount_pct = auto_discount
        if auto_discount > 0:
            print(f"   Best discount applied: bulk discount ({auto_discount}%)")

    discount_amount = subtotal * (total_discount_pct / 100)
    price_after_discount = subtotal - discount_amount

    # --- Location for tax ---
    print("\nSelect your location for tax calculation:")
    locations = list(tax_rates.keys())
    for i, loc in enumerate(locations, 1):
        print(f"   {i}. {loc} ({tax_rates[loc]*100:.0f}% VAT)")

    while True:
        try:
            loc_choice = int(input("Enter location number: "))
            if 1 <= loc_choice <= len(locations):
                location = locations[loc_choice - 1]
                break
            else:
                print(f"   Enter a number between 1 and {len(locations)}.")
        except ValueError:
            print("   Please enter a valid number.")

    tax_rate = tax_rates[location]
    tax_amount = price_after_discount * tax_rate
    final_price = price_after_discount + tax_amount

    # --- Print Receipt ---
    print("\n" + "=" * 45)
    print("               RECEIPT")
    print("=" * 45)
    print(f"  Subtotal:              UGX {subtotal:>12,.2f}")
    if total_discount_pct > 0:
        print(f"  Discount ({total_discount_pct}%):        UGX {discount_amount:>12,.2f}")
        print(f"  After Discount:        UGX {price_after_discount:>12,.2f}")
    print(f"  Tax ({tax_rate*100:.0f}% VAT - {location}): UGX {tax_amount:>12,.2f}")
    print("  " + "─" * 41)
    print(f"  FINAL PRICE:           UGX {final_price:>12,.2f}")
    print("=" * 45)


# ─────────────────────────────────────────────
# ACCESS CONTROL — WHAT EACH ROLE CAN DO
# ─────────────────────────────────────────────
def admin_menu():
    print("\n📋 ADMIN MENU — Full Access")
    print("  1. Calculate product price")
    print("  2. View all users")
    print("  3. View all coupon codes")
    print("  4. Exit")

    choice = input("Choose an option: ").strip()

    if choice == "1":
        calculate_price()
    elif choice == "2":
        print("\n--- Registered Users ---")
        for u, info in users.items():
            print(f"  {u.capitalize()} | Role: {info['role']}")
    elif choice == "3":
        print("\n--- Active Coupons ---")
        for code, disc in coupon_codes.items():
            print(f"  {code}: {disc}% discount")
    elif choice == "4":
        print("Goodbye!")
    else:
        print("Invalid choice.")


def customer_menu():
    print("\n🛒 CUSTOMER MENU")
    print("  1. Calculate product price")
    print("  2. View available coupons")
    print("  3. Exit")

    choice = input("Choose an option: ").strip()

    if choice == "1":
        calculate_price()
    elif choice == "2":
        print("\n--- Available Coupons ---")
        for code, disc in coupon_codes.items():
            print(f"  {code}: {disc}% discount")
    elif choice == "3":
        print("Goodbye!")
    else:
        print("Invalid choice.")


def cashier_menu():
    print("\n💼 CASHIER MENU")
    print("  1. Calculate product price")
    print("  2. Exit")

    choice = input("Choose an option: ").strip()

    if choice == "1":
        calculate_price()
    elif choice == "2":
        print("Goodbye!")
    else:
        print("Invalid choice.")


# ─────────────────────────────────────────────
# MAIN PROGRAM
# ─────────────────────────────────────────────
def main():
    username, role = login()

    if username is None:
        return  # Login failed

    # Direct user to the right menu based on role
    if role == "Admin":
        admin_menu()
    elif role == "Customer":
        customer_menu()
    elif role == "Cashier":
        cashier_menu()
    else:
        print("Unknown role. Access denied.")


main()