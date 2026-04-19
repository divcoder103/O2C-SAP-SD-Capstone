# ============================================================
#  Order-to-Cash (O2C) System — SAP SD Simulation
#  Capstone Project | Divyanshu Singh | Roll: 23051746
#  KIIT | B.Tech 2023-2027
# ============================================================

from utils.display import print_banner, print_menu, print_success, print_error, print_info
from transactions.inquiry    import create_inquiry
from transactions.quotation  import create_quotation
from transactions.sales_order import create_sales_order
from transactions.delivery   import create_delivery, post_goods_issue
from transactions.billing    import create_billing
from transactions.payment    import post_payment
from reports.document_flow   import show_document_flow, show_all_orders
from data.master_data        import CUSTOMERS, MATERIALS

def main():
    print_banner()
    session = {}   # holds current transaction chain

    while True:
        print_menu()
        choice = input("\n  Enter your choice: ").strip()

        if choice == "1":
            inq = create_inquiry(CUSTOMERS, MATERIALS)
            if inq:
                session = {"inquiry": inq}

        elif choice == "2":
            if "inquiry" not in session:
                print_error("No active Inquiry. Please create an Inquiry first (Option 1).")
            else:
                qt = create_quotation(session["inquiry"])
                if qt:
                    session["quotation"] = qt

        elif choice == "3":
            if "quotation" not in session:
                print_error("No active Quotation. Please create a Quotation first (Option 2).")
            else:
                so = create_sales_order(session["quotation"])
                if so:
                    session["sales_order"] = so

        elif choice == "4":
            if "sales_order" not in session:
                print_error("No active Sales Order. Please create a Sales Order first (Option 3).")
            else:
                dlv = create_delivery(session["sales_order"])
                if dlv:
                    session["delivery"] = dlv

        elif choice == "5":
            if "delivery" not in session:
                print_error("No Delivery document found. Complete Step 4 first.")
            else:
                post_goods_issue(session["delivery"])

        elif choice == "6":
            if "delivery" not in session or not session["delivery"].pgi_posted:
                print_error("PGI not posted. Complete Step 5 first.")
            else:
                bill = create_billing(session["delivery"])
                if bill:
                    session["billing"] = bill

        elif choice == "7":
            if "billing" not in session:
                print_error("No Invoice found. Complete Step 6 first.")
            else:
                pay = post_payment(session["billing"])
                if pay:
                    session["payment"] = pay
                    print_success("O2C Cycle Completed Successfully!")

        elif choice == "8":
            if not session:
                print_error("No active session. Start with Option 1.")
            else:
                show_document_flow(session)

        elif choice == "9":
            show_all_orders()

        elif choice == "0":
            session = {}
            print_info("Session cleared. Starting fresh.")

        elif choice == "X" or choice == "x":
            print("\n  Thank you for using O2C System — KIIT Enterprises")
            print("  Divyanshu Singh | 23051746\n")
            break

        else:
            print_error("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
