
import csv
import json
import requests
from bs4 import BeautifulSoup

def scrape_live_quotes(url="http://quotes.toscrape.com/"):
    """Fetches and parses a live webpage using requests and BeautifulSoup."""
    print(f"Connecting to live target website: {url}...")
    
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/115.0.0.0 Safari/537.36"
    }

    try:
        # Send HTTP GET request with a timeout
        response = requests.get(url, headers=headers, timeout=10)
        
        if response.status_code != 200:
            print(f"❌ Failed to retrieve page. HTTP Status Code: {response.status_code}")
            return []
            
        # Parse the live HTML response
        soup = BeautifulSoup(response.text, 'html.parser')
        quote_divs = soup.find_all('div', class_='quote')
        
        print(f"Successfully connected! Found {len(quote_divs)} quotes. Extracting data...")

        scraped_data = []
        for idx, item in enumerate(quote_divs, start=1):
            text = item.find('span', class_='text').get_text(strip=True)
            author = item.find('small', class_='author').get_text(strip=True)
            tags = [tag.get_text(strip=True) for tag in item.find_all('a', class_='tag')]

            quote_item = {
                "id": idx,
                "quote": text,
                "author": author,
                "tags": ", ".join(tags)
            }
            scraped_data.append(quote_item)

        return scraped_data

    except requests.exceptions.ConnectionError:
        print("❌ Network Connection Error: Unable to resolve or connect to the server. Please check your internet connection.")
        return []
    except requests.exceptions.Timeout:
        print("❌ Request Timeout: The server took too long to respond.")
        return []
    except requests.exceptions.RequestException as e:
        print(f"❌ An unexpected error occurred: {e}")
        return []

def save_to_json(data, filename="live_scraped_quotes.json"):
    """Saves scraped data to a JSON file."""
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)
    print(f"💾 Data successfully saved to JSON: {filename}")

def save_to_csv(data, filename="live_scraped_quotes.csv"):
    """Saves scraped data to a CSV file."""
    if not data:
        return
        
    keys = data[0].keys()
    with open(filename, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=keys)
        writer.writeheader()
        writer.writerows(data)
    print(f"💾 Data successfully saved to CSV: {filename}")

def live_scraper_app():
    print("=" * 50)
    print("      SYNENT PYTHON TASK 8: LIVE WEB SCRAPER")
    print("=" * 50)
    
    target_url = "http://quotes.toscrape.com/"
    data = scrape_live_quotes(target_url)

    if data:
        print("\n--- SAMPLE EXTRACTED DATA ---")
        for item in data[:3]: # Preview first 3 items
            print(f"  [{item['id']}] \"{item['quote']}\"")
            print(f"       — {item['author']} (Tags: {item['tags']})")
        print("-" * 50)

        save_to_json(data)
        save_to_csv(data)
        print("\n✅ Live scraping and file export completed successfully!")
    else:
        print("⚠️ No data processed. Please ensure you have an active internet connection when running live requests.")

if __name__ == "__main__":
    live_scraper_app()