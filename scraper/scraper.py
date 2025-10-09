import requests
import json
from bs4 import BeautifulSoup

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
    p_info = []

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
        
        for variant in data.get("variants", []):
            p_info.append({
                "Product_name": title,
                "variant_name": variant["title"],
                "description": p_description,
                "sku": variant["sku"],
                "price": variant["price"] / 100,
                "in_stock": variant["available"],
                "img": "https:" + variant["featured_image"]["src"] if variant.get("featured_image") else None
            })

    return p_info[:5]

if __name__ == '__main__':
    scraped_data = scrape_products()
    if scraped_data:
        print(f"Total products (with variants): {len(scraped_data)}")
        print("\nFirst 5 products:")
        for product in scraped_data[:5]:
            print(f"\n{product['Product_name']}")
            print(f"\n{product['variant_name']}")
            print(f"  SKU: {product['sku']}")
            print(f"  Price: {product['price']}")
            print(f"  In Stock: {product['in_stock']}")