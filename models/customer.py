# models/customer.py
class CustomerMaster:
    def __init__(self, cust_id, name, city, credit_limit, payment_terms):
        self.cust_id       = cust_id
        self.name          = name
        self.city          = city
        self.credit_limit  = credit_limit
        self.payment_terms = payment_terms
        self.open_balance  = 0.0

    def display(self):
        print(f"    ID            : {self.cust_id}")
        print(f"    Name          : {self.name}")
        print(f"    City          : {self.city}")
        print(f"    Credit Limit  : INR {self.credit_limit:,.0f}")
        print(f"    Payment Terms : {self.payment_terms}")
        print(f"    Open Balance  : INR {self.open_balance:,.2f}")
