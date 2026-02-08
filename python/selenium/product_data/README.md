# Alibaba Product Data Scraper - Selenium (Python)

This powerful Alibaba Product Data scraper allows you to extract comprehensive product information using the Selenium framework in Python. It is designed to navigate complex e-commerce layouts, handle dynamic content through browser automation, and integrate seamlessly with ScrapeOps for robust anti-bot bypass capabilities.

## Table of Contents

- [What This Scraper Extracts](#what-this-scraper-extracts)
- [Quick Start](#quick-start)
- [Supported URLs](#supported-urls)
- [Configuration](#configuration)
- [Output Schema](#output-schema)
- [Anti-Bot Protection](#anti-bot-protection)
- [How It Works](#how-it-works)
- [Error Handling & Troubleshooting](#error-handling--troubleshooting)
- [Alternative Implementations](#alternative-implementations)

## What This Scraper Extracts

- **Product Identity**: Name (string), Product ID (string), and Brand (string)
- **Pricing**: Current Price (number), Pre-discount Price (number/null), and Currency (string)
- **Availability**: Stock status (string)
- **Categorization**: Full category breadcrumbs (string)
- **Media**: Image gallery URLs and alt text (array of objects), Video links (array)
- **Ratings**: Aggregate rating value (number), Review count (number), and Best/Worst ratings (object)
- **Specifications**: Technical details and product attributes (array of objects)
- **Seller Info**: Detailed supplier/manufacturer information (object)
- **Description**: Full product description text (string)
- **Additional Data**: Features (array), Serial numbers (array), and individual Reviews (array)

## Quick Start

### Prerequisites

- Python 3.7 or higher
- pip package manager (for Python) or npm (for Node.js)

### Installation

1. Install required dependencies:

```bash
pip install selenium beautifulsoup4
```

2. Get your ScrapeOps API key from [https://scrapeops.io/app/register/ai-scraper](https://scrapeops.io/app/register/ai-scraper)

3. Update the API key in the scraper:

```python
API_KEY = "YOUR-API-KEY"
```

### Running the Scraper

1. Navigate to the scraper directory:

```bash
cd python/selenium/product_data
```

2. Edit the URLs in `scraper/alibaba_scraper_product_data_v1.py`:

```python
# In alibaba_scraper_product_data_v1.py
url = "https://www.alibaba.com/product-detail/Wholesale-for-Second-hand-16-Pro_1601625879878.html"
```

3. Run the scraper:

```bash
python alibaba_scraper_product_data_v1.py
```

The scraper will generate a timestamped JSONL file (e.g., `Alibaba_com_product_data_page_scraper_data_20260114_120000.jsonl`) containing all extracted data.

### Example Output

See `example-data/product_data.json` for a sample of the extracted data structure.

## Supported URLs

The scraper supports the following URL patterns:

- `https://www.alibaba.com/product-detail/...`
- `https://www.alibaba.com/product-detail/Wholesale-for-Second-hand-16-Pro_1601625879878.html?spm=a2700.galleryofferlist.normal_offer.d_title.6c9313a0FXnPT6&priceId=5432287dd1204469b6f05b1ec274af17`
- General Alibaba product landing pages containing structured product schema.

## Configuration

### Scraper Parameters

The scraper supports several configuration options. See the scraper code for available parameters.

### ScrapeOps Configuration

The scraper can use ScrapeOps for anti-bot protection and request optimization:

```python
# ScrapeOps proxy configuration
proxy_url = f"https://proxy.scrapeops.io/v1/?api_key={API_KEY}"
```

**ScrapeOps Features:**
- Proxy rotation (may help reduce IP blocking)
- Request header optimization (can help reduce detection)
- Rate limiting management
- Note: CAPTCHA challenges may occur depending on site behavior and cannot be guaranteed to be resolved automatically

## Output Schema

The scraper outputs data in JSONL format (one JSON object per line). Each object contains:

| Field | Type | Description |
| :--- | :--- | :--- |
| `aggregateRating` | object | Object containing nested fields |
| `availability` | string | String value |
| `brand` | string | String value |
| `category` | string | String value |
| `currency` | string | String value |
| `description` | string | String value |
| `features` | array | Array |
| `images` | array | Array of objects |
| `name` | string | String value |
| `preDiscountPrice` | null | null value |
| `price` | integer | Numeric value |
| `productId` | string | String value |
| `reviews` | array | Array |
| `seller` | object | Object containing nested fields |
| `serialNumbers` | array | Array of objects |
| `specifications` | array | Array of objects |
| `url` | string | String value |
| `videos` | array | Array |

### Field Descriptions

- **aggregateRating** (object): Contains nested data such as `ratingValue` and `reviewCount`.
- **availability** (string): Current stock status (e.g., "in_stock").
- **brand** (string): The registered brand name or manufacturer name.
- **category** (string): Hierarchical category path separated by breadcrumbs.
- **currency** (string): The ISO currency code (e.g., "USD").
- **description** (string): Full text description of the product.
- **features** (array): List of key product highlights or features.
- **images** (array): List of image objects containing `url` and `alt_text`.
- **name** (string): The full title of the product.
- **preDiscountPrice** (null): Original price before discounts (if available).
- **price** (integer): The current listed price of the product.
- **productId** (string): Unique identifier for the Alibaba product.
- **reviews** (array): List of customer review objects.
- **seller** (object): Details about the supplier, including name and location.
- **serialNumbers** (array): List of specific model or serial identifiers.
- **specifications** (array): Key-value pairs of technical specifications.
- **url** (string): The canonical URL of the product page.
- **videos** (array): List of product video URLs and metadata.

### Field Details
- **Images/Videos**: These are arrays of objects. Each object typically includes a `url` string and descriptive `alt_text`.
- **Seller Object**: Contains nested fields like company name, years in business, and verification status.

## Anti-Bot Protection

This scraper can integrate with ScrapeOps to help handle Alibaba's anti-bot measures:

### Why ScrapeOps?

Alibaba may employ various anti-scraping measures including:
- Rate limiting and IP blocking
- Browser fingerprinting
- CAPTCHA challenges (may occur depending on site behavior)
- JavaScript rendering requirements
- Request pattern analysis

### ScrapeOps Integration

The scraper can use ScrapeOps proxy service which may provide:

1. **Proxy Rotation**: May help distribute requests across multiple IP addresses
2. **Request Optimization**: May optimize headers and request patterns to reduce detection
3. **Retry Logic**: Built-in retry mechanism with exponential backoff

**Note**: Anti-bot measures vary by site and may change over time. CAPTCHA challenges may occur and cannot be guaranteed to be resolved automatically. Using proxies and browser automation can help reduce blocking, but effectiveness depends on the target site's specific anti-bot measures.

### Getting Started with ScrapeOps

1. Sign up for a free account at [https://scrapeops.io/app/register/ai-scraper](https://scrapeops.io/app/register/ai-scraper)
2. Get your API key from the dashboard
3. Replace `YOUR-API-KEY` in the scraper code
4. The scraper can use ScrapeOps for requests (if configured)

**Free Tier**: ScrapeOps offers a generous free tier perfect for testing and small-scale scraping.

## How It Works

This scraper uses **Selenium** and **undetected_chromedriver** to mimic real user behavior. 

1. **Initialization**: It sets up a WebDriver instance with `selenium-wire` to allow proxy injection (ScrapeOps Residential Proxies).
2. **Navigation**: The scraper visits the Alibaba product URL and waits for specific elements (like the product title or price) to load using `WebDriverWait`.
3. **Extraction**: It employs a combination of Selenium's `find_element` methods and `BeautifulSoup` for high-speed HTML parsing. It specifically targets JSON-LD schema tags often found on product pages to extract structured data.
4. **Data Processing**: Extracted data is mapped to a `ScrapedData` dataclass, ensuring type safety and consistent structure.
5. **Persistence**: The `DataPipeline` class handles deduplication (using `productId`) and writes the results line-by-line to a JSONL file to minimize memory overhead.

## Error Handling & Troubleshooting

### Common Issues
- **TimeoutException**: Occurs if the page takes too long to load or if a proxy is slow. Increase the `WebDriverWait` timeout in the code.
- **NoSuchElementException**: Alibaba frequently updates its UI. If this occurs, the CSS selectors or XPaths in the scraper may need updating.
- **Proxy Authentication Errors**: Ensure your ScrapeOps API key is correct and you have remaining credits.

### Debugging

Enable detailed logging:

```python
# Enable debug logging
import logging
logging.basicConfig(level=logging.DEBUG)
```

This will show:
- Request URLs and responses
- Extraction steps
- Parsing errors
- Retry attempts

### Retry Logic

The scraper includes retry logic with configurable retry attempts and exponential backoff.

## Alternative Implementations

This repository provides multiple implementations for scraping Alibaba Product Data pages:

### Python Implementations

- [BeautifulSoup - Product Data](./python/BeautifulSoup/product_data/README.md)
- [Playwright - Product Data](./python/playwright/product_data/README.md)

### Node.js Implementations

- [Cheerio - Product Data](./node/cheerio-axios/product_data/README.md)
- [Playwright - Product Data](./node/playwright/product_data/README.md)
- [Puppeteer - Product Data](./node/puppeteer/product_data/README.md)

### Choosing the Right Implementation

**Use BeautifulSoup/Cheerio** when:
- You need fast, lightweight scraping
- JavaScript rendering is not required
- You want minimal dependencies
- You're scraping simple HTML pages

**Use Playwright** when:
- You need modern browser automation with excellent API
- You want built-in waiting and auto-waiting features
- You need cross-browser support (Chromium, Firefox, WebKit)
- You want reliable network interception

**Use Puppeteer** when:
- You only need Chromium/Chrome support
- You want a mature, stable API
- You need Chrome DevTools Protocol features
- You prefer a smaller dependency footprint

**Use Selenium** when:
- You need maximum browser compatibility
- You're working with legacy systems
- You need WebDriver standard compliance
- You want the most widely-used framework


## Performance Considerations

### Concurrency

The scraper supports concurrent requests using `ThreadPoolExecutor`. See the `thread_local` configuration in the code.

**Recommendations:**
- Start with minimal concurrency for testing
- Gradually increase based on your ScrapeOps plan limits
- Monitor for rate limiting or blocking

### Output Format

Data is saved in JSONL format (one JSON object per line):
- Efficient for large datasets
- Easy to process line-by-line
- Can be imported into databases or data processing tools
- Each line is a complete, valid JSON object

### Memory Usage

The scraper processes data incrementally:
- Products are written to file immediately after extraction
- No need to load entire dataset into memory
- Suitable for scraping large pages

## Best Practices

1. **Respect Rate Limits**: Use appropriate delays and concurrency settings
2. **Monitor ScrapeOps Usage**: Track your API usage in the ScrapeOps dashboard
3. **Handle Errors Gracefully**: Implement proper error handling and logging
4. **Validate URLs**: Ensure URLs are valid Alibaba pages before scraping
5. **Update Selectors**: Alibaba may change HTML structure; update selectors as needed
6. **Test Regularly**: Test scrapers regularly to catch breaking changes early

## Support & Resources

- **ScrapeOps Documentation**: [https://scrapeops.io/docs/intro/](https://scrapeops.io/docs/intro/)
- **Framework Documentation**: See Selenium and BeautifulSoup4 documentation
- **Example Output**: See `example-data/product_data.json` for sample data structure
- **Scraper Code**: See `scraper/alibaba_scraper_product_data_v1.py` for implementation details

## License

This scraper is provided as-is for educational and commercial use. Please ensure compliance with Alibaba's Terms of Service and robots.txt when using this scraper.