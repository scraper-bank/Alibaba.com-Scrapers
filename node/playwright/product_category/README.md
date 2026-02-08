# Alibaba Product Category Scraper - Playwright (Node.js)

This industrial-grade Node.js scraper is designed to extract comprehensive product listing data from Alibaba category pages. Utilizing Playwright for browser automation and ScrapeOps for proxy rotation, it efficiently captures product details, pricing, and category metadata while navigating complex anti-bot protections.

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

- **Category Metadata**: Category Name (string), ID (string), and URL (string)
- **Product Listings**: An array of products including Name, Product ID, and URL
- **Pricing Data**: Price (number) and Currency (string)
- **Visual Assets**: Product Images (string) and Category Banner Images (string)
- **Status Indicators**: Availability (string), Sponsored status (boolean), and Prime eligibility (boolean)
- **Descriptions**: Category descriptions and summary text (string)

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
cd node/playwright/product_category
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

- `https://www.alibaba.com/Electronic-Components_p44`
- `https://www.alibaba.com/[Category-Name]_p[ID]`
- General Alibaba category and sub-category landing pages.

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
| `aggregateRating` | null | null value |
| `appliedFilters` | array | List of active filters |
| `availability` | string | Stock status (e.g., "in_stock") |
| `bannerImage` | string | URL of the category header image |
| `brand` | string | Brand name |
| `breadcrumbs` | array | Navigation path |
| `category` | string | General category string |
| `categoryId` | string | Unique Alibaba category ID |
| `categoryName` | string | Human-readable category name |
| `categoryUrl` | string | Canonical URL for the category |
| `currency` | string | ISO currency code (e.g., "USD") |
| `description` | string | Category or page description |
| `features` | array | List of highlighted features |
| `images` | array | Array of category-related images |
| `name` | string | Page or category title |
| `pagination` | null | Pagination metadata |
| `preDiscountPrice` | null | Original price before sales |
| `price` | integer | Numeric price value |
| `productId` | string | Product identifier |
| `products` | array | Array of individual product objects |
| `reviews` | array | List of review summaries |
| `seller` | null | Seller information |
| `serialNumbers` | array | Product serial numbers |
| `specifications` | array | Technical specifications |
| `subcategories` | array | Nested sub-category objects |
| `url` | string | Source URL |
| `videos` | array | Product or category videos |

### Field Descriptions

- **aggregateRating** (null): Overall rating score for the category.
- **appliedFilters** (array): Contains a list of items currently filtering the view.
- **availability** (string): Current stock status, typically "in_stock".
- **bannerImage** (string): High-resolution URL for the top-of-page banner.
- **categoryId** (string): The internal ID used by Alibaba to index the category (e.g., "44").
- **categoryName** (string): The display name of the category (e.g., "Consumer Electronics").
- **products** (array): A list of objects containing `name`, `price`, `image`, and `productId` for each item on the page.
- **subcategories** (array): Nested links and names for related sub-niches.

### Field Details
The `products` array contains objects with the following structure:
- `name`: String - The full title of the product.
- `price`: Number - The current listing price.
- `url`: String - Direct link to the product detail page.
- `isSponsored`: Boolean - Indicates if the listing is a paid advertisement.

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

1. **Browser Initialization**: The script uses `playwright-extra` with the `StealthPlugin` to launch a Chromium instance that mimics human behavior.
2. **Proxy Routing**: Requests are routed through the ScrapeOps Residential Proxy network to bypass IP-based rate limits.
3. **Navigation**: Playwright navigates to the specified Alibaba category URL, handling any initial JavaScript execution.
4. **HTML Extraction**: Once the page is loaded, the raw HTML is passed to `cheerio`.
5. **Parsing**: The `extractData` function uses CSS selectors to parse product details, prices, and category metadata from the HTML.
6. **Data Pipeline**: The `DataPipeline` class ensures that duplicate items are filtered and saves the structured data to a `.jsonl` file incrementally.

## Error Handling & Troubleshooting

- **Timeout Errors**: Alibaba pages can be heavy. The script includes a 180-second timeout. If timeouts persist, check your proxy connection.
- **Selectors Breaking**: E-commerce sites frequently update their DOM. If fields return `null`, inspect the page and update the `extractData` selectors.
- **Rate Limiting**: If you receive 403 or 429 errors, ensure your ScrapeOps API key is active and consider reducing concurrency.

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
- [Puppeteer - Product Category](./node/puppeteer/product_category/README.md)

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

- **ScrapeOps Documentation**: [https://scrapeops.io/docs/ai-scraper-generator](https://scrapeops.io/docs/ai-scraper-generator)
- **Framework Documentation**: See playwright.dev
- **Example Output**: See `example-data/product_category.json` for sample data structure
- **Scraper Code**: See `scraper/alibaba_scraper_product_category_v1.js` for implementation details

## License

This scraper is provided as-is for educational and commercial use. Please ensure compliance with Alibaba's Terms of Service and robots.txt when using this scraper.