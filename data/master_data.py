# data/master_data.py — Pre-loaded Master Data for KIIT Enterprises
from models.customer import CustomerMaster
from models.material import MaterialMaster

CUSTOMERS = {
    "K-CUST-001": CustomerMaster("K-CUST-001", "Raj Traders Pvt. Ltd.",     "Bhubaneswar", 500000, "Net 30 Days"),
    "K-CUST-002": CustomerMaster("K-CUST-002", "Sharma Industries Ltd.",    "Delhi",       750000, "Net 45 Days"),
    "K-CUST-003": CustomerMaster("K-CUST-003", "Eastern Supplies Co.",      "Kolkata",     300000, "Net 15 Days"),
    "K-CUST-004": CustomerMaster("K-CUST-004", "Horizon Tech Solutions",    "Pune",        900000, "Net 60 Days"),
}

MATERIALS = {
    "K-MAT-001": MaterialMaster("K-MAT-001", "Industrial Grade Steel Rods",  "Units", 500,  200),
    "K-MAT-002": MaterialMaster("K-MAT-002", "Heavy Duty Bearings",          "Units", 1200, 150),
    "K-MAT-003": MaterialMaster("K-MAT-003", "Copper Wire (50m Roll)",       "Rolls", 850,  100),
    "K-MAT-004": MaterialMaster("K-MAT-004", "Hydraulic Pump Unit",          "Units", 4500,  50),
}
