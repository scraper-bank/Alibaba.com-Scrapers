# Alibaba Product Data Scraper - Playwright (Python)

This powerful Python-based scraper allows you to extract comprehensive product information from Alibaba using the Playwright framework. Designed for reliability and scale, it features integrated ScrapeOps residential proxy support to navigate anti-bot protections and extract high-quality product specifications, pricing, and seller details efficiently.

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
- **Pricing & Availability**: Current Price (number), Pre-discount Price (number/null), Currency (string), and Stock Availability (string)
- **Media**: Product Images (array of objects with URLs and Alt text) and Videos (array)
- **Categorization**: Product Category (string) and Description (string)
- **Social Proof**: Aggregate Ratings (object including rating value and review count) and individual Reviews (array)
- **Technical Specs**: Detailed Specifications (array of objects), Serial Numbers (array), and Features (array)
- **Seller Information**: Seller details and manufacturer metadata (object)
- **Metadata**: Source URL (string)

## Quick Start

### Prerequisites

- Python 3.7 or higher
- pip package manager (for Python) or npm (for Node.js)

### Installation

1. Install required dependencies:

```bash
pip install playwright beautifulsoup4
```

2. Get your ScrapeOps API key from [https://scrapeops.io/app/register/ai-scraper](https://scrapeops.io/app/register/ai-scraper)

3. Update the API key in the scraper:

```python
API_KEY = "YOUR-API-KEY"
```

### Running the Scraper

1. Navigate to the scraper directory:

```bash
cd python/playwright/product_data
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
- `https://www.alibaba.com` (General domain navigation)
- `http://residential-proxy.scrapeops.io:8181` (Proxy-routed requests)

Example valid URL: `https://www.alibaba.com/product-detail/Wholesale-for-Second-hand-16-Pro_1601625879878.html?spm=a2700.galleryofferlist.normal_offer.d_title.6c9313a0FXnPT6&priceId=5432287dd1204469b6f05b1ec274af17`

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
| `aggregateRating` | object | Object containing ratingValue, reviewCount, bestRating, and worstRating |
| `availability` | string | Stock status (e.g., "in_stock") |
| `brand` | string | The manufacturer or brand name |
| `category` | string | Product taxonomy or category name |
| `currency` | string | Currency code (e.g., "USD") |
| `description` | string | Full product description text |
| `features` | array | List of key product features |
| `images` | array | Array of objects containing image URLs and alt text |
| `name` | string | Full title of the product |
| `preDiscountPrice` | null | Price before discounts (if available) |
| `price` | integer | Current numeric price value |
| `productId` | string | Unique Alibaba product identifier |
| `reviews` | array | Array of customer review objects |
| `seller` | object | Nested data regarding the supplier/manufacturer |
| `serialNumbers` | array | List of identification numbers if applicable |
| `specifications` | array | Key-value pairs of technical attributes |
| `url` | string | Direct link to the product page |
| `videos` | array | List of product video links |

### Field Descriptions

- **aggregateRating** (object): Contains nested data including `ratingValue` (e.g., 4.6) and `reviewCount`.
- **availability** (string): Standardized status, typically "in_stock".
- **brand** (string): Brand name, for example, "Apple".
- **category** (string): The specific niche, e.g., "Used Mobile Phones".
- **currency** (string): Three-letter ISO currency code.
- **description** (string): Detailed marketing and technical text content.
- **features** (array): Contains a list of highlighted product benefits.
- **images** (array): Contains a list of objects with `url` and `altText`.
- **name** (string): The primary heading/title of the product.
- **preDiscountPrice** (null): Often null unless a specific "original price" is detected in the metadata.
- **price** (integer): The numeric selling price.
- **productId** (string): Internal Alibaba ID, e.g., "1601625879878".
- **reviews** (array): List containing user feedback and individual ratings.
- **seller** (object): Details about the company selling the item.
- **serialNumbers** (array): Identification codes for specific units.
- **specifications** (array): Technical table data (Material, Size, Weight, etc.).
- **url** (string): The canonical URL of the scraped product.
- **videos** (array): Links to hosted product demonstrations.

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

This scraper uses **Playwright** for browser automation, which allows it to handle Alibaba's dynamic JavaScript-heavy interface. 

1. **Navigation**: The script launches a headless browser and uses `stealth_async` to minimize detection. It then navigates to the provided Alibaba product URL.
2. **Proxying**: All traffic is routed through the ScrapeOps Residential Proxy via the `PROXY_CONFIG` dictionary to bypass IP-based rate limiting.
3. **Extraction**: Once the page loads, the scraper uses Playwright selectors to locate product data. It is designed to look for structured data (like JSON-LD) or specific CSS selectors for the title, price, and specifications.
4. **Data Processing**: The `ScrapedData` dataclass ensures all extracted information follows a consistent schema.
5. **Persistence**: The `DataPipeline` class checks for duplicates using the `productId` and appends new results into a `.jsonl` file, ensuring data is saved even if the script is interrupted.

## Error Handling & Troubleshooting

If you encounter issues, check the following:
- **Timeouts**: Alibaba pages can be slow. Increase the `timeout` in Playwright navigation if pages fail to load.
- **Selectors**: If fields return `null`, Alibaba may have updated their layout. Inspect the page and update the CSS selectors in `extract_data`.
- **Proxy Errors**: Ensure your ScrapeOps API key is active and has remaining credits.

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
- [Selenium - Product Data](./python/selenium/product_data/README.md)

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

The scraper supports concurrent requests. See the scraper code for configuration options.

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
- **Framework Documentation**: See framework-specific documentation
- **Example Output**: See `example-data/product_data.json` for sample data structure
- **Scraper Code**: See `scraper/alibaba_scraper_product_data_v1.py` for implementation details

## License

This scraper is provided as-is for educational and commercial use. Please ensure compliance with Alibaba's Terms of Service and robots.txt when using this scraper.