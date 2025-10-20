# Web Scraping Fundamentals - Python Tutorial

A comprehensive web scraping toolkit demonstrating all major fundamentals of web scraping in Python. Perfect for learning or as a starting point for your scraping projects!

## 🌟 Features

- ✅ Basic HTTP requests with error handling
- ✅ HTML parsing with BeautifulSoup
- ✅ CSS selector-based data extraction
- ✅ Pagination handling
- ✅ Rate limiting and polite scraping
- ✅ Retry logic with exponential backoff
- ✅ Link extraction and following
- ✅ Table extraction
- ✅ Image URL extraction
- ✅ Data export (CSV and JSON)
- ✅ Text cleaning and normalization
- ✅ Session management

## 📋 Prerequisites

```bash
Python 3.7+
```

## 🚀 Installation

1. Clone this repository:
```bash
git clone https://github.com/TanmayKallakuri/web-scraping-fundamentals.git
cd web-scraping-fundamentals
```

2. Install required packages:
```bash
pip install -r requirements.txt
```

## 📦 Dependencies

```
requests==2.31.0
beautifulsoup4==4.12.2
lxml==4.9.3
```

## 🎯 Quick Start

Run the demonstration script:
```bash
python web_scraper.py
```

This will run all example functions and demonstrate each feature.

## 📚 Class and Function Documentation

### `WebScraper` Class

The main class that encapsulates all web scraping functionality.

#### `__init__(base_url, delay=(1, 3))`

**Purpose:** Initialize the web scraper with base URL and rate limiting settings.

**Parameters:**
- `base_url` (str): The base URL of the website you're scraping
- `delay` (tuple): Min and max seconds to wait between requests (default: 1-3 seconds)

**Example:**
```python
scraper = WebScraper('https://example.com', delay=(2, 5))
```

**Key Concepts:**
- Sets up a persistent session for better performance
- Configures user-agent headers to identify the scraper
- Implements rate limiting to be respectful to servers

---

#### `fetch_page(url, retries=3)`

**Purpose:** Fetch a webpage with robust error handling and automatic retries.

**Parameters:**
- `url` (str): The URL to fetch
- `retries` (int): Number of retry attempts if request fails

**Returns:** 
- `requests.Response` object or `None` if all retries fail

**Example:**
```python
response = scraper.fetch_page('https://example.com/page')
if response:
    print(f"Status: {response.status_code}")
```

**Key Concepts:**
- Implements exponential backoff (waits longer between each retry)
- Handles network errors, timeouts, and HTTP errors
- Respects rate limiting with random delays
- Best practice for production scraping

---

#### `parse_html(html_content)`

**Purpose:** Parse raw HTML into a BeautifulSoup object for easy navigation and extraction.

**Parameters:**
- `html_content` (str): Raw HTML string

**Returns:**
- `BeautifulSoup` object

**Example:**
```python
soup = scraper.parse_html(response.text)
title = soup.title.string
```

**Key Concepts:**
- Uses 'html.parser' (built-in, no dependencies)
- Alternative parsers: 'lxml' (faster), 'html5lib' (more forgiving)

---

#### `extract_text(soup, selector, multiple=False)`

**Purpose:** Extract text content from HTML elements using CSS selectors.

**Parameters:**
- `soup` (BeautifulSoup): Parsed HTML object
- `selector` (str): CSS selector (e.g., '.class', '#id', 'div > p')
- `multiple` (bool): If True, returns all matches; if False, returns first match

**Returns:**
- Single string or list of strings (depending on `multiple`)

**Example:**
```python
# Single element
title = scraper.extract_text(soup, 'h1.title')

# Multiple elements
all_paragraphs = scraper.extract_text(soup, 'p', multiple=True)
```

**Key Concepts:**
- CSS selectors are powerful and flexible
- `.class` selects by class, `#id` selects by ID
- `>` is direct child, space is any descendant
- Automatically strips whitespace

---

#### `extract_attributes(soup, selector, attribute, multiple=False)`

**Purpose:** Extract specific HTML attributes like `href`, `src`, `data-*` attributes.

**Parameters:**
- `soup` (BeautifulSoup): Parsed HTML object
- `selector` (str): CSS selector
- `attribute` (str): Attribute name (e.g., 'href', 'src', 'data-id')
- `multiple` (bool): Return all matches or just first

**Returns:**
- Single attribute value or list of values

**Example:**
```python
# Get all image sources
image_urls = scraper.extract_attributes(soup, 'img', 'src', multiple=True)

# Get first link's href
first_link = scraper.extract_attributes(soup, 'a', 'href')
```

**Key Concepts:**
- Essential for extracting links, images, and metadata
- Can extract any HTML attribute
- Filters out elements without the specified attribute

---

#### `find_links(soup, pattern=None)`

**Purpose:** Find all links on a page, optionally filtering by regex pattern.

**Parameters:**
- `soup` (BeautifulSoup): Parsed HTML object
- `pattern` (str, optional): Regex pattern to filter links

**Returns:**
- List of absolute URLs (duplicates removed)

**Example:**
```python
# Get all links
all_links = scraper.find_links(soup)

# Get only product links
product_links = scraper.find_links(soup, pattern=r'/products/')
```

**Key Concepts:**
- Converts relative URLs to absolute URLs
- Regex filtering for specific link patterns
- Useful for crawling and following links

---

#### `extract_tables(soup)`

**Purpose:** Extract all HTML tables from a webpage into structured data.

**Parameters:**
- `soup` (BeautifulSoup): Parsed HTML object

**Returns:**
- List of tables, where each table is a list of rows (lists of cells)

**Example:**
```python
tables = scraper.extract_tables(soup)
for i, table in enumerate(tables):
    print(f"Table {i} has {len(table)} rows")
    print(f"First row: {table[0]}")
```

**Key Concepts:**
- Extracts both `<th>` and `<td>` elements
- Returns nested list structure: `[[[cell1, cell2], [cell1, cell2]], ...]`
- Perfect for scraping tabular data (statistics, prices, schedules)

---

#### `scrape_pagination(start_url, next_selector, max_pages=10)`

**Purpose:** Automatically scrape multiple pages by following pagination links.

**Parameters:**
- `start_url` (str): Starting URL
- `next_selector` (str): CSS selector for "next page" button/link
- `max_pages` (int): Maximum number of pages to scrape (safety limit)

**Returns:**
- List of BeautifulSoup objects (one per page)

**Example:**
```python
pages = scraper.scrape_pagination(
    'https://example.com/page/1',
    'a.next-page',
    max_pages=5
)
print(f"Scraped {len(pages)} pages")
```

**Key Concepts:**
- Follows "next" links automatically
- Stops when no more pages or max_pages reached
- Respects rate limiting between pages
- Essential for scraping multi-page listings

---

#### `clean_text(text)`

**Purpose:** Clean and normalize extracted text by removing extra whitespace and special characters.

**Parameters:**
- `text` (str): Raw text string

**Returns:**
- Cleaned text string

**Example:**
```python
raw_text = "  Hello    World  \n\n  "
clean = scraper.clean_text(raw_text)
# Result: "Hello World"
```

**Key Concepts:**
- Removes extra whitespace (tabs, newlines, multiple spaces)
- Strips leading/trailing whitespace
- Can be extended to remove special characters

---

#### `save_to_csv(data, filename)`

**Purpose:** Save scraped data to a CSV file.

**Parameters:**
- `data` (list of dict): List of dictionaries with consistent keys
- `filename` (str): Output filename (e.g., 'output.csv')

**Example:**
```python
data = [
    {'title': 'Product 1', 'price': '$10'},
    {'title': 'Product 2', 'price': '$20'}
]
scraper.save_to_csv(data, 'products.csv')
```

**Key Concepts:**
- First dictionary's keys become CSV headers
- Handles Unicode characters properly
- Standard format for data analysis (Excel, pandas)

---

#### `save_to_json(data, filename)`

**Purpose:** Save scraped data to a JSON file.

**Parameters:**
- `data` (list of dict): List of dictionaries
- `filename` (str): Output filename (e.g., 'output.json')

**Example:**
```python
scraper.save_to_json(data, 'products.json')
```

**Key Concepts:**
- Human-readable format with indentation
- Preserves Unicode characters
- Better for nested/complex data structures

---

#### `get_images(soup, selector='img')`

**Purpose:** Extract all image URLs from a page.

**Parameters:**
- `soup` (BeautifulSoup): Parsed HTML object
- `selector` (str): CSS selector for images (default: 'img')

**Returns:**
- List of absolute image URLs

**Example:**
```python
images = scraper.get_images(soup)
for img_url in images:
    print(img_url)
```

**Key Concepts:**
- Handles both `src` and `data-src` attributes (lazy loading)
- Converts relative URLs to absolute
- Can be customized with CSS selectors

---

#### `close()`

**Purpose:** Close the HTTP session and release resources.

**Example:**
```python
scraper.close()
```

**Key Concepts:**
- Good practice to close sessions when done
- Releases network connections
- Use in `finally` blocks or context managers

---

## 🔥 Complete Usage Examples

### Example 1: Basic Scraping

```python
from web_scraper import WebScraper

# Initialize scraper
scraper = WebScraper('http://quotes.toscrape.com')

# Fetch and parse page
response = scraper.fetch_page('http://quotes.toscrape.com')
soup = scraper.parse_html(response.text)

# Extract data
quotes = scraper.extract_text(soup, '.quote .text', multiple=True)
authors = scraper.extract_text(soup, '.quote .author', multiple=True)

# Display results
for quote, author in zip(quotes, authors):
    print(f"{quote} - {author}")

scraper.close()
```

### Example 2: Scraping with Pagination

```python
scraper = WebScraper('https://example.com')

# Scrape first 5 pages
pages = scraper.scrape_pagination(
    start_url='https://example.com/page/1',
    next_selector='a.next',
    max_pages=5
)

# Process all pages
all_items = []
for page in pages:
    items = scraper.extract_text(page, '.item-title', multiple=True)
    all_items.extend(items)

print(f"Total items: {len(all_items)}")
scraper.close()
```

### Example 3: Extract and Export Data

```python
scraper = WebScraper('https://example.com')
response = scraper.fetch_page('https://example.com/products')
soup = scraper.parse_html(response.text)

# Extract structured data
products = []
for item in soup.select('.product'):
    product = {
        'name': scraper.extract_text(item, '.product-name'),
        'price': scraper.extract_text(item, '.price'),
        'rating': scraper.extract_text(item, '.rating'),
        'url': scraper.extract_attributes(item, 'a', 'href')
    }
    products.append(product)

# Save to files
scraper.save_to_csv(products, 'products.csv')
scraper.save_to_json(products, 'products.json')

scraper.close()
```

### Example 4: Follow Links

```python
scraper = WebScraper('https://example.com')
response = scraper.fetch_page('https://example.com')
soup = scraper.parse_html(response.text)

# Find all article links
article_links = scraper.find_links(soup, pattern=r'/article/')

# Visit each article
for link in article_links[:5]:  # First 5 articles
    article_response = scraper.fetch_page(link)
    article_soup = scraper.parse_html(article_response.text)
    
    title = scraper.extract_text(article_soup, 'h1')
    content = scraper.extract_text(article_soup, '.content')
    
    print(f"Title: {title}")
    print(f"Content: {content[:100]}...")

scraper.close()
```

## ⚠️ Important Legal and Ethical Considerations

### Before You Scrape:

1. **Check robots.txt**: Visit `https://website.com/robots.txt` to see scraping rules
2. **Read Terms of Service**: Some websites prohibit scraping in their ToS
3. **Respect Rate Limits**: Don't overwhelm servers (this script includes rate limiting)
4. **Don't scrape personal data**: Comply with GDPR, CCPA, and other privacy laws
5. **Use official APIs when available**: They're more reliable and legal
6. **Give attribution**: Credit the source of your data

### Best Practices:

- ✅ Identify your scraper with a proper User-Agent
- ✅ Implement delays between requests (1-3 seconds minimum)
- ✅ Use exponential backoff for retries
- ✅ Cache responses to avoid redundant requests
- ✅ Monitor server response times and adjust accordingly
- ✅ Scrape during off-peak hours for large jobs

## 🛠️ Customization

### Change User-Agent

```python
scraper = WebScraper('https://example.com')
scraper.headers['User-Agent'] = 'YourBot/1.0 (+https://yourwebsite.com)'
scraper.session.headers.update(scraper.headers)
```

### Adjust Rate Limiting

```python
# Wait 5-10 seconds between requests
scraper = WebScraper('https://example.com', delay=(5, 10))
```

### Add Custom Headers

```python
scraper.session.headers.update({
    'Accept-Language': 'en-US,en;q=0.9',
    'Referer': 'https://google.com'
})
```

## 🐛 Troubleshooting

### Problem: Getting blocked or receiving 403 errors

**Solution:** 
- Update your User-Agent to a more recent browser
- Increase delays between requests
- Use rotating proxies (not included in this script)
- Check if you need authentication

### Problem: Elements not found

**Solution:**
- Check if the site uses JavaScript rendering (requires Selenium)
- Verify CSS selectors using browser DevTools
- Check if content is loaded dynamically

### Problem: Encoding issues

**Solution:**
```python
response.encoding = 'utf-8'
soup = scraper.parse_html(response.text)
```

## 📈 Advanced Topics (Not Included)

For more advanced scraping, consider learning:
- **Selenium**: For JavaScript-heavy sites
- **Scrapy**: Full-featured scraping framework
- **Proxies**: For avoiding IP bans
- **CAPTCHA solving**: For protected sites (use services, not included here)
- **Headless browsers**: Playwright, Puppeteer

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- Practice site: [quotes.toscrape.com](http://quotes.toscrape.com)
- Built with [BeautifulSoup](https://www.crummy.com/software/BeautifulSoup/)
- HTTP library: [Requests](https://requests.readthedocs.io/)

## 📧 Contact

Tanmay - ktanmaykumar@gmail.com

Project Link: [https://github.com/TanmayKallakuri/web-scraping-fundamentals](https://github.com/TanmayKallakuri/web-scraping-fundamentals)

---

**⭐ If you found this helpful, please give it a star!**

## 📚 Additional Resources

- [BeautifulSoup Documentation](https://www.crummy.com/software/BeautifulSoup/bs4/doc/)
- [Requests Documentation](https://requests.readthedocs.io/)
- [CSS Selector Reference](https://www.w3schools.com/cssref/css_selectors.asp)
- [Web Scraping Best Practices](https://www.scrapehero.com/web-scraping-best-practices/)
