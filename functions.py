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
    brackets = [
        (5000, 0.00),
        (20000, 0.01),
        (35000, 0.03),
        (50000, 0.06),
        (70000, 0.11),
        (100000, 0.19),
        (250000, 0.25),
        (400000, 0.26),
        (600000, 0.28),
        (1000000, 0.30),
        (float('inf'), 0.32)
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