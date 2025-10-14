from scraper.config import woocommerce_parent_defaults, woocommerce_variation_defaults
import re
from scraper.content_processor import define_attribute

def add_default(enhanced_products_data):

    if not enhanced_products_data:
        print("No data to process")

    parent_products = []
    all_variations = []
    invalid_products = []
    invalid_variants = []

    for product in enhanced_products_data:
        parent = create_parent_product(product)
        validate_and_append(parent, validate_parent_product, parent_products, invalid_products)

        variations = create_variations(product)
        for variation in variations:
            validate_and_append(variation, validate_variation_product, all_variations, invalid_variants)

    print("data processed")
    return parent_products, all_variations

def validate_and_append(item, validate_func, valid_list, invalid_list, name_key='full_name'):
    is_valid, missing_fields = validate_func(item)
    if is_valid:
        valid_list.append(item)
    else:
        invalid_list.append({
            'product': item,
            'missing_fields': missing_fields
        })
        print(f"{item.get(name_key, 'Unknown')} - Missing: {', '.join(missing_fields[:3])}...")
    return is_valid

def create_parent_product(product):
    parent = woocommerce_parent_defaults.copy()    
    parent['Type'] = 'variable'  
    parent['SKU'] = generate_parent_sku(product)
    parent['Name'] = product.get('seo_title') or product.get('product_name', '')
    parent['Short description'] = product.get('short_description', '')
    parent['Description'] = product.get('enhanced_description') or product.get('description', '')
    
    parent['Categories'] = product.get('category', '')
    parent['Tags'] = product.get('tags', '')
    
    parent['In stock?'] = 1
    parent['Stock'] = ''
    
    if product.get('variants') and len(product['variants']) > 0:
        first_variant = product['variants'][0]
        parent['Images'] = first_variant.get('image_url', '')
    
    variants = get_all_variant_names(product)
    
    parent['Attribute 1 name'] = define_attribute(variants) #llm call
    parent['Attribute 1 value(s)'] = variants
    parent['Attribute 1 visible'] = 1
    parent['Attribute 1 global'] = 0  
    
    return parent

def create_variations(product):
    variations = []
    parent_sku = generate_parent_sku(product)
    
    for variant in product.get('variants', []):
        variation = create_single_variation(variant, parent_sku, product)
        variations.append(variation)
    
    return variations

def create_single_variation(variant, parent_sku, product):
    variation = woocommerce_variation_defaults.copy()
    
    variation['Type'] = 'variation'  
    variation['SKU'] = variant.get('sku', '')
    variation['Parent SKU'] = parent_sku  
    
    variation['Name'] = variant.get('full_name', '')
    
    variation['Regular price'] = variant.get('price', '')
    variation['Sale price'] = ''
    
    in_stock = variant.get('in_stock', False)
    variation['In stock?'] = 1 if in_stock else 0
    variation['Stock'] = 10
    
    variation['Images'] = variant.get('image_url', '')
    

    variant_name = variant.get('variant_name', '')
    variation['Attribute 1 name'] = 'Shade'
    variation['Attribute 1 value(s)'] = variant_name
    
    variation['Weight'] = ''
    
    return variation

def generate_parent_sku(product):
    # f: change the logic to get the name and stripe first letters ex: P-MLS parent sku will have MLS-AZURE
    variants = product.get('variants', [])
    if variants and len(variants) > 0:
        first_sku = variants[0].get('sku', '')
        base_sku = re.sub(r'\d+$', '', first_sku)
        return f"PARENT-{base_sku}"
    
    product_name = product.get('product_name')
    clean_name = re.sub(r'[^a-zA-Z0-9]', '', product_name.upper())
    return f"{clean_name[:10]}PARENT"

def get_all_variant_names(product):
    variants = product.get('variants', [])
    variant_names = [v.get('variant_name', '') for v in variants if v.get('variant_name')]
    return ', '.join(variant_names)

def validate_parent_product(product):
    required_fields = ['SKU', 'Name', 'Type', 'Attribute 1 name', 'Attribute 1 value(s)']
    missing = []
    
    for field in required_fields:
        if field not in product or not product.get(field):
            missing.append(field)
    
    return len(missing) == 0, missing

def validate_variation_product(product):
    required_fields = ['SKU', 'Parent SKU', 'Type', 'Regular price', 'Attribute 1 name', 'Attribute 1 value(s)']
    missing = []
    
    for field in required_fields:
        if field not in product or not product.get(field):
            missing.append(field)
    
    return len(missing) == 0, missing
