import json
import os
import logging
from ingestion import load_data
from transform import transform_data
from validate import validate_data
from routing import classify_customer
from optimize import optimize_allocation

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def main():
    """Orchestrate the full pipeline."""
    # Use os.path for robust paths
    base_dir = os.path.dirname(os.path.dirname(__file__))
    input_file = os.path.join(base_dir, 'data', 'sample_input.json')
    output_file = os.path.join(base_dir, 'data', 'output.json')
    
    try:
        logging.info("Starting cargo capacity planning pipeline")
        
        # Ingestion
        logging.info("Loading input data")
        data = load_data(input_file)
        
        # Transform
        logging.info("Transforming data")
        data = transform_data(data)
        
        # Validate
        logging.info("Validating data")
        validate_data(data)
        
        # Routing
        logging.info("Classifying customer")
        customer_type = classify_customer(data['customer'])
        
        # Optimize
        logging.info("Optimizing allocation")
        data = optimize_allocation(data, customer_type)
        
        # Save output
        logging.info("Saving output data")
        with open(output_file, 'w') as file:
            json.dump(data, file, indent=4)
        
        logging.info("Pipeline completed successfully. Output saved to %s", output_file)
    
    except Exception as e:
        logging.error("Pipeline failed: %s", str(e))
        raise

if __name__ == "__main__":
    main()