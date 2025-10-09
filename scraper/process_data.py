from scraper.config import woocommerce_defaults

def add_default(enhanced_products_data):

    if not enhanced_products_data:
        print("No data to process")

    woo_products = []
    invalid_products = []

    for product in enhanced_products_data:
        woo_product = create_woo_product(product)
        is_valid, missing_fields = validate_product(woo_product)

        if is_valid:
            woo_products.append(woo_product)

        else:
            invalid_products.append({
                'product': product,
                'missing_fields': missing_fields
            })
            print(f"{product.get('full_name', 'Unknown')} - Missing: {', '.join(missing_fields[:3])}...")

    print("data processed")
    return woo_products

def create_woo_product(product):
    woo_product = woocommerce_defaults.copy()
    woo_product['ID'] = ''
    woo_product['SKU'] = product.get('sku', '')
    woo_product['Name'] = product.get('seo_title') or product.get('full_name', '')
    woo_product['Short description'] = product.get('short_description', '')
    woo_product['Description'] = product.get('enhanced_description') or product.get('description', '')
    woo_product['Regular price'] = product.get('price', '')
    in_stock = product.get('in_stock', False)
    woo_product['In stock?'] = 1 if in_stock else 0
    woo_product['Stock'] = ''
    weight = product.get('weight', '')
    woo_product['Weight (kg)'] = weight if weight else ''
    woo_product['Categories'] = product.get('category', '')
    woo_product['Tags'] = product.get('tags', '')
    image_url = product.get('image_url') or product.get('img', '')
    woo_product['Images'] = image_url if image_url else ''

    return woo_product

def validate_product(product):

    fields_with_value = [
        'SKU', 
        'Name', 
        'price',
        'Type', 
        'Published', 
        'In stock?',
        'Categories',
        'Description',
        'Images',
    ]

    required_fields = ['ID', 'Regular price', 'Type', 'SKU', 'Name', 'Published', 'Is featured?', 'Visibility in catalog', 
                       'Short description', 'Description', 'Date sale price starts', 'Date sale price ends', 'Tax status', 
                       'Tax class', 'In stock?', 'Stock', 'Backorders allowed?', 'Sold individually?', 
                       'Weight', 'Length', 'Width', 'Height', 'Allow customer reviews?', 'Categories', 
                       'Tags', 'Images', 'Download limit', 'Download expiry days', 'Parent', 'Grouped products', 
                       'Upsells', 'Cross-sells', 'External URL', 'Button text', 'Position']

    missing = []
    
    for field in required_fields:
        if field not in product:
            missing.append(field)
            continue
    
        if field in fields_with_value:
            value = product.get(field)
            if not value and value != 0: # (exclude stock and ect)
                missing.append(field)

    if missing:
        return False, missing
    
    return True, []

