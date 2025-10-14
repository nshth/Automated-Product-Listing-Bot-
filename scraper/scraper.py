import requests
import json
from bs4 import BeautifulSoup
from collections import defaultdict # do what?

def fetch_page(url: str):
    headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}
    try:
        response = requests.get(url, headers=headers)
        response.raise_for_status() 
        return response
    except requests.exceptions.RequestException as e:
        print(f'Error fetching page: {e}')
        return None

def scrape_products():
    url = "https://www.britishcosmetics.com/collections/shop-all"
    resp = fetch_page(url)
    if not resp:
        return

    soup = BeautifulSoup(resp.text, 'html.parser')

    products_dict = defaultdict(lambda: {
        'variants': []
    })

    products = soup.find_all('li', class_="product")

    for product in products:
        p = product.find('div', class_="product-item")
        data_raw = p.get("data-json-product")
        if not data_raw:
            print(f"Failed to parse JSON for a product")
            continue

        try:
            data = json.loads(data_raw)
        except json.JSONDecodeError:
            print(f"Failed to parse JSON for a product")
            continue

        title = data.get("handle", '')

        card = product.find('div', class_='card')
        info = card.find('div', class_="card-information")

        description_tag = info.find('div', class_="card-summary")
        p_description = description_tag.get_text(strip=True) if description_tag else None
        
        if not products_dict[title].get('product_handle'):
            products_dict[title].update({
                'product_name': title,
                'product_id': data.get('id'),
                'description': p_description,
            })
            
        for variant in data.get("variants", []):
            variant_data = {
                "variant_id": variant.get("id"),
                "variant_name": variant.get("title"),
                "full_name": variant.get("name"),  
                "sku": variant.get("sku"),
                "price": variant.get("price", 0) / 100,
                "in_stock": variant.get("available", False)
            }

            featured_image = variant.get("featured_image")
            if featured_image and isinstance(featured_image, dict):
                variant_data["image_url"] = "https:" + featured_image.get("src", "")
            else:
                variant_data["image_url"] = None
            
            products_dict[title]['variants'].append(variant_data)

    products_list = list(products_dict.values())
    return products_list[:1]

