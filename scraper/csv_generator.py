import csv

def csv_gen(product_data, filename = 'products.csv'):

    if not product_data:
        print("product_data not exist")
    
    fieldnames = product_data[0].keys()

    with open(filename, mode='w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=['product_name', 'img_src', 'description', 'price'])
        w.writeheader()
        for product in product_data:
            w.writerow(product)

    print(f"Data saved to {filename}")
