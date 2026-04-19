def classify_customer(customer):
    """Classify customer as 'premium' or 'standard' based on name."""
    if "premium" in customer.lower() or "vip" in customer.lower():
        return "premium"
    else:
        return "standard"