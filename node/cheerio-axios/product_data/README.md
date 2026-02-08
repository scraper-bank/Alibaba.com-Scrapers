# Alibaba Product Data Scraper - Cheerio (Node.js)

This Node.js scraper is designed to extract comprehensive product information from Alibaba product pages. Utilizing the power of Axios for HTTP requests and Cheerio for high-speed HTML parsing, it efficiently captures details such as pricing, specifications, seller information, and product media. The scraper is optimized for performance and includes built-in integration with ScrapeOps for enhanced reliability against anti-bot measures.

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

- **Product Identity**: Product Name (string), Product ID (string), and Brand (string)
- **Pricing & Availability**: Current Price (number), Currency (string), and Availability status (string)
- **Media**: Product Images (array of objects with URLs and Alt Text) and Videos (array)
- **Product Details**: Description (string), Category (string), and Features (array of strings)
- **Technical Data**: Specifications (array of objects) and Serial Numbers (array)
- **Ratings**: Aggregate Rating (object including rating value and review count)
- **Seller Information**: Seller details (object) including company name and profile links

## Quick Start

### Prerequisites

- Node.js 14 or higher
- pip package manager (for Python) or npm (for Node.js)

### Installation

1. Install required dependencies:

```bash
npm install cheerio axios
```

2. Get your ScrapeOps API key from [https://scrapeops.io/app/register/ai-scraper](https://scrapeops.io/app/register/ai-scraper)

3. Update the API key in the scraper:

```javascript
const API_KEY = "YOUR-API-KEY";
```

### Running the Scraper

1. Navigate to the scraper directory:

```bash
cd node/cheerio-axios/product_data
```

2. Edit the URLs in `scraper/alibaba_scraper_product_data_v1.js`:

```javascript
// In alibaba_scraper_product_data_v1.js
const url = "https://www.alibaba.com/product-detail/Wholesale-for-Second-hand-16-Pro_1601625879878.html";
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
- `https://www.alibaba.com/product-detail/Wholesale-for-Second-hand-16-Pro_1601625879878.html?spm=a2700.galleryofferlist.normal_offer.d_title.6c9313a0FXnPT6&priceId=5432287dd1204469b6f05b1ec274af17`
- General Alibaba product detail pages containing structured product schema or metadata.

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
| `aggregateRating` | object | Object containing nested fields |
| `availability` | string | String value |
| `brand` | string | String value |
| `category` | string | String value |
| `currency` | string | String value |
| `description` | string | String value |
| `features` | array | Array of strings |
| `images` | array | Array of objects |
| `name` | string | String value |
| `preDiscountPrice` | null | null value |
| `price` | integer | Numeric value |
| `productId` | string | String value |
| `reviews` | null | null value |
| `seller` | object | Object containing nested fields |
| `serialNumbers` | array | Array of objects |
| `specifications` | array | Array of objects |
| `url` | string | String value |
| `videos` | array | Array of objects |

### Field Descriptions

- **aggregateRating** (object): Contains nested data such as `ratingValue` and `reviewCount`.
- **availability** (string): Current stock status (e.g., "in_stock").
- **brand** (string): The brand name of the product (e.g., "Apple IPhone").
- **category** (string): The breadcrumb or category path the product belongs to.
- **currency** (string): The ISO currency code (e.g., "USD").
- **description** (string): Full text description provided by the supplier.
- **features** (array): Contains a list of key highlights or selling points.
- **images** (array): Contains a list of objects with `url` and `altText`.
- **name** (string): The full product title.
- **preDiscountPrice** (null): The original price before discounts (if available).
- **price** (integer): The numeric price value.
- **productId** (string): Unique identifier for the product on Alibaba.
- **reviews** (null): Placeholder for detailed review objects.
- **seller** (object): Contains nested data about the supplier (name, link, etc.).
- **serialNumbers** (array): List of model or serial identifiers.
- **specifications** (array): List of technical attribute pairs (e.g., "Battery Health: Excellent").
- **url** (string): The canonical URL of the scraped product page.
- **videos** (array): List of product video objects including source URLs.

### Field Details
- **aggregateRating**: Includes `bestRating` (5), `worstRating` (1), and the current `ratingValue`.
- **specifications**: Structured as an array of objects representing the "Product Details" table on the page.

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

This scraper uses a static extraction approach optimized for speed:
1. **Request Initiation**: It uses `axios` to fetch the raw HTML content of the product page. To bypass basic blocks, it routes requests through the ScrapeOps Proxy API.
2. **HTML Parsing**: Once the HTML is retrieved, `cheerio` loads the document into a virtual DOM, allowing for jQuery-like selection of elements.
3. **Data Extraction**: The scraper specifically targets metadata (LD+JSON) and specific CSS selectors to pull structured data like price, brand, and specifications.
4. **Data Cleaning**: A set of utility functions (`stripHTML`, `detectCurrency`, `makeAbsoluteURL`) cleans the raw strings into usable data types.
5. **Pipeline Processing**: Extracted items are passed through a `DataPipeline` class which handles deduplication and streams the results into a `.jsonl` file to maintain a low memory footprint.

## Error Handling & Troubleshooting

- **403 Forbidden / 429 Too Many Requests**: This usually indicates IP blocking. Ensure your ScrapeOps API key is valid and check if you need to enable "Residential Proxies" in your ScrapeOps dashboard.
- **Selector Mismatch**: If Alibaba updates its UI, the scraper might return empty fields. Check the `utils` and extraction logic in the script to update selectors.
- **Empty JSON Output**: Ensure the URL being passed is a direct product detail page and not a search or category page.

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
- **Scraper Code**: See `scraper/alibaba_scraper_product_data_v1.js` for implementation details

## License

This scraper is provided as-is for educational and commercial use. Please ensure compliance with Alibaba's Terms of Service and robots.txt when using this scraper.