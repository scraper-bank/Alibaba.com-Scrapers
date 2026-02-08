# Alibaba Product Data Scraper - Puppeteer (Node.js)

This high-performance Node.js scraper is designed to extract detailed product information from Alibaba. Using Puppeteer with the Stealth plugin and ScrapeOps proxy integration, it effectively navigates Alibaba's complex infrastructure to capture comprehensive product specifications, pricing, and seller details. It is ideal for market research, price monitoring, and competitive analysis.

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

- **Product Identity**: Name (string), Product ID (string), and Product URL (string)
- **Pricing & Availability**: Current Price (number), Currency (string), Pre-discount Price (null/number), and Availability status (string)
- **Ratings & Reviews**: Aggregate Rating (object with value, best, worst, and count), and detailed Reviews (array)
- **Media**: Product Images (array of objects with URLs and alt text) and Videos (null/array)
- **Seller Information**: Detailed Seller data (object containing company and contact info)
- **Product Details**: Brand (string), Category hierarchy (string), Features (array), Specifications (null/object), and Serial Numbers (array)

## Quick Start

### Prerequisites

- Node.js 14 or higher
- pip package manager (for Python) or npm (for Node.js)

### Installation

1. Install required dependencies:

```bash
npm install puppeteer cheerio
```

2. Get your ScrapeOps API key from [https://scrapeops.io/app/register/ai-scraper](https://scrapeops.io/app/register/ai-scraper)

3. Update the API key in the scraper:

```javascript
const API_KEY = "YOUR-API-KEY";
```

### Running the Scraper

1. Navigate to the scraper directory:

```bash
cd node/puppeteer/product_data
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

- `https://www.alibaba.com`
- `https://www.alibaba.com/product-detail/Wholesale-for-Second-hand-16-Pro_1601625879878.html?spm=a2700.galleryofferlist.normal_offer.d_title.6c9313a0FXnPT6&priceId=5432287dd1204469b6f05b1ec274af17`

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
| `features` | array | Array |
| `images` | array | Array of objects |
| `name` | string | String value |
| `preDiscountPrice` | null | null value |
| `price` | integer | Numeric value |
| `productId` | string | String value |
| `reviews` | array | Array of objects |
| `seller` | object | Object containing nested fields |
| `serialNumbers` | array | Array of objects |
| `specifications` | null | null value |
| `url` | string | String value |
| `videos` | null | null value |

### Field Descriptions

- **aggregateRating** (object): Contains nested data including `ratingValue` and `reviewCount`.
- **availability** (string): Current stock status (e.g., "in_stock").
- **brand** (string): The company or manufacturer name (e.g., Dongguan Shenzhan Electronic Technology Co., Ltd.).
- **category** (string): Full breadcrumb category path.
- **currency** (string): Three-letter currency code (e.g., USD).
- **description** (string): Full product description text content.
- **features** (array): List of key product features or selling points.
- **images** (array): List of image objects containing `url` and `alt_text`.
- **name** (string): The full title of the product.
- **preDiscountPrice** (null): Original price before discounts (if available).
- **price** (integer): The current listed price for the item.
- **productId** (string): Alibaba's unique internal identifier for the product.
- **reviews** (array): List of individual user reviews and ratings.
- **seller** (object): Comprehensive data about the supplier.
- **serialNumbers** (array): List of model or serial numbers associated with the product.
- **specifications** (null): Technical attribute-value pairs (if available).
- **url** (string): The direct canonical URL of the product page.
- **videos** (null): Links to product video demonstrations.

### Field Details
- **Images Array**: Each item contains a `url` (string) and `alt_text` (string).
- **Seller Object**: Contains nested information about the verified supplier status and company name.
- **Aggregate Rating**: Includes `bestRating` (usually 5) and `ratingValue` (decimal).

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

This scraper uses **Puppeteer** to launch a headless browser instance, which is essential for Alibaba as the site relies on JavaScript to render its content.
1. **Navigation**: The script uses `puppeteer-extra` with the `StealthPlugin` to hide automation signals and navigates to the target product URL.
2. **Proxying**: All traffic is routed through **ScrapeOps Residential Proxies** to avoid IP-based blocking.
3. **Extraction**: Once the page loads, the script retrieves the HTML and passes it to **Cheerio**. Cheerio is used for fast, jQuery-like parsing of the DOM to extract specific fields like price, brand, and specifications.
4. **Data Pipeline**: The extracted data is passed through a `DataPipeline` class which checks for duplicates before appending the result as a new line in a JSONL file.

## Error Handling & Troubleshooting

- **Timeout Errors**: Alibaba pages can be heavy. The script includes a 180-second timeout configuration.
- **Selector Changes**: If fields return `null`, Alibaba may have updated their DOM structure. Check the `extractData` function.
- **Proxy Issues**: If you receive 403 or 407 errors, ensure your ScrapeOps API key is active and has remaining credits.
- **Rate Limiting**: If you encounter blocks, decrease `maxConcurrency` in the `CONFIG` object.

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
- [Playwright - Product Data](./node/playwright/product_data/README.md)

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