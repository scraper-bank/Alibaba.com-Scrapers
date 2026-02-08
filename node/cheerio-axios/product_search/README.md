# Alibaba Product Search Scraper - Cheerio (Node.js)

This high-performance Node.js scraper allows you to extract comprehensive product listing data from Alibaba search result pages using Cheerio and Axios. Designed for efficiency and reliability, it leverages the ScrapeOps Proxy API to navigate Alibaba's anti-bot protections, enabling you to collect product names, prices, ratings, and seller information at scale for market research or price monitoring.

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

- **Breadcrumbs**: Navigation path for the current search category.
- **Pagination**: Current page, total pages, and next/previous page URLs.
- **Products**: Detailed list of products including:
    - Product Name (string)
    - Product ID (string)
    - Price & Price Range (objects containing currency and numeric values)
    - Images (array of URLs and alt text)
    - Ratings (aggregate values, review counts)
    - Seller Info (company name, rating, and store URL)
    - Badges (sponsored/ad labels, certifications)
    - Features (shipping info, response times, order minimums)
- **Search Metadata**: Contextual information about the search query.
- **Sponsored Products**: Dedicated list of promoted items.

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
cd node/cheerio-axios/product_search
```

2. Edit the URLs in `scraper/alibaba_scraper_product_search_v1.js`:

```javascript
// In alibaba_scraper_product_search_v1.js
const url = "https://www.alibaba.com/search/page?SearchText=iphone";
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
- `https://proxy.scrapeops.io/v1/?`
- `https://www.alibaba.com/search/page?spm=a2700.product_home_fy25.home_login_first_screen_fy23_pc_search_bar.keydown__Enter&SearchScene=proSearch&SearchText=iphone&pro=true&from=pcHomeContent`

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
| `breadcrumbs` | null | Navigation path (usually null on search pages) |
| `pagination` | object | Object containing nested fields like currentPage and totalPages |
| `products` | array | Array of objects representing individual product listings |
| `recommendations` | null | Suggested items based on search |
| `relatedSearches` | null | List of similar search terms |
| `searchMetadata` | object | Object containing query-specific metadata |
| `sponsoredProducts` | array | Array of objects for paid advertisement listings |

### Field Descriptions

- **breadcrumbs** (null): Path indicating the category hierarchy.
- **pagination** (object): Contains nested data including `currentPage`, `hasNextPage`, and `totalPages`.
- **products** (array): Contains a list of object items including names, prices, and seller details.
- **recommendations** (null): Non-primary product suggestions.
- **relatedSearches** (null): Keywords related to the current search.
- **searchMetadata** (object): Contains technical metadata about the search execution.
- **sponsoredProducts** (array): Contains a list of object items marked as "Ad" or "Sponsored".

### Field Details
The `products` array contains objects with a `priceRange` (min/max numeric values), `aggregateRating` (ratingValue, reviewCount), and a `seller` object (name, url). Images are stored as an array of objects containing the absolute URL.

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

This scraper uses a fast, non-headless approach to data extraction:
- **Navigation**: It uses `Axios` to send HTTP GET requests to Alibaba search URLs. To bypass basic blocks, it routes requests through the ScrapeOps Proxy gateway.
- **Extraction**: Once the HTML is retrieved, `Cheerio` (a fast implementation of jQuery for Node.js) loads the DOM. It uses specific CSS selectors to target product cards, pagination links, and metadata.
- **Data Processing**: The script includes helper functions like `makeAbsoluteURL` to clean relative paths and `detectCurrency` to normalize pricing data.
- **Persistence**: It uses a `DataPipeline` class to handle deduplication (via `productId`) and streams results into a `.jsonl` file to maintain a low memory footprint.

## Error Handling & Troubleshooting

- **403 Forbidden/Block**: If you encounter blocks, ensure your ScrapeOps API key is valid and check if the site has updated its HTML structure.
- **Empty Results**: Alibaba often changes its class names. Check the selectors in the code against the current live site.
- **Rate Limiting**: If you receive 429 errors, increase the `timeout` in the `CONFIG` object or reduce `maxConcurrency`.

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

- [Playwright - Product Search](./node/playwright/product_search/README.md)
- [Puppeteer - Product Search](./node/puppeteer/product_search/README.md)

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