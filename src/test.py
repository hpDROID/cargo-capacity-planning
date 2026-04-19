from transform import transform_data
from validate import validate_data
from routing import identify_customer
from optimize import optimize_allocation

def test_pipeline():
    test_data = {
        "customer": "ABC Logistics",
        "containers": 100,
        "destination": "france",
        "priority": "HIGH"
    }
    
    transformed = transform_data(test_data.copy())
    assert transformed['destination'] == 'FRANCE'
    assert transformed['priority'] == 'high'
    print("Transform test passed")
    
    assert validate_data(transformed) == True
    print("Validate test passed")
    
    customer_type = identify_customer(transformed)
    assert customer_type == 'premium'
    print("Routing test passed")
    
    result = optimize_allocation(transformed, customer_type)
    assert result['containers_allocated'] == 95
    assert result['status'] == 'allocated'
    print("Optimize test passed")
    
    print("All tests passed!")

if __name__ == "__main__":
    test_pipeline()