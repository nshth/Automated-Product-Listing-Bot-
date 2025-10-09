import os 
import json
from datetime import datetime

def save_processed_json(processed_data):
    if not processed_data:
        print('No data to save')

    processed_folder = "data/processed"
    os.makedirs(processed_folder, exist_ok=True)

    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    filename = f"product_processed_{timestamp}.json"

    filepath = os.path.join(processed_folder, filename)

    try:
        with open(filepath, 'w') as f:
            json.dump(
                processed_data,
                f,
                ensure_ascii = False
            )
            print(f"Processed data saved to: {filepath}")
    except Exception as e:
        print(f"Error saving processed data: {e}")
        return None
    
if __name__ == "__main__":
    test_data = [
        {
            "full_name": "Test Product",
            "price": 100.00,
            "sku": "TEST123"
        }
    ]
    
    save_processed_json(test_data)