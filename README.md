# Cargo Capacity Planning

## Description
This is a simplified and reconstructed cargo capacity planning pipeline created for demonstration purposes.

**NOTE:** This project does not use any proprietary or company-specific data.

## Features
- Modular pipeline architecture
- Data validation and error handling
- Logging for pipeline steps
- Unit tests for core functions
- Clean, readable Python code

## Layers
- **Ingestion**: Reads input data from JSON files
- **Transformation**: Standardizes data fields
- **Validation**: Ensures data integrity and required fields
- **Routing**: Classifies customers based on their type
- **Optimization**: Simulates capacity allocation logic

## Mapping to Real Systems
- Logic Apps → Ingestion layer
- Blob Storage → Data folder
- Routing → Routing layer
- ML Models → Optimization layer
- Synapse Analytics → Output file

## How to Run
```bash
cd src
python main.py
```

## How to Test
```bash
cd src
python test.py
```

## Technologies
- Python 3.x (no external dependencies)