woocommerce_defaults = {
    'Type': 'simple',  # simple, variable, grouped, external
    
    'Published': 1,  # 1 = published, 0 = draft
    'Is featured?': 0,  # 1 = yes, 0 = no
    'Visibility in catalog': 'visible',  # visible, catalog, search, hidden
    
    'Tax status': 'taxable',  # taxable, shipping, none
    'Tax class': '',  # empty = standard rate
    
    'Backorders allowed?': 0,  # 0 = no, 1 = notify, 2 = yes
    'Sold individually?': 0,  # 1 = yes (limit 1 per order)
    
    'Length': '',
    'Width': '',
    'Weight': '',
    'Height': '',
    
    'Allow customer reviews?': 1,  # 1 = yes, 0 = no
    
    'Download limit': '',
    'Download expiry days': '',
    
    'Parent': '',  # For variable products
    'Grouped products': '',
    'Upsells': '',  # Related products to upsell
    'Cross-sells': '',  # Products shown in cart
    
    'External URL': '',
    'Button text': '',
    
    'Position': 0,  # Menu order
    
    'Date sale price starts': '',
    'Date sale price ends': '',
    
    'Sale price': '',  # Empty if not on sale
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