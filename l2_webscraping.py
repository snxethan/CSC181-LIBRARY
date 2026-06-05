import json
import os
import re
import requests
from bs4 import BeautifulSoup
from datetime import datetime


# Global products list
products = []

# Choose which eCommerce site you'll be scraping from (ex: Books to Scrape, WebScraper.io)
# Books to Scrape, WebScraper.io (walmart didnt work :())


# Create a new Product class to represent the products you want to scrape (See the example data below)
# Example Attributes
# id (int) - PK in your system
# description (string) - A description of the product
# url (string) - Url to the product on the site you've chosen
# priceData (list of ProductPrice objects)

class Product:
    def __init__(self, id, description, url):
        self.id = id
        self.description = description
        self.url = url
        self.priceData = []
    
    def to_dict(self):
        return {
            "id": self.id,
            "description": self.description,
            "url": self.url,
            "priceData": [p.to_dict() for p in self.priceData]
        }
    
    @staticmethod
    def from_dict(data):
        product = Product(data["id"], data["description"], data["url"])
        product.priceData = [ProductPrice.from_dict(p) for p in data.get("priceData", [])]
        return product

# Create a new ProductPrice class to hold the scraped data about the product
# Example Attributes 
# productId (int) - The product this is for
# scrapeDate (datetime) - The date and time this was scraped (see https://www.w3schools.com/python/python_datetime.aspLinks to an external site.)
# price (decimal) - The current price when scraped
# averageRating (decimal) - The current averageRating when scraped (if available), If not, scrape some other useful info on the product.

class ProductPrice:
    def __init__(self, productId, scrapeDate, price, averageRating):
        self.productId = productId
        self.scrapeDate = scrapeDate
        self.price = price
        self.averageRating = averageRating
    
    # dictionary helpy method
    def to_dict(self):
        return {
            "productId": self.productId,
            "scrapeDate": self.scrapeDate,
            "price": self.price,
            "averageRating": self.averageRating
        }
    
    # this method convert a dictionary back to a ProductPrice object
    @staticmethod
    def from_dict(data):
        return ProductPrice(data["productId"], data["scrapeDate"], data["price"], data["averageRating"])


# Write helper functions to extract and parse the data from the HTML of the page. (extract price, extract rating)
def _extract_first_text(soup, selectors, attributes=("content", "aria-label", "title", "value")):
    # loop through the selectors and try to find an element that matches
    for selector in selectors:
        element = soup.select_one(selector)
        if element: # if found try to extract text or attributes
            text = element.get_text(strip=True)
            if text:
                return text
            for attribute in attributes: # try to extract from attributes if text is not found
                value = element.get(attribute)
                if value:
                    return str(value).strip() # convert to string and strip whitespace
    return None

def _parse_price(text):
    if not text:
        return None

    # Use regex to find a number in the text, allowing for commas and decimal points
    match = re.search(r"([0-9]+(?:,[0-9]{3})*(?:\.[0-9]{1,2})?)", text.replace(",", ""))
    if not match:
        return None

    # Try to convert the matched number to a float
    try:
        return float(match.group(1))
    except ValueError:
        return None

# Similar to _parse_price but for ratings, allowing for decimal points but not commas
def _parse_rating(text):
    if not text:
        return None

    match = re.search(r"([0-9]+(?:\.[0-9])?)", text)
    if not match:
        return None

    try:
        return float(match.group(1))
    except ValueError:
        return None

# Similar to _parse_price but for integers, allowing for commas but not decimal points
def _parse_int(text):
    if not text:
        return None

    match = re.search(r"([0-9]+)", text.replace(",", ""))
    if not match:
        return None

    try:
        return int(match.group(1))
    except ValueError:
        return None

# Books to Scrape has the rating as a class on a p element. extract that and converts it to a number.
def _books_rating_to_number(soup):
    rating_element = soup.select_one("p.star-rating")
    if not rating_element: 
        return None

    # the rating is stored as a class on p element
    rating_classes = rating_element.get("class", [])
    rating_map = {
        "One": 1,
        "Two": 2,
        "Three": 3,
        "Four": 4,
        "Five": 5,
    }

    for class_name in rating_classes:
        if class_name in rating_map:
            return rating_map[class_name]
    return None


# WebScraper.io has the review count in a p element that contains the word "review"
def _webscraper_review_count(soup):
    review_text = _extract_first_text(soup, ["p.description + p", "p"])
    if review_text and "review" in review_text.lower():
        # Try to extract the number of reviews from the text
        match = re.search(r"([0-9]+)\s+reviews?", review_text.lower())
        if match:
            return int(match.group(1))
        return _parse_int(review_text)

    page_text = soup.get_text(" ", strip=True)
    if "review" in page_text.lower():
        # Try to extract the number of reviews from the page text
        match = re.search(r"([0-9]+)\s+reviews?", page_text.lower())
        if match:
            return int(match.group(1))
        return _parse_int(page_text)
    return None

# When your script ends.
# Save the current data in memory to a data.json file

#example from our previous assignment
# global students

#     file_name = "FileIO_Practice/students.json"
#     if(os.path.exists(file_name)):
#         with open(file_name, "r") as f:
#             students = json.load(f)
#     else:
#         students = []

def load_data():
    global products
    # Create data directory if it doesn't exist
    if not os.path.exists("data"):
        os.makedirs("data")
    
    file_name = "data/products.json"
    # tried to use amazon & walmart. kept getting rate limited and html was getting bot-blocked. switched to books to scrape and webscraper.io which are designed for scraping practic
    default_products = [
        Product(1, "A Light in the Attic", "https://books.toscrape.com/catalogue/a-light-in-the-attic_1000/index.html"),
        Product(2, "Toshiba Portege X20W-D-10V Black/Blue", "https://webscraper.io/test-sites/e-commerce/static/product/145"),
        # Product(3,"Walmart Dining Chair Set","https://www.walmart.com/ip/Dining-Chair-Set-4-Modern-Kitchen-Dining-Chairs-Padded-Backrest-Soft-Seated-Living-Room-Home-Office-Easy-Assembly-Sturdy-Metal-Legs-Beige/18771220237")
    ],

    if os.path.exists(file_name):
        try:
            if os.path.getsize(file_name) == 0:
                raise json.JSONDecodeError("Empty JSON file", "", 0)

            with open(file_name, "r", encoding="utf-8") as f:
                data = json.load(f)

            products = [Product.from_dict(p) for p in data]
            save_data()
            return
        except (json.JSONDecodeError, OSError, TypeError, KeyError) as e:
            print(f"Warning: could not load {file_name}: {e}. Recreating default data.")

    products = default_products
    save_data()

def save_data():
    global products
    if not os.path.exists("data"):
        os.makedirs("data")
    
    with open("data/products.json", "w") as f:
        # When using json.dumps, you might need to convert your class into a dictionary that you can serialize. See resources below.
        json.dump([p.to_dict() for p in products], f, indent=4)

# When your script is run
# Load any existing data from data.json file (This is where we'll persist the data for this app)
# Show the user a simple console menu
# 1 - Scrape Current Price Data
# 2 - Show Product History

def main():
    load_data()
    while True:
        print("1 - Scrape Current Price Data")
        print("2 - Show Product History")
        print("3 - Exit")
        choice = input("Enter your choice: ")
        if choice == "1":
            scrape_current_price_data()
            pass
        elif choice == "2":
            show_product_history()
            pass
        elif choice == "3":
            save_data()
            break
        else:
            print("Invalid choice. Please try again.")
# When Scrap Current Price Data is selected.
# For each of your products your script should
# Request the associated page for the product to get the page/html
# Parse the current price of the product
# Create a new ProductPrice object for it and add it to the product
# Use  can use BeautifulSoupLinks to an external site. and requestsLinks to an external site. to accomplish the web scraping. (Or other python libraries)

def scrape_books_to_scrape_product(soup):
    """Scrape price and rating from Books to Scrape."""
    price_text = _extract_first_text(soup, ["p.price_color"])
    rating = _books_rating_to_number(soup)
    return _parse_price(price_text), rating

# def scrape_walmart_product(soup):
#     """
#     Scrapes price and rating/review info from Walmart product HTML.

#     This version works with Walmart's newer page structure where product data
#     is often stored inside embedded JSON instead of simple visible HTML tags.
#     """

#     # Try normal HTML selectors first
#     price_text = _extract_first_text(
#         soup,
#         [
#             "meta[property='product:price:amount']",
#             "meta[itemprop='price']",
#             "span[itemprop='price']",
#             "span[data-automation-id='product-price']",
#             "div[data-testid='price-wrap'] span",
#             "span[data-testid='price-current']"
#         ]
#     )

#     rating_text = _extract_first_text(
#         soup,
#         [
#             "meta[itemprop='ratingValue']",
#             "span[aria-label*='out of 5']",
#             "span[data-testid='reviews-and-ratings']",
#             "span[class*='rating']"
#         ]
#     )

#     price = _parse_price(price_text)
#     rating = _parse_rating(rating_text)

#     # Walmart often stores the useful product data inside embedded JSON.
#     page_text = str(soup)

#     # Example Walmart JSON pattern:
#     # "currentPrice":{"price":137.49,"priceString":"$137.49"}
#     if price is None:
#         price_match = re.search(
#             r'"currentPrice"\s*:\s*\{[^{}]*"price"\s*:\s*([0-9]+(?:\.[0-9]{1,2})?)',
#             page_text
#         )

#         if price_match:
#             price = float(price_match.group(1))

#     # Try average rating if it exists
#     if rating is None:
#         rating_match = re.search(
#             r'"averageRating"\s*:\s*([0-9]+(?:\.[0-9])?)',
#             page_text
#         )

#         if rating_match:
#             rating = float(rating_match.group(1))

#     # If there is no average rating, use review count as useful info
#     if rating is None:
#         review_count_match = re.search(
#             r'"reviewCount"\s*:\s*([0-9]+)',
#             page_text
#         )

#         if review_count_match:
#             rating = float(review_count_match.group(1))

#     return price, rating

def scrape_webscraper_product(soup):
    """Scrape price and review count from WebScraper.io."""
    price_text = _extract_first_text(soup, ["h4.price"])
    review_count = _webscraper_review_count(soup)
    return _parse_price(price_text), review_count

def scrape_current_price_data():
    global products
    # used ai to help create headers.
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
    }

    # For each product, scrape the current price data
    for product in products:
        try:
            # response = requests.get(product.url, headers=headers, timeout=20)
            response = requests.get(product.url, headers=headers, timeout=10)
            response.raise_for_status()
            soup = BeautifulSoup(response.content, "html.parser")

            price = None
            rating = None

            if "books.toscrape.com" in product.url.lower():
                price, rating = scrape_books_to_scrape_product(soup)
            elif "webscraper.io" in product.url.lower():
                price, rating = scrape_webscraper_product(soup)
            # elif "walmart.com" in product.url.lower():
            #     price, rating_or_detail = scrape_walmart_product(soup)
            else:
                print(f"  Unsupportedd website for {product.description}")
                continue

            if price is None and rating is None:
                print(f"  Could not find product data for {product.description} in the page HTML.")
                continue

            price_data = ProductPrice(product.id, datetime.now().isoformat(), price, rating)
            product.priceData.append(price_data)

            price_display = f"${price:.2f}" if isinstance(price, (int, float)) else str(price)
            rating_display = f"{rating:.1f}" if isinstance(rating, (int, float)) else str(rating)
            print(f"Scrapped {product.description}: Price={price_display}, Rating={rating_display}")
        except Exception as e:
            print(f"Error scraping {product.description}: {str(e)}")
    
    save_data()
    print("Price data scraped and saved!")

# When Show Product History is selected.
# Print a list of the products your app supports.
# When the user enters a valid option.
# Loop through all the recorded ProductPrice data you've collected for the selected product and print it out
def show_product_history():
    # Print a list of the products your app supports
    for i, product in enumerate(products):
        print(f"{i + 1} - {product.description}")
    choice = input("Enter the choice: ")
    if choice.isdigit() and 1 <= int(choice) <= len(products):
        selected_product = products[int(choice) - 1]
        # Loop through all the recorded ProductPrice data you've collected for the selected product and print it out
        if not selected_product.priceData:
            print("No hisdtory available for this product.")
        else:
            for price_data in selected_product.priceData:
                price_display = f"${price_data.price:.2f}" if isinstance(price_data.price, (int, float)) else price_data.price
                rating_display = f"{price_data.averageRating:.1f}" if isinstance(price_data.averageRating, (int, float)) else price_data.averageRating
                print(f"Date: {price_data.scrapeDate}, Price: {price_display}, Average Rating: {rating_display}")
    else:
        print("Not a choice brah.")

main()