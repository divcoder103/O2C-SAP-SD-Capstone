# transactions/quotation.py — T-Code: VA21
from utils.helpers import gen_doc_no, future_date
from utils.display import section, print_success, print_error

GST_RATE = 0.18

class Quotation:
    def __init__(self, inquiry, unit_price, validity_days=30):
        self.doc_no      = gen_doc_no("QT")
        self.inquiry     = inquiry
        self.unit_price  = unit_price
        self.quantity    = inquiry.quantity
        self.net_value   = unit_price * inquiry.quantity
        self.gst_amount  = round(self.net_value * GST_RATE, 2)
        self.total_value = round(self.net_value + self.gst_amount, 2)
        self.valid_until = future_date(validity_days)
        self.status      = "Sent to Customer"

    def display(self):
        print(f"    Quotation No  : {self.doc_no}")
        print(f"    Ref. Inquiry  : {self.inquiry.doc_no}")
        print(f"    Customer      : {self.inquiry.customer.name}")
        print(f"    Material      : {self.inquiry.material.description}")
        print(f"    Quantity      : {self.quantity} {self.inquiry.material.uom}")
        print(f"    Unit Price    : INR {self.unit_price:,.2f}")
        print(f"    Net Value     : INR {self.net_value:,.2f}")
        print(f"    GST (18%)     : INR {self.gst_amount:,.2f}")
        print(f"    Total Value   : INR {self.total_value:,.2f}")
        print(f"    Valid Until   : {self.valid_until}")
        print(f"    Status        : {self.status}")

def create_quotation(inquiry):
    section("STEP 2 — CREATE QUOTATION  [T-Code: VA21]")
    print(f"  Creating quotation for Inquiry: {inquiry.doc_no}\n")
    suggested = inquiry.material.price
    print(f"  Suggested Unit Price (from Material Master): INR {suggested:,.0f}")
    try:
        raw = input(f"  Enter Unit Price (press Enter to use INR {suggested}): ").strip()
        unit_price = float(raw) if raw else suggested
        if unit_price <= 0:
            print_error("Price must be positive.")
            return None
        qt = Quotation(inquiry, unit_price)
        inquiry.status = "Quotation Created"
        print_success(f"Quotation Created: {qt.doc_no}")
        qt.display()
        return qt
    except ValueError:
        print_error("Invalid price entered.")
        return None
