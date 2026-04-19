import json
import os
from ingestion import load_data
from transform import transform_data
from validate import validate_data
from routing import classify_customer
from optimize import optimize_allocation

def test_pipeline():
    """Simple test for the pipeline components."""
    # Test data
    test_data = {
        "customer": "Premium Express",
        "containers": 100,
        "destination": "france",
        "priority": "HIGH",
        "shipment_type": "bulk"
    }
    
    # Test transform
    transformed = transform_data(test_data.copy())
    assert transformed['destination'] == 'FRANCE'
    assert transformed['priority'] == 'high'
    print("✓ Transform test passed")
    
    # Test validate
    try:
        validate_data(transformed)
        print("✓ Validate test passed")
    except ValueError:
        print("✗ Validate test failed")
        return False
    
    # Test routing
    customer_type = classify_customer(transformed['customer'])
    assert customer_type == 'premium'
    print("✓ Routing test passed")
    
    # Test optimize
    optimized = optimize_allocation(transformed.copy(), customer_type)
    assert optimized['allocated_containers'] == 95  # 100 * 0.95
    assert optimized['customer_type'] == 'premium'
    print("✓ Optimize test passed")
    
    print("All tests passed!")
    return True

if __name__ == "__main__":
    test_pipeline()