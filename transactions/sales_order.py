# transactions/sales_order.py — T-Code: VA01
from utils.helpers import gen_doc_no, future_date
from utils.display import section, print_success, print_error, print_info

_all_orders = []

class SalesOrder:
    def __init__(self, quotation):
        self.doc_no        = gen_doc_no("SO")
        self.quotation     = quotation
        self.customer      = quotation.inquiry.customer
        self.material      = quotation.inquiry.material
        self.quantity      = quotation.quantity
        self.unit_price    = quotation.unit_price
        self.net_value     = quotation.net_value
        self.gst_amount    = quotation.gst_amount
        self.total_value   = quotation.total_value
        self.delivery_date = future_date(7)
        self.status        = "Open"

    def display(self):
        print(f"    Sales Order   : {self.doc_no}")
        print(f"    Ref. Quotation: {self.quotation.doc_no}")
        print(f"    Customer      : {self.customer.name} ({self.customer.cust_id})")
        print(f"    Material      : {self.material.description}")
        print(f"    Quantity      : {self.quantity} {self.material.uom}")
        print(f"    Unit Price    : INR {self.unit_price:,.2f}")
        print(f"    Net Value     : INR {self.net_value:,.2f}")
        print(f"    GST (18%)     : INR {self.gst_amount:,.2f}")
        print(f"    Total Value   : INR {self.total_value:,.2f}")
        print(f"    Delivery Date : {self.delivery_date}")
        print(f"    Status        : {self.status}")

def create_sales_order(quotation):
    section("STEP 3 — CREATE SALES ORDER  [T-Code: VA01]")
    print(f"  Creating Sales Order from Quotation: {quotation.doc_no}\n")

    so = SalesOrder(quotation)
    customer = so.customer
    material = so.material

    # Credit Check
    print("  Running Credit Check...")
    exposure = customer.open_balance + so.total_value
    if exposure > customer.credit_limit:
        print_error(f"Credit Check FAILED! Exposure INR {exposure:,.0f} > Limit INR {customer.credit_limit:,.0f}")
        so.status = "Credit Block"
        so.display()
        return None
    print_info(f"Credit Check PASSED — Exposure INR {exposure:,.0f} within Limit INR {customer.credit_limit:,.0f}")

    # ATP Check
    print("\n  Running Availability Check (ATP)...")
    if material.stock_qty < so.quantity:
        print_error(f"ATP Check FAILED! Available: {material.stock_qty}, Required: {so.quantity}")
        so.status = "Stock Block"
        so.display()
        return None
    print_info(f"ATP Check PASSED — Stock available: {material.stock_qty} {material.uom}")

    _all_orders.append(so)
    quotation.status = "Sales Order Created"
    print_success(f"Sales Order Created: {so.doc_no}")
    so.display()
    return so

def get_all_orders():
    return _all_orders
