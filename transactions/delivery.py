# transactions/delivery.py — T-Code: VL01N / VL02N
from utils.helpers import gen_doc_no, today
from utils.display import section, print_success, print_error, print_info

class Delivery:
    def __init__(self, sales_order):
        self.doc_no      = gen_doc_no("DLV")
        self.sales_order = sales_order
        self.material    = sales_order.material
        self.quantity    = sales_order.quantity
        self.picked      = False
        self.pgi_posted  = False
        self.pgi_date    = None
        self.status      = "Created"

    def display(self):
        print(f"    Delivery No   : {self.doc_no}")
        print(f"    Ref. SO       : {self.sales_order.doc_no}")
        print(f"    Material      : {self.material.description}")
        print(f"    Quantity      : {self.quantity} {self.material.uom}")
        print(f"    Picked        : {'Yes' if self.picked else 'No'}")
        print(f"    PGI Posted    : {'Yes' if self.pgi_posted else 'No'}")
        if self.pgi_date:
            print(f"    PGI Date      : {self.pgi_date}")
        print(f"    Status        : {self.status}")

def create_delivery(sales_order):
    section("STEP 4 — CREATE OUTBOUND DELIVERY  [T-Code: VL01N]")
    print(f"  Creating Delivery for Sales Order: {sales_order.doc_no}\n")

    dlv = Delivery(sales_order)
    print_info("Warehouse notified. Picking process initiated...")
    dlv.picked = True
    dlv.status = "Picked & Packed"
    sales_order.status = "Delivery Created"

    print_success(f"Delivery Created & Picked: {dlv.doc_no}")
    dlv.display()
    return dlv

def post_goods_issue(delivery):
    section("STEP 5 — POST GOODS ISSUE  [T-Code: VL02N]")
    print(f"  Posting PGI for Delivery: {delivery.doc_no}\n")

    if delivery.pgi_posted:
        print_error("PGI already posted for this delivery.")
        return

    material = delivery.material
    prev_stock = material.stock_qty
    material.stock_qty -= delivery.quantity
    delivery.pgi_posted = True
    delivery.pgi_date   = today()
    delivery.status     = "Goods Issued"
    delivery.sales_order.status = "PGI Done"

    print_info(f"Stock Updated: {prev_stock} → {material.stock_qty} {material.uom}")
    print_info("Financial Posting: COGS A/c  Dr  |  Inventory A/c  Cr")
    print_success("Post Goods Issue completed successfully.")
    delivery.display()
