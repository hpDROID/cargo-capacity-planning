def transform_data(data):
    data['destination'] = data['destination'].upper()
    data['priority'] = data['priority'].lower()
    return data