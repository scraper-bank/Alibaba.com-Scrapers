# Alibaba Product Search Scraper - Puppeteer (Node.js)

This high-performance Node.js scraper allows you to extract comprehensive product listing data from Alibaba search results using Puppeteer and Cheerio. Designed for scalability, it features stealth browser integration and ScrapeOps proxy support to efficiently gather product details, pricing, and seller information for market research and competitive analysis.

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

- **Breadcrumbs**: Navigation path data (null in search results)
- **Pagination Details**: Current page, total pages, and next/previous page URLs
- **Product Information**: Product ID, Name (string), and Currency
- **Pricing**: Current Price (number) and pre-discount prices
- **Ratings**: Aggregate rating value (number), review count (integer), and rating scales
- **Product Media**: Main image URL and alt text, plus additional image arrays
- **Seller Data**: Seller name and store URL
- **Shipping & Availability**: Shipping estimates and availability messages
- **Badges & Promotions**: Discount labels, shipping deals, and return policies
- **Product Features**: Key features and performance metrics (array of strings)
- **Search Metadata**: Contextual information about the search query and sponsored status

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
cd node/puppeteer/product_search
```

2. Edit the URLs in `scraper/alibaba_scraper_product_search_v1.js`:

```javascript
// In alibaba_scraper_product_search_v1.js
const url = "https://www.alibaba.com/showroom/iphone.html";
```

3. Run the scraper:

```bash
node alibaba_scraper_product_search_v1.js
```

The scraper will generate a timestamped JSONL file (e.g., `Alibaba_com_product_search_page_scraper_data_20260114_120000.jsonl`) containing all extracted data.

### Example Output

See `example-data/product_search.json` for a sample of the extracted data structure.

## Supported URLs

The scraper supports the following URL patterns:

- `https://www.alibaba.com`
- `https://www.alibaba.com/search/page?spm=a2700.product_home_fy25.home_login_first_screen_fy23_pc_search_bar.keydown__Enter&SearchScene=proSearch&SearchText=iphone&pro=true&from=pcHomeContent`
- `https://www.alibaba.com/showroom/[keyword].html`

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
| `breadcrumbs` | null | null value |
| `pagination` | object | Object containing pagination state (currentPage, totalPages, etc.) |
| `products` | array | Array of objects containing individual product details |
| `recommendations` | null | null value |
| `relatedSearches` | array | Array of suggested search terms |
| `searchMetadata` | object | Object containing metadata about the search result set |
| `sponsoredProducts` | array | Array of products marked as advertisement/sponsored |

### Field Descriptions

- **breadcrumbs** (null): Usually empty on search result pages.
- **pagination** (object): Tracks the progress of the scraper through multiple result pages.
- **products** (array): The core list of items found, including `name`, `price`, `productId`, and `seller` info.
- **recommendations** (null): Reserved for future use for suggested item blocks.
- **relatedSearches** (array): Strings representing similar search queries on Alibaba.
- **searchMetadata** (object): Technical data regarding the search execution.
- **sponsoredProducts** (array): Items specifically promoted via Alibaba's ad platform.

### Field Details
- **products.aggregateRating**: Contains `ratingValue` (e.g., 3.3) and `reviewCount` (e.g., 12).
- **products.badges**: An array of labels like "180-day lowest prices" or "$20 off shipping".
- **products.features**: Performance metrics such as "reorder rate" or "response time".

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

The scraper follows a hybrid extraction process:
1. **Browser Automation**: Uses **Puppeteer** with the `puppeteer-extra-plugin-stealth` to launch a headless browser that mimics human behavior, bypassing basic bot detection.
2. **Proxy Integration**: Routes traffic through **ScrapeOps Residential Proxies** to avoid IP-based rate limiting.
3. **DOM Parsing**: Once the page is loaded, the HTML content is passed to **Cheerio**. This allows for extremely fast data extraction using jQuery-like selectors without the overhead of the browser engine.
4. **Data Processing**: The `DataPipeline` class checks for duplicate items using a Set and streams the results into a `.jsonl` file to ensure low memory consumption during large scrapes.

## Error Handling & Troubleshooting

- **Timeout Errors**: If the page fails to load, increase the `CONFIG.timeout` value.
- **Empty Results**: Alibaba often updates its CSS classes. Check the `extractData` function and verify selectors against the live site.
- **Rate Limiting**: If you receive 403 or 429 errors, ensure your ScrapeOps API key is active and consider reducing `maxConcurrency`.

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

This repository provides multiple implementations for scraping Alibaba Product Search pages:

### Python Implementations

- [BeautifulSoup - Product Search](./python/BeautifulSoup/product_search/README.md)
- [Playwright - Product Search](./python/playwright/product_search/README.md)
- [Selenium - Product Search](./python/selenium/product_search/README.md)

### Node.js Implementations

- [Cheerio - Product Search](./node/cheerio-axios/product_search/README.md)
- [Playwright - Product Search](./node/playwright/product_search/README.md)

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
- **Example Output**: See `example-data/product_search.json` for sample data structure
- **Scraper Code**: See `scraper/alibaba_scraper_product_search_v1.js` for implementation details

## License

This scraper is provided as-is for educational and commercial use. Please ensure compliance with Alibaba's Terms of Service and robots.txt when using this scraper.