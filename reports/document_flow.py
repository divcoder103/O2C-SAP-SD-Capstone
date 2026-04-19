# reports/document_flow.py
from utils.display import section, print_error
from transactions.sales_order import get_all_orders

def show_document_flow(session):
    section("DOCUMENT FLOW — CURRENT SESSION")
    steps = [
        ("Inquiry",     "inquiry",    "doc_no"),
        ("Quotation",   "quotation",  "doc_no"),
        ("Sales Order", "sales_order","doc_no"),
        ("Delivery",    "delivery",   "doc_no"),
        ("Invoice",     "billing",    "doc_no"),
        ("Payment",     "payment",    "doc_no"),
    ]
    found = False
    for label, key, attr in steps:
        if key in session:
            doc = session[key]
            doc_no = getattr(doc, attr, "N/A")
            status = getattr(doc, "status", "")
            print(f"    {'✔':2}  {label:<16} {doc_no:<20} [{status}]")
            found = True
        else:
            print(f"    {'○':2}  {label:<16} {'— not yet created —'}")

    if not found:
        print_error("No documents in current session.")

    print()
    # Summary financials if billing exists
    if "billing" in session:
        b = session["billing"]
        print(f"  {'─'*50}")
        print(f"  Net Value     : INR {b.net_value:,.2f}")
        print(f"  GST (18%)     : INR {b.gst_amount:,.2f}")
        print(f"  Total Value   : INR {b.total_value:,.2f}")
        print(f"  Invoice Status: {b.status}")
        if "payment" in session:
            p = session["payment"]
            print(f"  Payment Status: {p.status}")

def show_all_orders():
    section("ALL SALES ORDERS — THIS SESSION")
    orders = get_all_orders()
    if not orders:
        print("  No Sales Orders created yet in this session.")
        return
    print(f"  {'#':<4} {'SO Number':<15} {'Customer':<30} {'Total (INR)':>14} {'Status'}")
    print(f"  {'─'*80}")
    for i, so in enumerate(orders, 1):
        print(f"  {i:<4} {so.doc_no:<15} {so.customer.name:<30} {so.total_value:>14,.2f}   {so.status}")
    print()
