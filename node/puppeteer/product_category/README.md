# Alibaba Product Category Scraper - Puppeteer (Node.js)

This industrial-grade Node.js scraper allows you to efficiently extract comprehensive product listing data from Alibaba category pages. Utilizing Puppeteer with Stealth plugins and ScrapeOps proxy integration, it captures product details, pricing, and category metadata while navigating complex anti-bot systems.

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

- **Category Metadata**: Category Name (string), Category ID (string), Category URL (string), and Banner Image (string).
- **Product Details**: Product Name (string), Product ID (string), and Product URL (string).
- **Pricing & Availability**: Current Price (number), Pre-discount Price (number/null), Currency (string), and Availability status (string).
- **Visuals & Branding**: Product Image URL (string), Brand Name (string/null).
- **Social Proof**: Rating (number/null) and Review Count (number/null).
- **Navigation**: Applied Filters (array), Breadcrumbs (array/null), and Pagination details (object).
- **Hierarchy**: Subcategories (array of objects).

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
cd node/puppeteer/product_category
```

2. Edit the URLs in `scraper/alibaba_scraper_product_category_v1.js`:

```javascript
// In alibaba_scraper_product_category_v1.js
const url = "https://www.alibaba.com/Electronic-Components_p44";
```

3. Run the scraper:

```bash
node alibaba_scraper_product_category_v1.js
```

The scraper will generate a timestamped JSONL file (e.g., `Alibaba_com_product_category_page_scraper_data_20260114_120000.jsonl`) containing all extracted data.

### Example Output

See `example-data/product_category.json` for a sample of the extracted data structure.

## Supported URLs

The scraper supports the following URL patterns:

- `https://www.alibaba.com`
- `https://www.alibaba.com/Electronic-Components_p44`
- `https://www.alibaba.com/[Category-Name]_p[ID]`

Example URL: `https://www.alibaba.com`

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
| `appliedFilters` | array | Array of filters currently applied to the results |
| `bannerImage` | string | URL of the category header banner |
| `breadcrumbs` | null | Navigation path (null if not present) |
| `categoryId` | string | Unique Alibaba identifier for the category |
| `categoryName` | string | Human-readable name of the category |
| `categoryUrl` | string | The full URL of the category page |
| `description` | string | Category description or marketing text |
| `pagination` | object | Object containing nested fields like totalPages and currentPage |
| `products` | array | Array of objects representing individual product listings |
| `subcategories` | array | Array of objects representing related sub-categories |

### Field Descriptions

- **appliedFilters** (array): Contains a list of items currently filtering the view.
- **bannerImage** (string): Example: https://gw.alicdn.com/tfs/TB1v02kzoT1gK0jSZFrXXcNCXXa-200-200.png
- **breadcrumbs** (null): Currently returns null in this implementation; see field details for future mapping.
- **categoryId** (string): The numerical ID assigned by Alibaba (e.g., "44").
- **categoryName** (string): Example: "Consumer electronics".
- **categoryUrl** (string): Direct link to the category page.
- **description** (string): General catchphrase or category description.
- **pagination** (object): Contains nested data including `totalResults` and `nextPageUrl`.
- **products** (array): Contains a list of object items including `price`, `name`, and `productId`.
- **subcategories** (array): Contains a list of object items found in the category sidebar or header.

### Field Details
The `products` array contains nested objects with the following keys: `productId`, `name`, `price`, `currency`, `url`, `image`, `availability`, `isPrime`, and `isSponsored`.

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

The scraper uses **Puppeteer** with the **Stealth Plugin** to launch a headless browser instance that mimics human behavior. It navigates to the specified Alibaba category URL through the **ScrapeOps Residential Proxy** gateway to mask the scraper's origin. Once the page is loaded, the script passes the HTML content to **Cheerio** for efficient server-side parsing. The extraction logic identifies product containers, parses individual fields like price and product IDs, and handles URL normalization (converting relative links to absolute). Finally, the `DataPipeline` class manages the results, deduplicating items before appending them to a JSONL file.

## Error Handling & Troubleshooting

- **Timeout Errors**: Alibaba pages can be heavy. If the scraper fails, increase the `CONFIG.timeout` value.
- **Empty Results**: This usually indicates a selector change. Check if Alibaba has updated their class names (e.g., `.card-info`).
- **Proxy Issues**: If you receive 403 or 407 errors, ensure your ScrapeOps API key is active and has remaining credits.
- **Rate Limiting**: If you see "Verify you are human" pages, decrease your `maxConcurrency` or increase the delay between requests.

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

This repository provides multiple implementations for scraping Alibaba Product Category pages:

### Python Implementations

- [BeautifulSoup - Product Category](./python/BeautifulSoup/product_category/README.md)
- [Playwright - Product Category](./python/playwright/product_category/README.md)
- [Selenium - Product Category](./python/selenium/product_category/README.md)

### Node.js Implementations

- [Cheerio - Product Category](./node/cheerio-axios/product_category/README.md)
- [Playwright - Product Category](./node/playwright/product_category/README.md)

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
- **Example Output**: See `example-data/product_category.json` for sample data structure
- **Scraper Code**: See `scraper/alibaba_scraper_product_category_v1.js` for implementation details

## License

This scraper is provided as-is for educational and commercial use. Please ensure compliance with Alibaba's Terms of Service and robots.txt when using this scraper.