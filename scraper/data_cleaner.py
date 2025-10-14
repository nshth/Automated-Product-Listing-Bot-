from scraper.config import CATEGORY_MAPPING
import re

def clean(raw_products):
    cleaned = []

    if not raw_products:
        print('No data to clean')

    for product in raw_products:
        product_name = product['variants'][0]['full_name'].split(' - ')[0] if product['variants'] else 'Unknown Product'
        # cleaned_product = raw_products.copy() could just do tihs so we dont want to repaet what we dont clean
        cleaned_product = {
            "product_id": product.get('product_id', ''),
            "product_name": product_name,
            "description": clean_description(product.get('description', '')),
            "category": categorize_product(
                product_name,
                product.get('description', '')
            ),
            # clean each variant
            "variants": [clean_variant(v) for v in product.get('variants', [])]
        } 
        cleaned.append(cleaned_product)
        
    print("data cleaned")
    return cleaned

def clean_variant(variant):
    return {
        "variant_id": variant.get('variant_id', ''),
        "variant_name": variant.get('variant_name', ''),
        "full_name": variant.get('full_name', ''),
        "sku": variant.get('sku', ''),
        "price": clean_price(variant.get('price', 0)),
        "in_stock": variant.get('in_stock', False)
    }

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
    