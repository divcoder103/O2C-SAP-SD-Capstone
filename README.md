# Order-to-Cash (O2C) System — SAP SD Simulation

**Capstone Project | Divyanshu Singh | Roll No: 23051746**
**KIIT — B.Tech 2023–2027**

---

## Project Overview
This project simulates the complete **Order-to-Cash (O2C)** business process from SAP SD (Sales & Distribution) module as a Python CLI application. It mirrors the real SAP workflow including master data, transaction codes, credit checks, ATP checks, financial postings, and document flow.

---

## Folder Structure
```
o2c_project/
├── main.py                  # Entry point — run this
├── data/
│   └── master_data.py       # Customer & Material master records
├── models/
│   ├── customer.py          # CustomerMaster class
│   └── material.py          # MaterialMaster class
├── transactions/
│   ├── inquiry.py           # VA11 — Inquiry
│   ├── quotation.py         # VA21 — Quotation
│   ├── sales_order.py       # VA01 — Sales Order (Credit + ATP check)
│   ├── delivery.py          # VL01N / VL02N — Delivery & PGI
│   ├── billing.py           # VF01 — Invoice
│   └── payment.py          # F-28 — Payment Receipt
├── reports/
│   └── document_flow.py     # Document flow & order reports
└── utils/
    ├── display.py           # UI helpers (menus, colors)
    └── helpers.py           # Doc number generator, date utils
```

---

## How to Run
```bash
python main.py
```
No external libraries required. Uses Python standard library only.

## O2C Process Flow
```
Inquiry (VA11) → Quotation (VA21) → Sales Order (VA01)
→ Delivery (VL01N) → PGI (VL02N) → Invoice (VF01) → Payment (F-28)
```

## Key Features
- Interactive CLI menu for each O2C step
- Automatic Credit Check & ATP (stock) Check on Sales Order
- GST (18%) calculation on all transactions
- Real-time stock reduction on Goods Issue
- Financial accounting entries at PGI and Billing
- Full Document Flow report
- Multiple customers and materials pre-loaded
- Support for partial payments

## Tech Stack
- Language: Python 3.x
- Architecture: Modular OOP (classes per SAP document type)
- No external dependencies
