# transactions/payment.py — T-Code: F-28
from utils.helpers import gen_doc_no, today
from utils.display import section, print_success, print_error, print_info

class PaymentReceipt:
    def __init__(self, billing_doc, amount_received):
        self.doc_no           = gen_doc_no("PAY")
        self.billing_doc      = billing_doc
        self.amount_received  = amount_received
        self.date             = today()
        self.customer         = billing_doc.customer
        self._post()

    def _post(self):
        total = self.billing_doc.total_value
        if self.amount_received >= total:
            self.billing_doc.status = "Cleared"
            self.customer.open_balance -= total
            self.status = "Fully Cleared"
        else:
            remaining = total - self.amount_received
            self.billing_doc.status = "Partially Paid"
            self.customer.open_balance -= self.amount_received
            self.status = f"Partially Cleared (INR {remaining:,.2f} remaining)"

    def display(self):
        print(f"    Payment Doc   : {self.doc_no}")
        print(f"    Ref. Invoice  : {self.billing_doc.doc_no}")
        print(f"    Customer      : {self.customer.name}")
        print(f"    Amount Paid   : INR {self.amount_received:,.2f}")
        print(f"    Payment Date  : {self.date}")
        print(f"    Status        : {self.status}")
        print(f"    Customer O/B  : INR {self.customer.open_balance:,.2f}")

def post_payment(billing_doc):
    section("STEP 7 — POST PAYMENT RECEIPT  [T-Code: F-28]")
    print(f"  Posting payment for Invoice: {billing_doc.doc_no}")
    print(f"  Outstanding Amount: INR {billing_doc.total_value:,.2f}\n")

    try:
        raw = input("  Enter Amount Received (press Enter for full payment): ").strip()
        amount = float(raw) if raw else billing_doc.total_value
        if amount <= 0:
            print_error("Amount must be positive.")
            return None
    except ValueError:
        print_error("Invalid amount.")
        return None

    pay = PaymentReceipt(billing_doc, amount)
    billing_doc.sales_order = billing_doc.delivery.sales_order
    billing_doc.delivery.sales_order.status = "Payment Received"

    print_info("Accounting Entry Posted:")
    print(f"      Bank A/c      Dr  INR {amount:,.2f}")
    print(f"      Customer A/c  Cr  INR {amount:,.2f}")
    print_success(f"Payment Posted: {pay.doc_no} — {pay.status}")
    pay.display()
    return pay
