"""
Advanced Web Scraping Examples

This file contains more complex scraping scenarios and techniques.
"""

from web_scraper import WebScraper
from datetime import datetime
import time


def example_scrape_with_authentication():
    """
    Example: Scraping a site that requires login (demonstration only).
    
    Note: Always check if the website's ToS allows automated access.
    """
    print("\n=== Advanced Example 1: Authentication (Concept) ===")
    
    scraper = WebScraper('https://example.com')
    
    # Login credentials (never hardcode in production!)
    login_data = {
        'username': 'your_username',
        'password': 'your_password'
    }
    
    # Perform login
    login_url = 'https://example.com/login'
    response = scraper.session.post(login_url, data=login_data)
    
    # Session now maintains cookies for authenticated requests
    # Now you can access protected pages
    protected_page = scraper.fetch_page('https://example.com/protected')
    
    print("Authentication example (conceptual demonstration)")
    scraper.close()


def example_handle_dynamic_content():
    """
    Example: Dealing with AJAX-loaded content.
    
    Note: For true JavaScript rendering, use Selenium or Playwright.
    This example shows how to find API endpoints.
    """
    print("\n=== Advanced Example 2: Finding API Endpoints ===")
    
    scraper = WebScraper('https://example.com')
    
    # Many sites load data via JSON API
    # You can often find these by inspecting Network tab in DevTools
    api_url = 'https://example.com/api/products?page=1&limit=20'
    
    response = scraper.fetch_page(api_url)
    if response:
        import json
        data = json.loads(response.text)
        print(f"API returned {len(data.get('results', []))} items")
        print("Tip: APIs often return cleaner, structured data than HTML!")
    
    scraper.close()


def example_scrape_with_filters():
    """
    Example: Implementing custom filters and data validation.
    """
    print("\n=== Advanced Example 3: Data Filtering & Validation ===")
    
    scraper = WebScraper('http://quotes.toscrape.com')
    
    response = scraper.fetch_page('http://quotes.toscrape.com')
    if response:
        soup = scraper.parse_html(response.text)
        
        # Extract quotes with filtering
        quotes_data = []
        for quote in soup.select('.quote'):
            text = scraper.extract_text(quote, '.text')
            author = scraper.extract_text(quote, '.author')
            tags = scraper.extract_text(quote, '.tag', multiple=True)
            
            # Filter: Only quotes with specific tags
            if tags and 'inspirational' in tags:
                # Validate: Check data quality
                if text and author and len(text) > 10:
                    quotes_data.append({
                        'text': text,
                        'author': author,
                        'tags': tags,
                        'length': len(text)
                    })
        
        print(f"Found {len(quotes_data)} inspirational quotes")
        print(f"Average length: {sum(q['length'] for q in quotes_data) / len(quotes_data):.1f} chars")
    
    scraper.close()


def example_concurrent_scraping():
    """
    Example: Conceptual demonstration of concurrent scraping.
    
    Note: For production, use threading, asyncio, or Scrapy.
    This is a simplified demonstration.
    """
    print("\n=== Advanced Example 4: Batch Scraping (Sequential) ===")
    
    scraper = WebScraper('http://quotes.toscrape.com')
    
    # List of URLs to scrape
    urls = [
        'http://quotes.toscrape.com/page/1/',
        'http://quotes.toscrape.com/page/2/',
        'http://quotes.toscrape.com/page/3/',
    ]
    
    results = []
    start_time = time.time()
    
    for url in urls:
        response = scraper.fetch_page(url)
        if response:
            soup = scraper.parse_html(response.text)
            quotes = scraper.extract_text(soup, '.quote .text', multiple=True)
            results.extend(quotes)
    
    elapsed = time.time() - start_time
    print(f"Scraped {len(urls)} pages in {elapsed:.2f} seconds")
    print(f"Total quotes collected: {len(results)}")
    print("\nNote: For true concurrent scraping, consider using:")
    print("  - threading.Thread for I/O-bound tasks")
    print("  - asyncio with aiohttp for async requests")
    print("  - Scrapy framework for large-scale projects")
    
    scraper.close()


def example_error_recovery():
    """
    Example: Robust error handling and recovery.
    """
    print("\n=== Advanced Example 5: Error Recovery ===")
    
    scraper = WebScraper('http://quotes.toscrape.com')
    
    # List of URLs (some might fail)
    urls = [
        'http://quotes.toscrape.com/page/1/',
        'http://quotes.toscrape.com/invalid-page/',  # Will fail
        'http://quotes.toscrape.com/page/2/',
    ]
    
    successful = 0
    failed = 0
    all_data = []
    
    for url in urls:
        try:
            response = scraper.fetch_page(url)
            if response and response.status_code == 200:
                soup = scraper.parse_html(response.text)
                quotes = scraper.extract_text(soup, '.quote .text', multiple=True)
                
                if quotes:
                    all_data.extend(quotes)
                    successful += 1
                    print(f"✓ {url} - {len(quotes)} quotes")
                else:
                    print(f"⚠ {url} - No data found")
            else:
                failed += 1
                print(f"✗ {url} - Failed")
                
        except Exception as e:
            failed += 1
            print(f"✗ {url} - Error: {str(e)}")
            continue  # Continue with next URL
    
    print(f"\nResults: {successful} successful, {failed} failed")
    print(f"Total data collected: {len(all_data)} items")
    
    scraper.close()


def example_smart_selectors():
    """
    Example: Using advanced CSS selectors and XPath concepts.
    """
    print("\n=== Advanced Example 6: Advanced CSS Selectors ===")
    
    scraper = WebScraper('http://quotes.toscrape.com')
    
    response = scraper.fetch_page('http://quotes.toscrape.com')
    if response:
        soup = scraper.parse_html(response.text)
        
        # Various selector techniques
        print("\nSelector Examples:")
        
        # 1. Direct child selector
        quotes = soup.select('.quote > .text')
        print(f"  Direct child (>): {len(quotes)} quotes")
        
        # 2. Attribute selector
        links = soup.select('a[href*="author"]')
        print(f"  Attribute contains: {len(links)} author links")
        
        # 3. Nth-child selector
        first_quote = soup.select('.quote:nth-child(1) .text')
        print(f"  First quote: {first_quote[0].get_text()[:50]}..." if first_quote else "")
        
        # 4. Multiple classes
        elements = soup.select('.tag-item.tag')
        print(f"  Multiple classes: {len(elements)} tags")
        
        # 5. Descendant selector (space)
        authors = soup.select('.quote .author')
        print(f"  Descendant: {len(authors)} authors")
        
        # 6. Combining selectors
        specific = soup.select('div.quote span.text')
        print(f"  Combined: {len(specific)} specific elements")
    
    scraper.close()


def example_data_transformation():
    """
    Example: Transforming and enriching scraped data.
    """
    print("\n=== Advanced Example 7: Data Transformation ===")
    
    scraper = WebScraper('http://quotes.toscrape.com')
    
    response = scraper.fetch_page('http://quotes.toscrape.com')
    if response:
        soup = scraper.parse_html(response.text)
        
        transformed_data = []
        
        for quote_elem in soup.select('.quote'):
            text = scraper.extract_text(quote_elem, '.text')
            author = scraper.extract_text(quote_elem, '.author')
            tags = scraper.extract_text(quote_elem, '.tag', multiple=True)
            
            # Transform and enrich data
            item = {
                'id': len(transformed_data) + 1,  # Generate ID
                'quote': text.strip('"'),  # Remove quotes
                'author': author,
                'tags': tags,
                'tag_count': len(tags) if tags else 0,
                'word_count': len(text.split()),
                'char_count': len(text),
                'has_inspirational_tag': 'inspirational' in (tags or []),
                'scraped_date': datetime.now().strftime('%Y-%m-%d'),
                'scraped_time': datetime.now().strftime('%H:%M:%S'),
                'source_url': 'http://quotes.toscrape.com'
            }
            
            transformed_data.append(item)
        
        # Display sample
        print(f"Transformed {len(transformed_data)} quotes")
        if transformed_data:
            sample = transformed_data[0]
            print("\nSample transformed record:")
            for key, value in sample.items():
                print(f"  {key}: {value}")
        
        # Save enriched data
        scraper.save_to_json(transformed_data, 'enriched_quotes.json')
    
    scraper.close()


def example_incremental_scraping():
    """
    Example: Incremental scraping (only scrape new content).
    
    Useful for regularly updating a dataset without re-scraping everything.
    """
    print("\n=== Advanced Example 8: Incremental Scraping Concept ===")
    
    # In production, you'd load previous data from a file
    previous_quotes = set([
        "The world as we have created it...",
        "It is our choices, Harry..."
    ])
    
    scraper = WebScraper('http://quotes.toscrape.com')
    response = scraper.fetch_page('http://quotes.toscrape.com')
    
    if response:
        soup = scraper.parse_html(response.text)
        current_quotes = scraper.extract_text(soup, '.quote .text', multiple=True)
        
        # Only process new quotes
        new_quotes = [q for q in current_quotes if q not in previous_quotes]
        
        print(f"Total quotes on page: {len(current_quotes)}")
        print(f"Previously scraped: {len(previous_quotes)}")
        print(f"New quotes found: {len(new_quotes)}")
        
        if new_quotes:
            print("\nNew quotes to process:")
            for quote in new_quotes[:3]:  # Show first 3
                print(f"  - {quote[:60]}...")
    
    scraper.close()


# Run all advanced examples
if __name__ == "__main__":
    print("=" * 70)
    print("ADVANCED WEB SCRAPING EXAMPLES")
    print("=" * 70)
    
    try:
        # Run examples
        example_scrape_with_filters()
        example_concurrent_scraping()
        example_error_recovery()
        example_smart_selectors()
        example_data_transformation()
        example_incremental_scraping()
        
        # Conceptual examples (don't actually run)
        print("\n" + "=" * 70)
        print("\nNote: Some examples are conceptual demonstrations:")
        print("  - Authentication: Requires actual login credentials")
        print("  - Dynamic Content: Depends on specific website structure")
        print("\nFor production use, adapt these patterns to your specific needs!")
        
    except Exception as e:
        print(f"\nError in examples: {e}")
        print("Make sure you have internet connection and dependencies installed.")
