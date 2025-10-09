from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
import os 
from dotenv import load_dotenv
import time

load_dotenv()
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

llm = ChatGroq(
    model="llama-3.1-8b-instant",
    temperature=0.7,
    api_key=GROQ_API_KEY
)

def enhance_content(cleaned_products_data):

    if not cleaned_products_data:
        print("Nothing to print.")

    enhanced = []
    for product in cleaned_products_data:
        try:
            enhanced_product = enhance_single_product(product)
            enhanced.append(enhanced_product)
            time.sleep(0.2)
        except Exception as e:
            print("error while enhancing:{e}")
            enhanced.append(product)

    print("content enhanced")
    return enhanced



def enhance_single_product(product):
    full_name = product.get('full_name', '')
    variant_name = product.get('variant_name', '')
    base_description = product.get('description', '')
    category = product.get('category', '')

    enhanced = product.copy()

    enhanced['seo_title'] = generate_seo_title(full_name, variant_name)

    enhanced['enhanced_description'] = generate_variant_description(
        full_name, 
        variant_name, 
        base_description,
        category
    )

    enhanced['short_description'] = generate_short_description(
        enhanced['enhanced_description']
    )

    enhanced['tags'] = generate_tags(full_name, enhanced['enhanced_description'])

    return enhanced

def generate_seo_title(full_name, variant_name):
    prompt = PromptTemplate(
        input_variables=["name", "variant"],
        template="""You are an e-commerce SEO expert. Create a compelling, SEO-friendly product title.

    Product: {name}
    Variant: {variant}

    Requirements:
    - Maximum 60 characters
    - Include key benefits or features
    - Natural and appealing
    - Include variant name

    Return ONLY the title, nothing else. No quotes, no extra text."""
    )
    
    try:
        chain = prompt | llm
        response = chain.invoke({
            "name": full_name,
            "variant": variant_name
        })

        return response.content.strip().strip('"').strip("'")
    
    except Exception as e:
        print(f"SEO title error: {e}")
        return full_name


def generate_variant_description(full_name, variant_name, base_description, category):
    prompt = PromptTemplate(
        input_variables=["name", "variant", "base_desc", "category"],
        template="""You are a professional cosmetics product description writer for an e-commerce store.

        Product: {name}
        Variant/Shade: {variant}
        Category: {category}
        Base Description: {base_desc}

        Create a UNIQUE, compelling product description that:
        1. Starts with variant-specific content (e.g., "The {variant} shade is perfect for...")
        2. Describes what makes THIS specific variant/shade special
        3. Includes the product benefits from base description
        4. Is 150-200 words
        5. Uses persuasive, benefit-driven language
        6. Includes relevant keywords naturally
        7. Ends with a subtle call-to-action

        Write in a professional yet friendly tone. Make it UNIQUE - don't just repeat the base description!

        Return ONLY the description text, no titles, no extra formatting.
        """
        )
    
    try:
        chain = prompt | llm
        response = chain.invoke({
            "name": full_name,
            "variant": variant_name,
            "base_desc": base_description,
            "category": category
        })
        
        return response.content.strip().strip('"').strip("'")
    
    except Exception as e:
        print(f"Variant description error: {e}")
        return f"Experience the {variant_name} shade. {base_description}"

def generate_short_description(enhanced_description):
    prompt = PromptTemplate(
        input_variables=["description"],
        template="""Summarize this product description in ONE compelling sentence (maximum 150 characters).
            Focus on the key benefit.

            Description: {description}

            Return ONLY the short sentence, nothing else."""
                )
    try:
        chain = prompt | llm
        response = chain.invoke({
            "description": enhanced_description,
        })
        short = response.content.strip().strip('"').strip("'")
        return short[:150] if len(short) > 150 else short
    
    except Exception as e:
        print(f"short description error: {e}")
        sentences = enhanced_description.split('.')
        return sentences[0][:150] if sentences else enhanced_description[:150]

def generate_tags(product_name, description):
    prompt = PromptTemplate(
        input_variables=["name", "description"],
        template="""Generate 6-8 relevant product tags for this cosmetics product for an e-commerce store.

        Product: {name}
        Description: {description}

        Requirements:
        - Mix of specific and general tags
        - Include product type, features, benefits
        - Use lowercase
        - Comma-separated list
        - No hashtags
        - No quotes

        Example format: matte lipstick, long-lasting, organic, cruelty-free, liquid lip cream

        Return ONLY the comma-separated tags, nothing else."""
            )
    
    try:
        chain = prompt | llm
        response = chain.invoke({
            "name": product_name,
            "description": description
        })
        tags = response.content.strip().strip('"').strip("'")
        return tags
    
    except Exception as e:
        print(f"Tags error: {e}")
        words = product_name.lower().replace(' - ', ', ').split()
        return ', '.join(words[:5])
    
