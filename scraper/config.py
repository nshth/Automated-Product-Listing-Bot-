# Parent/Variable Product Defaults
woocommerce_parent_defaults = {
    'ID': '',
    'Type': 'variable',
    'SKU': '',
    'Name': '',
    'Published': 1,
    'Is featured?': 0,
    'Visibility in catalog': 'visible',
    'Short description': '',
    'Description': '',
    'Date sale price starts': '',
    'Date sale price ends': '',
    'Tax status': 'taxable',
    'Tax class': '',
    'In stock?': 1,
    'Stock': '',
    'Backorders allowed?': 0,
    'Sold individually?': 0,
    'Weight': '',
    'Length': '',
    'Width': '',
    'Height': '',
    'Allow customer reviews?': 1,
    'Categories': '',
    'Tags': '',
    'Images': '',
    'Download limit': '',
    'Download expiry days': '',
    'Parent': '',
    'Grouped products': '',
    'Upsells': '',
    'Cross-sells': '',
    'External URL': '',
    'Button text': '',
    'Position': 0,
    
    # Attributes for variable products
    'Attribute 1 name': '',
    'Attribute 1 value(s)': '',
    'Attribute 1 visible': 1,
    'Attribute 1 global': 0,
    
    'Attribute 2 name': '',
    'Attribute 2 value(s)': '',
    'Attribute 2 visible': 1,
    'Attribute 2 global': 0,
    
    'Attribute 3 name': '',
    'Attribute 3 value(s)': '',
    'Attribute 3 visible': 1,
    'Attribute 3 global': 0,
}

# Variation/Child Product Defaults (minimal fields needed)
woocommerce_variation_defaults = {
    'ID': '',
    'Type': 'variation',
    'SKU': '',
    'Parent SKU': '',  # Links to parent
    'Name': '',
    'Published': 1,
    'Short description': '',
    'Description': '',
    
    # Price fields
    'Regular price': '',
    'Sale price': '',
    'Date sale price starts': '',
    'Date sale price ends': '',
    
    # Stock fields
    'In stock?': 1,
    'Stock': '',
    'Backorders allowed?': 0,
    
    # Physical attributes (if different from parent)
    'Weight': '',
    'Length': '',
    'Width': '',
    'Height': '',
    
    # Images (variation-specific)
    'Images': '',
    
    # Attribute values that define this variation
    'Attribute 1 name': '',
    'Attribute 1 value(s)': '',
    
    'Attribute 2 name': '',
    'Attribute 2 value(s)': '',
    
    'Attribute 3 name': '',
    'Attribute 3 value(s)': '',

    'Tax status': '',
    'Tax class': '',
    'Position': 0,
}

# Legacy default for simple products (kept for backward compatibility)
woocommerce_defaults = {
    'Type': 'simple',
    'Published': 1,
    'Is featured?': 0,
    'Visibility in catalog': 'visible',
    'Tax status': 'taxable',
    'Tax class': '',
    'Backorders allowed?': 0,
    'Sold individually?': 0,
    'Length': '',
    'Width': '',
    'Weight': '',
    'Height': '',
    'Allow customer reviews?': 1,
    'Download limit': '',
    'Download expiry days': '',
    'Parent': '',
    'Grouped products': '',
    'Upsells': '',
    'Cross-sells': '',
    'External URL': '',
    'Button text': '',
    'Position': 0,
    'Date sale price starts': '',
    'Date sale price ends': '',
    'Sale price': '',
}

CATEGORY_MAPPING = {
    'keywords': {
        # Lips
        'lip': 'Makeup > Lips',
        'lipstick': 'Makeup > Lips',
        'gloss': 'Makeup > Lips',
        'balm': 'Makeup > Lips',
        
        # Eyes
        'eye': 'Makeup > Eyes',
        'eyeshadow': 'Makeup > Eyes',
        'mascara': 'Makeup > Eyes',
        'eyeliner': 'Makeup > Eyes',
        'brow': 'Makeup > Eyes',
        
        # Face
        'foundation': 'Makeup > Face',
        'concealer': 'Makeup > Face',
        'powder': 'Makeup > Face',
        'primer': 'Makeup > Face',
        'blush': 'Makeup > Face',
        'highlighter': 'Makeup > Face',
        'contour': 'Makeup > Face',
        
        # Skincare
        'serum': 'Skincare > Serums',
        'cleanser': 'Skincare > Cleansers',
        'moisturizer': 'Skincare > Moisturizers',
        'toner': 'Skincare > Toners',
        'mask': 'Skincare > Masks',
        'scrub': 'Skincare > Exfoliators',
        
        # Nails
        'nail': 'Makeup > Nails',
        'polish': 'Makeup > Nails',
    },
    
    'default': 'Makeup > Other'
}