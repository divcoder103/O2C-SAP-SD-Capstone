# models/material.py
class MaterialMaster:
    def __init__(self, mat_id, description, uom, price, stock_qty):
        self.mat_id      = mat_id
        self.description = description
        self.uom         = uom
        self.price       = price
        self.stock_qty   = stock_qty

    def display(self):
        print(f"    ID            : {self.mat_id}")
        print(f"    Description   : {self.description}")
        print(f"    Unit of Measure: {self.uom}")
        print(f"    Price         : INR {self.price:,.0f} / {self.uom}")
        print(f"    Stock         : {self.stock_qty} {self.uom}")
