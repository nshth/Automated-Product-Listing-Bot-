import requests
from bs4 import BeautifulSoup

def fetch_page(url: str):
    headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}
    try:
        response = requests.get(url, headers=headers)
        response.raise_for_status() # Checks for request errors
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
        card = product.find('div', class_='card')
        if not card:
            continue
            
        info = card.find('div', class_="card-information")
        if not info:
            continue

        img_tag = card.find('img', class_="motion-reduce")
        img_src = None
        if img_tag and 'src' in img_tag.attrs:
            img_src = 'https:' + img_tag['src']

        name_tag = info.find('a', class_="card-title")
        p_name = name_tag.get_text(strip=True) if name_tag else None

        description_tag = info.find('div', class_="card-summary")
        p_description = description_tag.get_text(strip=True) if description_tag else None
        
        price_container = info.find('div', class_='card-price')
        p_price = None
        if price_container:
            price_tag = price_container.find('span', class_="money")
            if price_tag:
                p_price = price_tag.get_text(strip=True)

        p_info.append({
            'product_name': p_name,
            'img_src': img_src,
            'description': p_description,
            'price': p_price
        })

    return p_info[:5]

if __name__ == '__main__':
    scraped_data = scrape_products()
    if scraped_data:
        print("\n--- Scraper Test Run ---")
        for product in scraped_data[:5]:
            print(product)