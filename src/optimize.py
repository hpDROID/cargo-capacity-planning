def optimize_allocation(data, customer_type):
    """Simulate optimization logic: premium -> 95%, standard -> 85%."""
    containers = data['containers']
    if customer_type == "premium":
        allocated = int(containers * 0.95)
    else:
        allocated = int(containers * 0.85)
    data['allocated_containers'] = allocated
    data['customer_type'] = customer_type
    return data