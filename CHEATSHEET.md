# Web Scraping Cheat Sheet

Quick reference for common web scraping tasks using this toolkit.

## 🚀 Quick Setup

```python
from web_scraper import WebScraper

# Initialize
scraper = WebScraper('https://example.com', delay=(1, 3))

# Always close when done
scraper.close()
```

## 📥 Fetching Pages

```python
# Basic fetch
response = scraper.fetch_page('https://example.com/page')

# With retries (default: 3)
response = scraper.fetch_page(url, retries=5)

# Check if successful
if response:
    html = response.text
```

## 🔍 Parsing HTML

```python
# Parse HTML
soup = scraper.parse_html(response.text)

# Or directly from string
soup = scraper.parse_html('<html>...</html>')
```

## 📝 Extracting Text

```python
# Single element
title = scraper.extract_text(soup, 'h1.title')

# Multiple elements
paragraphs = scraper.extract_text(soup, 'p', multiple=True)

# With different selectors
price = scraper.extract_text(soup, '.price')
name = scraper.extract_text(soup, '#product-name')
text = scraper.extract_text(soup, 'div > span.text')
```

## 🔗 Extracting Attributes

```python
# Get href from links
link = scraper.extract_attributes(soup, 'a', 'href')
all_links = scraper.extract_attributes(soup, 'a', 'href', multiple=True)

# Get image sources
image = scraper.extract_attributes(soup, 'img', 'src')

# Get data attributes
data_id = scraper.extract_attributes(soup, 'div', 'data-id')
```

## 🌐 Finding Links

```python
# All links on page
all_links = scraper.find_links(soup)

# Filter by pattern (regex)
product_links = scraper.find_links(soup, pattern=r'/products/')
article_links = scraper.find_links(soup, pattern=r'/article/\d+')
```

## 📊 Extracting Tables

```python
# Get all tables
tables = scraper.extract_tables(soup)

# Access table data
first_table = tables[0]
headers = first_table[0]  # First row
data_rows = first_table[1:]  # Rest of rows

# Iterate through table
for row in first_table:
    for cell in row:
        print(cell)
```

## 🖼️ Getting Images

```python
# All images
images = scraper.get_images(soup)

# Images with specific selector
thumbnails = scraper.get_images(soup, '.thumbnail img')
```

## 📄 Pagination

```python
# Scrape multiple pages
pages = scraper.scrape_pagination(
    start_url='https://example.com/page/1',
    next_selector='a.next-page',
    max_pages=10
)

# Process each page
for page in pages:
    items = scraper.extract_text(page, '.item', multiple=True)
```

## 🧹 Cleaning Text

```python
# Clean extracted text
clean = scraper.clean_text("  messy    text  \n\n")
# Result: "messy text"
```

## 💾 Saving Data

```python
# Prepare data as list of dictionaries
data = [
    {'title': 'Item 1', 'price': '$10'},
    {'title': 'Item 2', 'price': '$20'}
]

# Save to CSV
scraper.save_to_csv(data, 'output.csv')

# Save to JSON
scraper.save_to_json(data, 'output.json')
```

## 🎯 CSS Selector Examples

```python
# By class
soup.select('.classname')
soup.select('div.classname')

# By ID
soup.select('#id-name')

# By attribute
soup.select('[data-id]')
soup.select('[href*="example"]')  # Contains

# Descendant (space)
soup.select('div span')  # Any span inside div

# Direct child (>)
soup.select('div > span')  # Only direct children

# Multiple selectors
soup.select('div.class1.class2')

# Nth child
soup.select('li:nth-child(1)')  # First li
soup.select('li:nth-child(odd)')  # Odd items

# Combining
soup.select('div.product > h2.title')
```

## 🔧 Common Patterns

### Pattern 1: Scrape Single Page

```python
scraper = WebScraper('https://example.com')
response = scraper.fetch_page('https://example.com/page')

if response:
    soup = scraper.parse_html(response.text)
    data = scraper.extract_text(soup, '.data', multiple=True)
    print(data)

scraper.close()
```

### Pattern 2: Scrape & Export

```python
scraper = WebScraper('https://example.com')
response = scraper.fetch_page('https://example.com')

if response:
    soup = scraper.parse_html(response.text)
    
    items = []
    for elem in soup.select('.item'):
        items.append({
            'title': scraper.extract_text(elem, '.title'),
            'price': scraper.extract_text(elem, '.price')
        })
    
    scraper.save_to_csv(items, 'items.csv')

scraper.close()
```

### Pattern 3: Multi-Page Scraping

```python
scraper = WebScraper('https://example.com')

all_data = []
pages = scraper.scrape_pagination(
    'https://example.com/page/1',
    'a.next',
    max_pages=5
)

for page in pages:
    items = scraper.extract_text(page, '.item', multiple=True)
    all_data.extend(items)

scraper.save_to_json({'items': all_data}, 'all_items.json')
scraper.close()
```

### Pattern 4: Follow Links

```python
scraper = WebScraper('https://example.com')
response = scraper.fetch_page('https://example.com')

if response:
    soup = scraper.parse_html(response.text)
    links = scraper.find_links(soup, pattern=r'/article/')
    
    articles = []
    for link in links[:5]:  # First 5
        article_response = scraper.fetch_page(link)
        if article_response:
            article_soup = scraper.parse_html(article_response.text)
            articles.append({
                'url': link,
                'title': scraper.extract_text(article_soup, 'h1')
            })
    
    scraper.save_to_json(articles, 'articles.json')

scraper.close()
```

### Pattern 5: With Error Handling

```python
scraper = WebScraper('https://example.com')
urls = ['url1', 'url2', 'url3']

data = []
for url in urls:
    try:
        response = scraper.fetch_page(url)
        if response:
            soup = scraper.parse_html(response.text)
            item = scraper.extract_text(soup, '.item')
            if item:
                data.append({'url': url, 'item': item})
    except Exception as e:
        print(f"Error on {url}: {e}")
        continue

scraper.save_to_csv(data, 'results.csv')
scraper.close()
```

## ⚙️ Configuration

```python
# Custom delay (seconds)
scraper = WebScraper(url, delay=(2, 5))

# Custom headers
scraper.headers['User-Agent'] = 'MyBot/1.0'
scraper.headers['Accept-Language'] = 'en-US'
scraper.session.headers.update(scraper.headers)

# Custom timeout
response = scraper.session.get(url, timeout=15)

# Ignore SSL verification (use carefully!)
response = scraper.session.get(url, verify=False)
```

## 🐛 Debugging

```python
# Check response status
if response:
    print(f"Status: {response.status_code}")
    print(f"Headers: {response.headers}")

# Print HTML (first 500 chars)
print(response.text[:500])

# Check if element exists
element = soup.select_one('.missing')
if element:
    print("Found!")
else:
    print("Not found")

# Count elements
count = len(soup.select('.item'))
print(f"Found {count} items")

# Pretty print HTML
print(soup.prettify()[:500])
```

## 📏 Best Practices

```python
# ✅ DO: Use rate limiting
scraper = WebScraper(url, delay=(1, 3))

# ✅ DO: Handle errors
try:
    response = scraper.fetch_page(url)
except Exception as e:
    print(f"Error: {e}")

# ✅ DO: Close session
scraper.close()

# ✅ DO: Validate data
if data and len(data) > 0:
    scraper.save_to_csv(data, 'output.csv')

# ❌ DON'T: Hammer servers
# scraper = WebScraper(url, delay=(0, 0))  # Too fast!

# ❌ DON'T: Ignore errors
# response = scraper.fetch_page(url)
# soup = scraper.parse_html(response.text)  # What if response is None?
```

## 🚨 Common Issues & Solutions

**Issue:** Getting 403 Forbidden
```python
# Solution: Update user agent
scraper.headers['User-Agent'] = 'Mozilla/5.0 ...'
```

**Issue:** Elements not found
```python
# Solution: Check selector
elements = soup.select('.item')
print(f"Found {len(elements)} elements")
# Or inspect HTML
print(soup.prettify()[:1000])
```

**Issue:** Encoding problems
```python
# Solution: Set encoding
response.encoding = 'utf-8'
soup = scraper.parse_html(response.text)
```

**Issue:** Too slow
```python
# Solution: Reduce delay or use concurrent scraping
scraper = WebScraper(url, delay=(0.5, 1))
```

## 📞 Need Help?

- Check README.md for detailed documentation
- Run demo.py for working examples
- See advanced_examples.py for complex scenarios
- Read PROJECT_OVERVIEW.md for concepts

---

**Happy Scraping! 🎉**
