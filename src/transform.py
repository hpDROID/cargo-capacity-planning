def transform_data(data):
    """Standardize fields: uppercase destination, lowercase priority."""
    data['destination'] = data['destination'].upper()
    data['priority'] = data['priority'].lower()
    return data