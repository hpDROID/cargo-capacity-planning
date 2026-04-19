def validate_data(data):
    """Validate presence of required fields and ensure containers > 0."""
    required_fields = ['customer', 'containers', 'destination', 'priority', 'shipment_type']
    for field in required_fields:
        if field not in data:
            raise ValueError(f"Missing required field: {field}")
    if data['containers'] <= 0:
        raise ValueError("Containers must be greater than 0")
    return True