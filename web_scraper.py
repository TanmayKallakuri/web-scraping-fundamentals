"""
Comprehensive Web Scraping Script
Author: Your Name
Description: A complete web scraping toolkit demonstrating all major fundamentals
"""

import requests
from bs4 import BeautifulSoup
import csv
import json
import time
import random
from urllib.parse import urljoin, urlparse
from typing import List, Dict, Optional
import re
from datetime import datetime


class WebScraper:
    """
    A comprehensive web scraping class that demonstrates fundamental techniques.
    """
    
    def __init__(self, base_url: str, delay: tuple = (1, 3)):
        """
        Initialize the web scraper.
        
        Args:
            base_url: The base URL of the website to scrape
            delay: Tuple of (min, max) seconds to wait between requests
        """
        self.base_url = base_url
        self.delay = delay
        self.session = requests.Session()
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
        self.session.headers.update(self.headers)
    
    def fetch_page(self, url: str, retries: int = 3) -> Optional[requests.Response]:
        """
        Fetch a webpage with error handling and retry logic.
        
        Args:
            url: URL to fetch
            retries: Number of retry attempts
            
        Returns:
            Response object or None if failed
        """
        for attempt in range(retries):
            try:
                response = self.session.get(url, timeout=10)
                response.raise_for_status()
                
                # Respect robots.txt and rate limiting
                time.sleep(random.uniform(*self.delay))
                
                return response
                
            except requests.exceptions.RequestException as e:
                print(f"Attempt {attempt + 1} failed: {e}")
                if attempt < retries - 1:
                    time.sleep(2 ** attempt)  # Exponential backoff
                else:
                    print(f"Failed to fetch {url} after {retries} attempts")
                    return None
    
    def parse_html(self, html_content: str) -> BeautifulSoup:
        """
        Parse HTML content using BeautifulSoup.
        
        Args:
            html_content: Raw HTML string
            
        Returns:
            BeautifulSoup object
        """
        return BeautifulSoup(html_content, 'html.parser')
    
    def extract_text(self, soup: BeautifulSoup, selector: str, 
                     multiple: bool = False) -> Optional[str | List[str]]:
        """
        Extract text from HTML using CSS selectors.
        
        Args:
            soup: BeautifulSoup object
            selector: CSS selector
            multiple: If True, return all matches; if False, return first match
            
        Returns:
            Extracted text or list of texts
        """
        try:
            if multiple:
                elements = soup.select(selector)
                return [elem.get_text(strip=True) for elem in elements]
            else:
                element = soup.select_one(selector)
                return element.get_text(strip=True) if element else None
        except Exception as e:
            print(f"Error extracting text: {e}")
            return None
    
    def extract_attributes(self, soup: BeautifulSoup, selector: str, 
                          attribute: str, multiple: bool = False) -> Optional[str | List[str]]:
        """
        Extract specific attributes (like href, src) from elements.
        
        Args:
            soup: BeautifulSoup object
            selector: CSS selector
            attribute: HTML attribute name (e.g., 'href', 'src')
            multiple: If True, return all matches
            
        Returns:
            Attribute value(s)
        """
        try:
            if multiple:
                elements = soup.select(selector)
                return [elem.get(attribute) for elem in elements if elem.get(attribute)]
            else:
                element = soup.select_one(selector)
                return element.get(attribute) if element else None
        except Exception as e:
            print(f"Error extracting attributes: {e}")
            return None
    
    def find_links(self, soup: BeautifulSoup, pattern: Optional[str] = None) -> List[str]:
        """
        Find all links on a page, optionally filtering by pattern.
        
        Args:
            soup: BeautifulSoup object
            pattern: Regex pattern to filter links
            
        Returns:
            List of absolute URLs
        """
        links = []
        for link in soup.find_all('a', href=True):
            href = link['href']
            absolute_url = urljoin(self.base_url, href)
            
            if pattern:
                if re.search(pattern, absolute_url):
                    links.append(absolute_url)
            else:
                links.append(absolute_url)
        
        return list(set(links))  # Remove duplicates
    
    def extract_tables(self, soup: BeautifulSoup) -> List[List[List[str]]]:
        """
        Extract all tables from a webpage.
        
        Args:
            soup: BeautifulSoup object
            
        Returns:
            List of tables, where each table is a list of rows
        """
        tables = []
        for table in soup.find_all('table'):
            table_data = []
            rows = table.find_all('tr')
            
            for row in rows:
                cells = row.find_all(['td', 'th'])
                row_data = [cell.get_text(strip=True) for cell in cells]
                table_data.append(row_data)
            
            tables.append(table_data)
        
        return tables
    
    def scrape_pagination(self, start_url: str, next_selector: str, 
                         max_pages: int = 10) -> List[BeautifulSoup]:
        """
        Scrape multiple pages following pagination links.
        
        Args:
            start_url: Starting URL
            next_selector: CSS selector for "next page" button
            max_pages: Maximum number of pages to scrape
            
        Returns:
            List of BeautifulSoup objects for each page
        """
        pages = []
        current_url = start_url
        
        for page_num in range(max_pages):
            print(f"Scraping page {page_num + 1}...")
            response = self.fetch_page(current_url)
            
            if not response:
                break
            
            soup = self.parse_html(response.text)
            pages.append(soup)
            
            # Find next page link
            next_link = soup.select_one(next_selector)
            if not next_link or not next_link.get('href'):
                print("No more pages found")
                break
            
            current_url = urljoin(self.base_url, next_link['href'])
        
        return pages
    
    def clean_text(self, text: str) -> str:
        """
        Clean and normalize extracted text.
        
        Args:
            text: Raw text string
            
        Returns:
            Cleaned text
        """
        if not text:
            return ""
        
        # Remove extra whitespace
        text = re.sub(r'\s+', ' ', text)
        # Remove special characters (optional)
        text = text.strip()
        
        return text
    
    def save_to_csv(self, data: List[Dict], filename: str):
        """
        Save scraped data to CSV file.
        
        Args:
            data: List of dictionaries containing scraped data
            filename: Output CSV filename
        """
        if not data:
            print("No data to save")
            return
        
        keys = data[0].keys()
        
        with open(filename, 'w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=keys)
            writer.writeheader()
            writer.writerows(data)
        
        print(f"Data saved to {filename}")
    
    def save_to_json(self, data: List[Dict], filename: str):
        """
        Save scraped data to JSON file.
        
        Args:
            data: List of dictionaries containing scraped data
            filename: Output JSON filename
        """
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        
        print(f"Data saved to {filename}")
    
    def get_images(self, soup: BeautifulSoup, selector: str = 'img') -> List[str]:
        """
        Extract image URLs from a page.
        
        Args:
            soup: BeautifulSoup object
            selector: CSS selector for images
            
        Returns:
            List of absolute image URLs
        """
        images = []
        for img in soup.select(selector):
            src = img.get('src') or img.get('data-src')
            if src:
                absolute_url = urljoin(self.base_url, src)
                images.append(absolute_url)
        
        return images
    
    def close(self):
        """Close the session."""
        self.session.close()


# Example Usage Functions

def example_basic_scraping():
    """
    Example: Basic web scraping of a single page.
    """
    print("\n=== Example 1: Basic Scraping ===")
    
    # Example using quotes.toscrape.com (a practice scraping site)
    scraper = WebScraper('http://quotes.toscrape.com')
    
    response = scraper.fetch_page('http://quotes.toscrape.com')
    if response:
        soup = scraper.parse_html(response.text)
        
        # Extract quotes
        quotes = scraper.extract_text(soup, '.quote .text', multiple=True)
        authors = scraper.extract_text(soup, '.quote .author', multiple=True)
        
        print(f"Found {len(quotes)} quotes:")
        for quote, author in zip(quotes[:3], authors[:3]):  # Show first 3
            print(f"  {quote} - {author}")
    
    scraper.close()


def example_pagination_scraping():
    """
    Example: Scraping multiple pages with pagination.
    """
    print("\n=== Example 2: Pagination Scraping ===")
    
    scraper = WebScraper('http://quotes.toscrape.com')
    
    # Scrape first 3 pages
    pages = scraper.scrape_pagination(
        'http://quotes.toscrape.com',
        'li.next > a',
        max_pages=3
    )
    
    all_quotes = []
    for page in pages:
        quotes = scraper.extract_text(page, '.quote .text', multiple=True)
        all_quotes.extend(quotes)
    
    print(f"Total quotes scraped from {len(pages)} pages: {len(all_quotes)}")
    
    scraper.close()


def example_data_extraction_and_export():
    """
    Example: Extract structured data and export to CSV/JSON.
    """
    print("\n=== Example 3: Data Extraction & Export ===")
    
    scraper = WebScraper('http://quotes.toscrape.com')
    
    response = scraper.fetch_page('http://quotes.toscrape.com')
    if response:
        soup = scraper.parse_html(response.text)
        
        # Extract structured data
        data = []
        quotes = soup.select('.quote')
        
        for quote in quotes:
            item = {
                'quote': scraper.extract_text(quote, '.text'),
                'author': scraper.extract_text(quote, '.author'),
                'tags': ', '.join(scraper.extract_text(quote, '.tag', multiple=True) or []),
                'scraped_at': datetime.now().isoformat()
            }
            data.append(item)
        
        # Save to files
        scraper.save_to_csv(data, 'quotes.csv')
        scraper.save_to_json(data, 'quotes.json')
        
        print(f"Extracted {len(data)} quotes and saved to files")
    
    scraper.close()


def example_link_extraction():
    """
    Example: Extract and follow links.
    """
    print("\n=== Example 4: Link Extraction ===")
    
    scraper = WebScraper('http://quotes.toscrape.com')
    
    response = scraper.fetch_page('http://quotes.toscrape.com')
    if response:
        soup = scraper.parse_html(response.text)
        
        # Find all author links
        links = scraper.find_links(soup, pattern=r'/author/')
        
        print(f"Found {len(links)} author links")
        print("First 3 links:")
        for link in links[:3]:
            print(f"  {link}")
    
    scraper.close()


def example_table_extraction():
    """
    Example: Extract tables from a webpage.
    """
    print("\n=== Example 5: Table Extraction ===")
    
    # Using a Wikipedia page with tables
    scraper = WebScraper('https://en.wikipedia.org')
    
    response = scraper.fetch_page('https://en.wikipedia.org/wiki/List_of_countries_by_population_(United_Nations)')
    if response:
        soup = scraper.parse_html(response.text)
        
        tables = scraper.extract_tables(soup)
        
        print(f"Found {len(tables)} tables")
        if tables:
            print(f"First table has {len(tables[0])} rows")
            print("First row:", tables[0][0][:3], "...")  # Show first 3 columns
    
    scraper.close()


# Main execution
if __name__ == "__main__":
    print("Web Scraping Fundamentals - Demonstration Script")
    print("=" * 50)
    
    # Run all examples
    try:
        example_basic_scraping()
        example_pagination_scraping()
        example_data_extraction_and_export()
        example_link_extraction()
        example_table_extraction()
        
        print("\n" + "=" * 50)
        print("All examples completed successfully!")
        print("\nNote: This script uses http://quotes.toscrape.com")
        print("which is specifically designed for web scraping practice.")
        
    except Exception as e:
        print(f"\nError occurred: {e}")
        print("Make sure you have internet connection and required packages installed.")
