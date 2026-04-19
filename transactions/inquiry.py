# transactions/inquiry.py — T-Code: VA11
from utils.helpers import gen_doc_no, today, pick_from
from utils.display import section, print_success, print_error

_all_inquiries = []

class Inquiry:
    def __init__(self, customer, material, quantity):
        self.doc_no   = gen_doc_no("INQ")
        self.customer = customer
        self.material = material
        self.quantity = quantity
        self.date     = today()
        self.status   = "Open"

    def display(self):
        print(f"    Inquiry No    : {self.doc_no}")
        print(f"    Customer      : {self.customer.name} ({self.customer.cust_id})")
        print(f"    Material      : {self.material.description} ({self.material.mat_id})")
        print(f"    Quantity      : {self.quantity} {self.material.uom}")
        print(f"    Date          : {self.date}")
        print(f"    Status        : {self.status}")

def create_inquiry(customers, materials):
    section("STEP 1 — CREATE INQUIRY  [T-Code: VA11]")
    print("  Customer wants to inquire about a product.\n")
    try:
        customer = pick_from(customers, "Customer")
        material = pick_from(materials, "Material")
        while True:
            try:
                qty = int(input(f"\n  Enter Quantity ({material.uom}): "))
                if qty > 0: break
                print("  Quantity must be positive.")
            except ValueError:
                print("  Please enter a valid number.")

        inq = Inquiry(customer, material, qty)
        _all_inquiries.append(inq)
        print_success(f"Inquiry Created: {inq.doc_no}")
        inq.display()
        return inq
    except KeyboardInterrupt:
        print_error("Inquiry creation cancelled.")
        return None
