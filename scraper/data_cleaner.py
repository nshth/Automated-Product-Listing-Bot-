from scraper.config import CATEGORY_MAPPING
import re

def clean(raw_products):
    cleaned = []

    if not raw_products:
        print('No data to clean')

    for product in raw_products:
        cleaned_product = {
            "Product_name": product.get('Product_name', ''),
            "variant_name": product.get('variant_name', ''),
            "description": clean_description(product.get('description', '')),
            "sku": product.get('sku', ''),
            "price": clean_price(product.get('price', '')),
            "in_stock": product.get('in_stock', ''),
            "img": product.get('img', ''),
            "category": categorize_product(
                product.get('Product_name'),
                product.get('description')
            )
        }
        cleaned.append(cleaned_product)
        
    print("data cleaned")
    return cleaned

def categorize_product(product_name, description):

    text = (product_name + ' ' + description).lower()
    
    for keyword, category in CATEGORY_MAPPING['keywords'].items():
        if keyword in text:
            return category
    
    return CATEGORY_MAPPING['default']

def clean_description(description):
    if not description:
        return ''
    description = re.sub(r'\s+', ' ', description)
    description = description.strip()

    return description

def clean_price(price):
    try:
        return float(price)
    except (ValueError, TypeError):
        return 0.0