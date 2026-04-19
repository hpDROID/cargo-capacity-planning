def validate_data(data):
    required_fields = ['customer', 'containers', 'destination']
    for field in required_fields:
        if field not in data:
            return False
    return True