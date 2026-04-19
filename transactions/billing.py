# transactions/billing.py — T-Code: VF01
from utils.helpers import gen_doc_no, future_date
from utils.display import section, print_success, print_error, print_info

class BillingDocument:
    def __init__(self, delivery):
        so               = delivery.sales_order
        self.doc_no      = gen_doc_no("BILL")
        self.delivery    = delivery
        self.customer    = so.customer
        self.material    = so.material
        self.quantity    = so.quantity
        self.net_value   = so.net_value
        self.gst_amount  = so.gst_amount
        self.total_value = so.total_value
        self.due_date    = future_date(30)
        self.status      = "Open"
        # Update customer open balance
        self.customer.open_balance += self.total_value

    def display(self):
        print(f"    Invoice No    : {self.doc_no}")
        print(f"    Ref. Delivery : {self.delivery.doc_no}")
        print(f"    Customer      : {self.customer.name}")
        print(f"    Material      : {self.material.description}")
        print(f"    Quantity      : {self.quantity} {self.material.uom}")
        print(f"    Net Value     : INR {self.net_value:,.2f}")
        print(f"    GST (18%)     : INR {self.gst_amount:,.2f}")
        print(f"    Total Value   : INR {self.total_value:,.2f}")
        print(f"    Payment Due   : {self.due_date}")
        print(f"    Status        : {self.status}")

def create_billing(delivery):
    section("STEP 6 — CREATE BILLING / INVOICE  [T-Code: VF01]")
    print(f"  Creating Invoice for Delivery: {delivery.doc_no}\n")

    bill = BillingDocument(delivery)
    delivery.sales_order.status = "Billed"

    print_info(f"Accounting Entry Posted:")
    print(f"      Customer A/c  Dr  INR {bill.total_value:,.2f}")
    print(f"      Revenue A/c   Cr  INR {bill.net_value:,.2f}")
    print(f"      GST Payable   Cr  INR {bill.gst_amount:,.2f}")
    print_success(f"Invoice Created: {bill.doc_no}")
    bill.display()
    return bill
