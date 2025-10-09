from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
import os 
from dotenv import load_dotenv
import time

load_dotenv()

# initialize llm

def enhance_content(cleaned_products_data):

    if not cleaned_products_data:
        print("Nothing to print.")

    enhanced = []
    for product in cleaned_products_data:
        try:
            enhanced_product = enhance_single_product()
            enhanced.append(enhanced_product)
            time.sleep(0.5)
        except Exception as e:
            print("error while enhancing:{e}")
            enhanced.append(product)

    return enhanced



def enhance_single_product():
    generate_seo_title()
    generate_variant_description()
    generate_short_description()
    generate_tags()