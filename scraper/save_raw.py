import os 
import json
from datetime import datetime

def save_raw_json(raw_data):
    if not raw_data:
        print('No data to save')

    raw_folder = "data/raw"
    os.makedirs(raw_folder, exist_ok=True)

    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    filename = f"product_raw_{timestamp}.json"

    filepath = os.path.join(raw_folder, filename)

    try:
        with open(filepath, 'w') as f:
            json.dump(
                raw_data,
                f,
                ensure_ascii = False
            )
            print(f"Raw data saved to: {filepath}")
    except Exception as e:
        print(f"Error saving raw data: {e}")
        return None
    
if __name__ == "__main__":
    test_data = [
        {
            "full_name": "Test Product",
            "price": 100.00,
            "sku": "TEST123"
        }
    ]
    
    save_raw_json(test_data)