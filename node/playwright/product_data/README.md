# Alibaba Product Data Scraper - Playwright (Node.js)

This high-performance Node.js scraper is designed to extract comprehensive product information from Alibaba. Leveraging the Playwright framework and ScrapeOps proxy integration, it efficiently bypasses anti-bot measures to collect structured data including pricing, specifications, and seller details.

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

- **Product Identity**: Name (string), Product ID (string), and Category (string)
- **Pricing & Availability**: Current Price (number), Currency (string), and Availability status (string)
- **Visual Content**: Images (array of objects with URLs and alt text) and Videos (array)
- **Product Details**: Full Description (string), Features list (array), and Specifications (array of objects)
- **Ratings & Reviews**: Aggregate Rating (object with value and count) and detailed Reviews (array)
- **Seller Information**: Brand name (string) and detailed Seller metadata (object)
- **Logistics**: Serial Numbers (array) and source URL (string)

## Quick Start

### Prerequisites

- Node.js 14 or higher
- pip package manager (for Python) or npm (for Node.js)

### Installation

1. Install required dependencies:

```bash
npm install playwright cheerio
```

2. Get your ScrapeOps API key from [https://scrapeops.io/app/register/ai-scraper](https://scrapeops.io/app/register/ai-scraper)

3. Update the API key in the scraper:

```javascript
const API_KEY = "YOUR-API-KEY";
```

### Running the Scraper

1. Navigate to the scraper directory:

```bash
cd node/playwright/product_data
```

2. Edit the URLs in `scraper/alibaba_scraper_product_data_v1.js`:

```javascript
// In alibaba_scraper_product_data_v1.js
const url = "https://example.com/product";
```

3. Run the scraper:

```bash
node alibaba_scraper_product_data_v1.js
```

The scraper will generate a timestamped JSONL file (e.g., `Alibaba_com_product_data_page_scraper_data_20260114_120000.jsonl`) containing all extracted data.

### Example Output

See `example-data/product_data.json` for a sample of the extracted data structure.

## Supported URLs

The scraper supports the following URL patterns:

- `https://www.alibaba.com/product-detail/...`
- `https://www.alibaba.com` (General domain support)
- Example: `https://www.alibaba.com/product-detail/Wholesale-for-Second-hand-16-Pro_1601625879878.html?spm=a2700.galleryofferlist.normal_offer.d_title.6c9313a0FXnPT6&priceId=5432287dd1204469b6f05b1ec274af17`

## Configuration

### Scraper Parameters

The scraper supports several configuration options. See the scraper code for available parameters.

### ScrapeOps Configuration

The scraper can use ScrapeOps for anti-bot protection and request optimization:

```javascript
// ScrapeOps proxy configuration
const proxyUrl = `https://proxy.scrapeops.io/v1/?api_key=${API_KEY}`;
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
| `brand` | string | The manufacturer or supplier name |
| `category` | string | Product breadcrumb or category classification |
| `currency` | string | Three-letter currency code (e.g., "USD") |
| `description` | string | Full text description of the product |
| `features` | array | Array of strings highlighting key product selling points |
| `images` | array | Array of objects containing `url` and `alt_text` |
| `name` | string | Full product title |
| `preDiscountPrice` | null | Price before discounts (if available) |
| `price` | integer | Numeric value of the current price |
| `productId` | string | Unique Alibaba product identifier |
| `reviews` | array | Array of objects containing customer feedback |
| `seller` | object | Detailed supplier metadata and contact info |
| `serialNumbers` | array | Array of objects for specific SKU identifiers |
| `specifications` | array | Array of objects with technical attribute pairs |
| `url` | string | The source URL of the product page |
| `videos` | array | List of product video resources |

### Field Descriptions

- **aggregateRating** (object): Contains nested data including the average score and total count.
- **availability** (string): Current stock status, usually "in_stock".
- **brand** (string): The name of the company selling the product, e.g., Dongguan Shenzhan Electronic Technology Co., Ltd.
- **category** (string): The specific niche the product belongs to, e.g., Used Mobile Phones.
- **currency** (string): The currency used for the pricing data.
- **description** (string): Comprehensive product details and marketing text.
- **features** (array): List of spotlights and supplier highlights.
- **images** (array): List of high-resolution product image URLs.
- **name** (string): The primary heading of the product page.
- **preDiscountPrice** (null): Included for schema consistency; holds the original price if a sale is active.
- **price** (integer): The current listed price for the item.
- **productId** (string): The unique numerical ID assigned by Alibaba.
- **reviews** (array): User-submitted reviews and ratings.
- **seller** (object): Deep nested data regarding the supplier's credentials.
- **serialNumbers** (array): List of model-specific identification numbers.
- **specifications** (array): Technical table data converted into key-value pairs.
- **url** (string): The canonical URL of the scraped page.
- **videos** (array): Multimedia content links for the product.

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

This scraper uses **Playwright** with the `playwright-extra` stealth plugin to launch a headless browser instance that mimics real user behavior. It navigates to the specified Alibaba product URL, utilizing **ScrapeOps Residential Proxies** to mask the scraper's identity and bypass IP-based blocks. Once the page is loaded and JavaScript is executed, the raw HTML is passed to **Cheerio** for efficient server-side parsing. The extraction logic uses CSS selectors and regex to target specific data points like price, specifications, and seller info. Finally, the data is passed through a `DataPipeline` class which handles de-duplication and saves the results into a JSONL file.

## Error Handling & Troubleshooting

- **Proxy Failures**: Ensure your ScrapeOps API key is valid and you have remaining credits.
- **Selector Breaks**: Alibaba frequently updates its DOM structure. If fields return `null`, inspect the page and update the `extractData` function selectors.
- **Timeouts**: The scraper has a default timeout of 180 seconds. For slow connections, increase the `CONFIG.timeout` value.
- **Rate Limiting**: If you encounter 429 errors, reduce `maxConcurrency` or increase the delay between requests.

### Debugging

Enable detailed logging:

```javascript
// Enable debug logging
console.log('Debug mode enabled');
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
- [Selenium - Product Data](./python/selenium/product_data/README.md)

### Node.js Implementations

- [Cheerio - Product Data](./node/cheerio-axios/product_data/README.md)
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
- **Scraper Code**: See `scraper/alibaba_scraper_product_data_v1.js` for implementation details

## License

This scraper is provided as-is for educational and commercial use. Please ensure compliance with Alibaba's Terms of Service and robots.txt when using this scraper.