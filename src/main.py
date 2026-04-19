import json
from ingestion import read_input
from transform import transform_data
from validate import validate_data
from routing import identify_customer
from optimize import optimize_allocation

def main():
    input_file = '../data/sample_input.json'
    output_file = '../data/output.json'
    
    print("Starting cargo capacity planning pipeline")
    
    data = read_input(input_file)
    print("Data loaded")
    
    data = transform_data(data)
    print("Data transformed")
    
    if not validate_data(data):
        print("Data validation failed")
        return
    
    print("Data validated")
    
    customer_type = identify_customer(data)
    print(f"Customer identified as {customer_type}")
    
    output_data = optimize_allocation(data, customer_type)
    print("Allocation optimized")
    
    with open(output_file, 'w') as file:
        json.dump(output_data, file, indent=4)
    
    print("Pipeline completed. Output saved")

if __name__ == "__main__":
    main()