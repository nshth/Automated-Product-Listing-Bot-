from scraper import scrape_products
from csv_generator import csv_gen

def main():
    product_data = scrape_products()

    if product_data:
        csv_gen(product_data)
    else:
        print("Nothing to save")

if __name__ == "__main__":
    main()
