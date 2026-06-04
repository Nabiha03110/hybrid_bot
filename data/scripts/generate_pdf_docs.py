from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
import os
import textwrap

# Create output directory
os.makedirs("data/documents", exist_ok=True)


def create_pdf(filename, text):
    c = canvas.Canvas(filename, pagesize=letter)
    width, height = letter

    y = height - 50
    max_width_chars = 95  # wrapping control

    for paragraph in text.split("\n"):
        if paragraph.strip() == "":
            y -= 15
            continue

        wrapped_lines = textwrap.wrap(paragraph, width=max_width_chars)

        for line in wrapped_lines:
            if y < 50:  # new page if overflow
                c.showPage()
                y = height - 50

            c.drawString(50, y, line)
            y -= 15

        y -= 10  # paragraph spacing

    c.save()


# =========================
# 📚 EXPANDED DOCUMENT SET
# =========================

docs = {

"refund_policy.pdf": """
Refund Policy Overview

Our company provides a transparent and customer-friendly refund policy designed to ensure fair usage of services.

Eligibility Criteria:
Customers may request a refund within 30 days of purchase. The product must be unused, in original packaging, and accompanied by a valid receipt or order ID.

Non-Refundable Cases:
Refunds will not be granted if:
- The product has been used or damaged by the customer
- The request is made after 30 days of purchase
- The issue arises due to customer misuse or incorrect configuration

Processing Time:
Approved refunds are processed within 5 to 7 business days. Depending on the payment provider, additional time may be required for the amount to reflect in the account.

Partial Refunds:
In subscription-based services, partial refunds may be issued based on unused time remaining in the billing cycle.

Customer Support:
For disputes or clarification, contact support with your order ID and transaction details.
""",

"warranty_policy.pdf": """
Warranty Policy Document

We provide warranties to ensure product reliability and customer satisfaction.

Standard Warranty Coverage:
All electronic products include a standard 12-month warranty covering manufacturing defects.

Coverage Includes:
- Hardware malfunctions under normal usage conditions
- Battery performance issues within the first 6 months
- Software-related defects pre-installed at the time of purchase

Exclusions:
The warranty does NOT cover:
- Physical damage due to accidents or misuse
- Unauthorized repairs or modifications
- Water or fire damage
- Consumable parts such as cables or accessories

Claim Process:
To initiate a warranty claim, customers must provide proof of purchase and a detailed description of the issue. A technical review may be required before approval.

Repair or Replacement:
Depending on the issue, we may repair, replace, or offer an equivalent product model.
""",

"faq.pdf": """
Frequently Asked Questions (FAQ)

Account Management:
Q: How do I reset my password?
A: You can reset your password by clicking "Forgot Password" on the login page. A reset link will be sent to your registered email.

Q: Can I change my registered email?
A: Yes, email changes are allowed through account settings after verification.

Delivery & Shipping:
Q: How long does delivery take?
A: Delivery usually takes 3–5 business days depending on your location.

Q: Do you offer international shipping?
A: Currently, we support selected regions only.

Technical Support:
Q: My device is not turning on. What should I do?
A: Hold the power button for 10–15 seconds or charge the device for at least 30 minutes.

Q: Why is my app crashing?
A: Try updating the app or reinstalling it. Ensure your device meets minimum requirements.

Billing:
Q: Why was my payment declined?
A: Payment failures may occur due to insufficient funds or bank restrictions.
"""
}

# =========================
# Generate PDFs
# =========================

for name, content in docs.items():
    create_pdf(f"data/documents/{name}", content)

print("✅ Enhanced PDFs generated successfully")