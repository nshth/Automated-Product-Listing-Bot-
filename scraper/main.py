from scraper.scraper import scrape_products
from scraper.csv_generator import csv_gen
from scraper.save_raw import save_raw_json
from scraper.data_cleaner import clean
from scraper.content_processor import enhance_content
from scraper.process_data import add_default
from scraper.save_processed import save_processed_json

def main():
    products_data = scrape_products() #done
    save_raw_json(products_data) #done

    cleaned_products_data = clean(products_data)
    save_processed_json(cleaned_products_data)

    enhanced_products_data = enhance_content(cleaned_products_data)

    # products_with_dufaults = add_default(enhanced_products_data)
    # processed_products = save_processed_data(products_with_dufaults)

    # if processed_products:
    #     csv_gen(processed_products)
    # else:
    #     print("Nothing to save")

if __name__ == "__main__":
    main()
