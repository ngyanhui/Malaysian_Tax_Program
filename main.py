from functions import verify_user, calculate_tax, save_to_csv, read_from_csv, user_exists

FILENAME = r"C:/Users/User/OneDrive/Desktop/Malaysian_Tax_Program/tax_records.csv"

while True:
    # ---------------------------
    # Main Menu
    # ---------------------------
    print("\n" + "="*40)
    print("       MALAYSIAN TAX INPUT PROGRAM")
    print("="*40)
    print("1. Register")
    print("2. Login and Calculate Tax")
    print("3. Show Saved Tax Records")
    print("4. Exit")
    print("="*40)
    
    choice = input("Choose an option (1-4): ")

    # ---------------------------
    # 1. Register
    # ---------------------------
    if choice == "1":
        print("\n--- User Registration ---")
        ic = input("Enter your 12-digit IC number: ").strip()
        if len(ic) != 12 or not ic.isdigit():
            print("❌ Invalid IC. Must be 12 digits.\n")
            continue
        if user_exists(ic, FILENAME):
            print("⚠️ This IC is already registered!\n")
            continue
        password = ic[-4:]
        print("✅ Registration successful!")
        print(f"Your password is the last 4 digits of IC: {password}")
        save_to_csv({"IC Number": ic, "Income": "0", "Tax Relief": "0", "Tax Payable": "0"}, FILENAME)

    # ---------------------------
    # 2. Login & Calculate Tax
    # ---------------------------
    elif choice == "2":
        print("\n--- User Login ---")
        ic = input("Enter your IC number: ").strip()
        if not user_exists(ic, FILENAME):
            print("⚠️ You are not registered! Please register first.\n")
            continue
        password = input("Enter password (last 4 digits of IC): ").strip()
        if not verify_user(ic, password):
            print("❌ Incorrect password.\n")
            continue

        print("✅ Login successful!\n")

        try:
            income = float(input("Enter your yearly income (RM): "))
            relief = float(input("Enter total tax relief (RM): "))
        except ValueError:
            print("❌ Invalid input. Please enter numbers only.\n")
            continue

        tax = calculate_tax(income, relief)
        print("\n" + "-"*40)
        print(f"💰 Calculated Tax Payable: RM {tax:.2f}")
        print("-"*40 + "\n")

        save_to_csv({
            "IC Number": ic,
            "Income": str(income),
            "Tax Relief": str(relief),
            "Tax Payable": str(tax)
        }, FILENAME)

    # ---------------------------
    # 3. Show Saved Records
    # ---------------------------
    elif choice == "3":
        print("\n--- Saved Tax Records ---")
        df = read_from_csv(FILENAME)
        if df is None or df.empty:
            print("No records found.\n")
        else:
            print(df.to_string(index=False))
            print()

    # ---------------------------
    # 4. Exit
    # ---------------------------
    elif choice == "4":
        print("\nThank you for using the Malaysian Tax Program. Goodbye!")
        break

    else:
        print("❌ Invalid choice. Please try again.\n")