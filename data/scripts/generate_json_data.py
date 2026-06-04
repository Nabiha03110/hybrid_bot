import json
import os

os.makedirs("data/json", exist_ok=True)

product_catalog = [
    {
        "product": "Laptop Pro X",
        "features": ["16GB RAM", "1TB SSD", "Intel i7"],
        "category": "Electronics"
    },
    {
        "product": "Smart Watch S",
        "features": ["Heart Rate", "Sleep Tracking"],
        "category": "Wearables"
    }
]

support_tickets = [
    {
        "ticket_id": "T1001",
        "issue": "Battery draining fast",
        "resolution": "Firmware update fixed power optimization"
    },
    {
        "ticket_id": "T1002",
        "issue": "Device not charging",
        "resolution": "Replaced charging cable"
    }
]

with open("data/json/product_catalog.json", "w") as f:
    json.dump(product_catalog, f, indent=4)

with open("data/json/support_tickets.json", "w") as f:
    json.dump(support_tickets, f, indent=4)

print("✅ JSON data generated")