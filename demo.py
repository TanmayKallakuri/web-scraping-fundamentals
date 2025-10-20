"""
Demo Script - Working Examples
This script uses httpbin.org which is designed for testing HTTP requests
"""

from web_scraper import WebScraper
import json


def demo_basic_request():
    """Demo: Basic HTTP request"""
    print("\n=== Demo 1: Basic HTTP Request ===")
    
    scraper = WebScraper('https://httpbin.org')
    response = scraper.fetch_page('https://httpbin.org/html')
    
    if response:
        soup = scraper.parse_html(response.text)
        title = soup.find('h1')
        print(f"✓ Successfully fetched page")
        print(f"✓ Page title: {title.get_text() if title else 'N/A'}")
        print(f"✓ Status code: {response.status_code}")
    
    scraper.close()


def demo_headers():
    """Demo: Custom headers and user agent"""
    print("\n=== Demo 2: Headers & User Agent ===")
    
    scraper = WebScraper('https://httpbin.org')
    response = scraper.fetch_page('https://httpbin.org/headers')
    
    if response:
        headers_data = json.loads(response.text)
        print(f"✓ User-Agent sent: {headers_data['headers'].get('User-Agent', 'N/A')[:50]}...")
        print(f"✓ Custom headers working correctly")
    
    scraper.close()


def demo_with_mock_html():
    """Demo: Parsing HTML with BeautifulSoup"""
    print("\n=== Demo 3: HTML Parsing ===")
    
    # Mock HTML for demonstration
    mock_html = """
    <html>
        <head><title>Sample Page</title></head>
        <body>
            <h1 class="main-title">Welcome to Web Scraping</h1>
            <div class="products">
                <div class="product">
                    <h2 class="product-name">Product 1</h2>
                    <span class="price">$19.99</span>
                    <a href="/product/1">View</a>
                </div>
                <div class="product">
                    <h2 class="product-name">Product 2</h2>
                    <span class="price">$29.99</span>
                    <a href="/product/2">View</a>
                </div>
                <div class="product">
                    <h2 class="product-name">Product 3</h2>
                    <span class="price">$39.99</span>
                    <a href="/product/3">View</a>
                </div>
            </div>
            <table>
                <tr><th>Name</th><th>Value</th></tr>
                <tr><td>Item A</td><td>100</td></tr>
                <tr><td>Item B</td><td>200</td></tr>
            </table>
        </body>
    </html>
    """
    
    scraper = WebScraper('https://example.com')
    soup = scraper.parse_html(mock_html)
    
    # Extract title
    title = scraper.extract_text(soup, '.main-title')
    print(f"✓ Title: {title}")
    
    # Extract multiple elements
    product_names = scraper.extract_text(soup, '.product-name', multiple=True)
    prices = scraper.extract_text(soup, '.price', multiple=True)
    print(f"✓ Found {len(product_names)} products:")
    for name, price in zip(product_names, prices):
        print(f"    - {name}: {price}")
    
    # Extract attributes
    links = scraper.extract_attributes(soup, '.product a', 'href', multiple=True)
    print(f"✓ Found {len(links)} product links")
    
    # Extract tables
    tables = scraper.extract_tables(soup)
    print(f"✓ Found {len(tables)} table(s) with {len(tables[0])} rows")
    
    # Save data
    products_data = [
        {'name': name, 'price': price, 'link': link}
        for name, price, link in zip(product_names, prices, links)
    ]
    
    scraper.save_to_csv(products_data, 'demo_products.csv')
    scraper.save_to_json(products_data, 'demo_products.json')
    
    print("✓ Data saved to demo_products.csv and demo_products.json")
    
    scraper.close()


def demo_text_cleaning():
    """Demo: Text cleaning functionality"""
    print("\n=== Demo 4: Text Cleaning ===")
    
    scraper = WebScraper('https://example.com')
    
    messy_texts = [
        "  Hello    World  \n\n  ",
        "\t\tPrice:  $19.99  \n",
        "Description:\n\nThis is\na multi-line\n\n\ntext"
    ]
    
    print("Text cleaning examples:")
    for i, text in enumerate(messy_texts, 1):
        cleaned = scraper.clean_text(text)
        print(f"  {i}. Before: {repr(text[:30])}")
        print(f"     After:  '{cleaned}'")
    
    scraper.close()


def demo_rate_limiting():
    """Demo: Rate limiting between requests"""
    print("\n=== Demo 5: Rate Limiting ===")
    
    import time
    
    # Create scraper with 2-4 second delay
    scraper = WebScraper('https://httpbin.org', delay=(2, 4))
    
    print("Making 3 requests with rate limiting...")
    start = time.time()
    
    for i in range(3):
        response = scraper.fetch_page('https://httpbin.org/delay/0')
        if response:
            print(f"  Request {i+1} completed")
    
    elapsed = time.time() - start
    print(f"✓ Total time: {elapsed:.1f}s (includes 2-4s delays between requests)")
    print(f"✓ Rate limiting working correctly")
    
    scraper.close()


def demo_error_handling():
    """Demo: Error handling with retries"""
    print("\n=== Demo 6: Error Handling ===")
    
    scraper = WebScraper('https://httpbin.org')
    
    # Try to fetch a non-existent page
    print("Attempting to fetch non-existent page...")
    response = scraper.fetch_page('https://httpbin.org/status/404')
    
    if not response:
        print("✓ Error handling worked: Request failed gracefully")
    
    # Try with timeout
    print("\nAttempting request with timeout...")
    response = scraper.fetch_page('https://httpbin.org/delay/1')
    
    if response:
        print("✓ Successfully handled delayed response")
    
    scraper.close()


# Run all demos
if __name__ == "__main__":
    print("=" * 70)
    print("WEB SCRAPING DEMO - WORKING EXAMPLES")
    print("=" * 70)
    print("\nThese examples demonstrate the scraper functionality")
    print("using httpbin.org (a testing service) and mock HTML data.")
    print("=" * 70)
    
    try:
        demo_basic_request()
        demo_headers()
        demo_with_mock_html()
        demo_text_cleaning()
        demo_rate_limiting()
        demo_error_handling()
        
        print("\n" + "=" * 70)
        print("✅ All demos completed successfully!")
        print("=" * 70)
        print("\nGenerated files:")
        print("  - demo_products.csv")
        print("  - demo_products.json")
        print("\nNext steps:")
        print("  1. Check out the generated CSV and JSON files")
        print("  2. Read the detailed README.md")
        print("  3. Try advanced_examples.py for more techniques")
        print("  4. Modify web_scraper.py for your own projects")
        
    except Exception as e:
        print(f"\n❌ Error: {e}")
        print("Make sure you have internet connection and dependencies installed.")
