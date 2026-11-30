
import csv
import json
import requests
from bs4 import BeautifulSoup

def scrape_quotes():
    """Scrapes quotes and authors from Quotes to Scrape sandbox site."""
    base_url = "http://quotes.toscrape.com/"
    scraped_data = []

    print(f"Connecting to target website: {base_url}...")
    
    try:
        response = requests.get(base_url, timeout=10)
        
        if response.status_code != 200:
            print(f"❌ Failed to retrieve page. Status code: {response.status_code}")
            return
            
        # Parse the HTML content using BeautifulSoup
        soup = BeautifulSoup(response.text, 'html.parser')
        
        # Find all quote containers on the page
        quote_divs = soup.find_all('div', class_='quote')
        
        print(f"Found {len(quote_divs)} quotes on the page. Extracting data...")

        for idx, item in enumerate(quote_divs, start=1):
            # Extract quote text
            text = item.find('span', class_='text').get_text(strip=True)
            
            # Extract author
            author = item.find('small', class_='author').get_text(strip=True)
            
            # Extract tags associated with the quote
            tags = [tag.get_text(strip=True) for tag in item.find_all('a', class_='tag')]

            # Store in a dictionary
            quote_item = {
                "id": idx,
                "quote": text,
                "author": author,
                "tags": ", ".join(tags)
            }
            scraped_data.append(quote_item)

        return scraped_data

    except requests.exceptions.RequestException as e:
        print(f"❌ Network or connection error: {e}")
        return []

def save_to_json(data, filename="scraped_quotes.json"):
    """Saves scraped data to a JSON file."""
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)
    print(f"💾 Data successfully saved to JSON: {filename}")

def save_to_csv(data, filename="scraped_quotes.csv"):
    """Saves scraped data to a CSV file."""
    if not data:
        return
        
    keys = data[0].keys()
    with open(filename, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=keys)
        writer.writeheader()
        writer.writerows(data)
    print(f"💾 Data successfully saved to CSV: {filename}")

def web_scraper_app():
    print("=" * 50)
    print("      SYNENT PYTHON TASK 8: WEB SCRAPER")
    print("=" * 50)
    
    # Run the scraper
    data = scrape_quotes()

    if data:
        print("\n--- SAMPLE EXTRACTED DATA ---")
        for item in data[:3]: # Display first 3 items as a preview
            print(f"  [{item['id']}] \"{item['quote']}\"")
            print(f"       — {item['author']} (Tags: {item['tags']})")
        print("-" * 50)

        # Export options
        save_to_json(data)
        save_to_csv(data)
        print("\n✅ Web scraping and data export completed successfully!")
    else:
        print("⚠️ No data was scraped.")

if __name__ == "__main__":
    web_scraper_app()