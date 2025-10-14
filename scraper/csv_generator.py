import csv
import os
from datetime import datetime

def csv_gen(parent_data, variations_data, filename='woo_products'):

    if not parent_data and variations_data:
        print("product_data not exist")
        return
        
    export_folder = "data/exports"
    os.makedirs(export_folder, exist_ok=True)

    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')

    if parent_data:
        parent_filename = os.path.join(export_folder, f"{filename}_parent_{timestamp}.csv")
        generate_csv(parent_data, parent_filename)

    if variations_data:
        variant_filename = os.path.join(export_folder, f"{filename}_variant_{timestamp}.csv")
        generate_csv(variations_data, variant_filename)

    print(f"Data saved to {filename}")

def generate_csv(data, filename):
    if not data:
        print(f"No data to write to {filename}")
        return
    
    fieldnames = set()
    for product in data:
        fieldnames.update(product.keys())

    priority_fields = ['ID', 'Type', 'SKU', 'Parent SKU', 'Name', 'Published', 
                      'Short description', 'Description', 'Regular price', 
                      'Sale price', 'In stock?', 'Stock', 'Categories', 'Tags', 
                      'Images', 'Attribute 1 name', 'Attribute 1 value(s)', 
                      'Attribute 1 visible', 'Attribute 1 global']
    
    ordered_fields = [f for f in priority_fields if f in fieldnames]

    remaining_fields = sorted(fieldnames - set(ordered_fields))
    ordered_fields.extend(remaining_fields)
    
    try:
        with open(filename, mode='w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=ordered_fields)
            writer.writeheader()
            
            for product in data:
                row = {field: product.get(field, '') for field in ordered_fields}
                writer.writerow(row)
        
        print(f"CSV saved: {filename}")
        
    except Exception as e:
        print(f"Error saving {filename}: {e}")




