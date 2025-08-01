


def calculate_price(base_price, tax_rate=0.18, discount_rate=0.0):
    
    
    
    """
    Calculate final price including tax and discount.
    Parameters:
    - base_price (float): Original price before tax and discount.
    - tax_rate (float): Tax rate as a decimal (e.g., 0.18 for 18%).
    - discount_rate (float): Discount rate as a decimal (e.g., 0.10 for 10%).

    Returns:
    - dict: Breakdown of tax amount, discount amount, and final price.
    """

    tax_amount = base_price * tax_rate
    price_with_tax = base_price + tax_amount
    discount_amount = price_with_tax * discount_rate
    final_price = price_with_tax - discount_amount

    return {
        "Base Price": round(base_price, 2),
        "Tax Amount": round(tax_amount, 2),
        "Discount Amount": round(discount_amount, 2),
        "Final Price": round(final_price, 2)
    }

           # Example usage

price = 1500.0           # ₹1500
tax = 0.18               # 18% GST
discount = 0.10          # 10% discount

result = calculate_price(price, tax, discount)
for key, value in result.items():
    print(f"{key}: ₹{value}")