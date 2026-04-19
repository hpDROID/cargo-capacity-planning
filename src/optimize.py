def optimize_allocation(data, customer_type):
    containers = data['containers']
    if customer_type == "premium":
        allocated = int(containers * 0.95)
    else:
        allocated = int(containers * 0.85)
    return {
        'customer': data['customer'],
        'containers_allocated': allocated,
        'status': 'allocated'
    }