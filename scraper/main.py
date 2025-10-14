from scraper.scraper import scrape_products
from scraper.csv_generator import csv_gen
from scraper.save_raw import save_raw_json
from scraper.data_cleaner import clean
from scraper.content_processor import enhance_content
from scraper.process_data import add_default
from scraper.save_processed import save_processed_json

def main():
    products_data = scrape_products()
    save_raw_json(products_data) 

    cleaned_products_data = clean(products_data)

    enhanced_products_data = enhance_content(cleaned_products_data)

    parent_products, variations = add_default(enhanced_products_data)

    all_processed = {
        'parent_products': parent_products,
        'variations': variations,
        'summary': {
            'total_parents': len(parent_products),
            'total_variations': len(variations)
        }
    }
    
    save_processed_json(all_processed)

    if parent_products and variations:
        csv_gen(parent_products, variations)
    else:
        print("Nothing to save")

if __name__ == "__main__":
    main()
