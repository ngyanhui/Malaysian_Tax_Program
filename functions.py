import pandas as pd
import os

# ------------------------------------------------------
# Verify user IC + password
# ------------------------------------------------------
def verify_user(ic_number, password):
    if len(ic_number) == 12 and ic_number.isdigit():
        return password == ic_number[-4:]
    return False

# ------------------------------------------------------
# Check if user already registered
# ------------------------------------------------------
def user_exists(ic_number, filename):
    if not os.path.exists(filename):
        return False
    df = pd.read_csv(filename, dtype=str)
    return ic_number in df["IC Number"].values

# ------------------------------------------------------
# Malaysian Tax Calculation
# ------------------------------------------------------
def calculate_tax(income, tax_relief):
    taxable = income - tax_relief
    if taxable <= 0:
        return 0.0
    
    # LHDN progressive tax brackets for resident individuals (YA 2025/2026)
    brackets = [
        (5000, 0.00),          # first RM 5,000 → 0% :
        (20000, 0.01),         # RM 5,001 – 20,000 → 1% 
        (35000, 0.03),         # RM 20,001 – 35,000 → 3% 
        (50_000, 0.06),        # RM 35,001 – 50,000 → 6% 
        (70_000, 0.11),        # RM 50,001 – 70,000 → 11%
        (100_000, 0.19),       # RM 70,001 – 100,000 → 19%
        (400_000, 0.25),       # RM 100,001 – 400,000 → 25% 
        (600_000, 0.26),       # RM 400,001 – 600,000 → 26% 
        (2_000_000, 0.28),     # RM 600,001 – 2,000,000 → 28%
        (float('inf'), 0.30)   # Above RM 2,000,000 → 30% 
    ]
    tax = 0.0
    remaining = taxable
    previous = 0
    for limit, rate in brackets:
        if remaining > (limit - previous):
            portion = limit - previous
            tax += portion * rate
            remaining -= portion
            previous = limit
        else:
            tax += remaining * rate
            break
    return tax

# ------------------------------------------------------
# Save to CSV (add or update)
# ------------------------------------------------------
def save_to_csv(data, filename):
    if os.path.exists(filename):
        df = pd.read_csv(filename, dtype=str)
        if data["IC Number"] in df["IC Number"].values:
            df.loc[df["IC Number"] == data["IC Number"], ["Income", "Tax Relief", "Tax Payable"]] = \
                [data.get("Income", ""), data.get("Tax Relief", ""), data.get("Tax Payable", "")]
            df.to_csv(filename, index=False)
            print("Existing record updated.\n")
            return
        else:
            df = pd.concat([df, pd.DataFrame([data], dtype=str)], ignore_index=True)
            df.to_csv(filename, index=False)
            print("New record added to CSV.\n")
    else:
        df = pd.DataFrame([data], dtype=str)
        df.to_csv(filename, index=False)
        print("Data saved to new CSV file.\n")

# ------------------------------------------------------
# Read from CSV
# ------------------------------------------------------
def read_from_csv(filename):
    if not os.path.exists(filename):
        return None
    return pd.read_csv(filename, dtype=str)