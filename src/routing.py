def identify_customer(data):
    customer = data['customer'].lower()
    if customer.startswith('abc'):
        return "premium"
    else:
        return "standard"