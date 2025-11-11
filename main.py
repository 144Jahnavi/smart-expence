import json, os, time, calendar
from datetime import datetime

EXP_FILE, LOG_FILE = "expenses.json", "app_log.txt"

def log_and_time(func):
    def wrap(*a, **k):
        s, st = time.time(), datetime.now().strftime("%Y-%m-%d %H:%M:%S")  # s in seconds
        print(f"\n>>> {func.__name__} started at {st}")
        r = func(*a, **k)
        d = time.time() - s 
        open(LOG_FILE, "a", encoding="utf-8").write(f"{st} | {func.__name__} | {d:.4f}s\n")
        return r
    return wrap

def load_exp():
    if not os.path.exists(EXP_FILE): 
        json.dump([], open(EXP_FILE, "w"))
    try: 
        return json.load(open(EXP_FILE))
    except: 
        json.dump([], open(EXP_FILE, "w"))
        return []

def save_exp(d): 
    json.dump(d, open(EXP_FILE, "w"), indent=2)

@log_and_time
def add_exp():
    dt = input("Date (YYYY-MM-DD) ").strip() or datetime.now().strftime("%Y-%m-%d")
    try: 
        datetime.strptime(dt, "%Y-%m-%d")#4
    except: 
        print("Invalid date."); return
    cat = input("Category: ").strip() or "Other"
    try: 
        amt = float(input("Amount: "))
    except: 
        print("Invalid amount.") 
        return
    desc = input("Description: ").strip()
    d = load_exp()
    d.append({"date": dt, "category": cat, "amount": amt, "description": desc})
    save_exp(d); print("✅ Added!")

@log_and_time
def view_exp():
    d = load_exp()
    if not d: 
        print("No expenses.")
        return #2
    d.sort(key=lambda x: x["date"])
    tot = 0
    print("\nDate        | Category   | Amount    |    Description"); print("-"*50)
    for e in d:
        tot += e["amount"]
        print(f"{e['date']:<12}| {e['category']:<9}| ₹{e['amount']:>7.2f} | {e['description']}")#3
    print("-"*50, f"\nTotal = ₹{tot:.2f}")

@log_and_time
def monthly_sum():
    try:
        month, year = map(int, input("Enter month and year (MM YYYY): ").split())
    except:
        print("Invalid input.")
        return

    d, s, tot = load_exp(), {}, 0
    for e in d:
        try:
            dd = datetime.strptime(e["date"], "%Y-%m-%d") #5 
        except:
            continue
        if dd.month == month and dd.year == year:# 6
            s[e["category"]] = s.get(e["category"], 0) + e["amount"]
            tot += e["amount"]

    mn = calendar.month_name[month]
    print(f"\n*** {mn} {year} Summary ***")
    for k, v in s.items():
        print(f"{k}: ₹{v:.2f}")
    print("-" * 30, f"\nTotal: ₹{tot:.2f}")
    print(f"✔ Summary displayed for {mn} {year}.")

def main():
    while True:
        print("\n===== SMART EXPENSE TRACKER =====\n1) Add Expense 2) View Expenses 3) Summary  4) Exit")
        c = input("Choice: ").strip()
        if c=="1": add_exp()
        elif c=="2": view_exp()
        elif c=="3": monthly_sum()
        elif c=="4": break
        else: print("Invalid.")

if __name__ == "__main__": main()
#  add_exp()
#  view_exp()
#  monthly_sum()
