# utils/display.py — UI helpers
import os

def clear(): os.system("cls" if os.name == "nt" else "clear")

def print_banner():
    clear()
    print("\n" + "="*62)
    print("   ORDER-TO-CASH (O2C) SYSTEM — SAP SD SIMULATION")
    print("   KIIT Enterprises Pvt. Ltd.")
    print("   Divyanshu Singh | Roll: 23051746 | B.Tech 2023-2027")
    print("="*62)

def print_menu():
    print("\n  ┌─────────────────────────────────────────┐")
    print("  │           MAIN MENU — O2C PROCESS        │")
    print("  ├─────────────────────────────────────────┤")
    print("  │  1. Create Inquiry          (VA11)       │")
    print("  │  2. Create Quotation        (VA21)       │")
    print("  │  3. Create Sales Order      (VA01)       │")
    print("  │  4. Create Delivery         (VL01N)      │")
    print("  │  5. Post Goods Issue        (VL02N)      │")
    print("  │  6. Create Invoice/Billing  (VF01)       │")
    print("  │  7. Post Payment Receipt    (F-28)       │")
    print("  ├─────────────────────────────────────────┤")
    print("  │  8. View Document Flow                   │")
    print("  │  9. View All Sales Orders                │")
    print("  │  0. Clear Session / Start New            │")
    print("  │  X. Exit                                 │")
    print("  └─────────────────────────────────────────┘")

def print_success(msg): print(f"\n  ✔  {msg}")
def print_error(msg):   print(f"\n  ✘  ERROR: {msg}")
def print_info(msg):    print(f"\n  ℹ  {msg}")
def section(title):
    print(f"\n{'─'*62}")
    print(f"  {title}")
    print(f"{'─'*62}")
