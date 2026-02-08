# Alibaba Scrapers - Cheerio (Node.js)

Efficiently extract product, category, and search data from Alibaba using high-performance Node.js scrapers powered by Cheerio and Axios. This suite provides a lightweight, fast, and reliable solution for gathering large-scale e-commerce intelligence from the Alibaba marketplace.

## Overview

This directory contains Node.js scrapers built with **Cheerio**.

## Available Scrapers

- [Product Category](./product_category/README.md)
- [Product Data](./product_data/README.md)
- [Product Search](./product_search/README.md)

## Why Cheerio?

Cheerio, combined with Axios, is the industry standard for high-performance static HTML scraping in the Node.js ecosystem. Unlike browser-based tools like Puppeteer or Playwright, Cheerio does not require the overhead of a full browser instance, making it significantly faster and more resource-efficient.

**Key Features and Capabilities:**
- **Lightning Fast Performance:** By parsing raw HTML strings rather than rendering a DOM, Cheerio can process hundreds of pages in the time it takes a browser-based scraper to process ten.
- **jQuery-like Syntax:** It implements a subset of core jQuery, making it incredibly intuitive for developers to select and manipulate data using familiar CSS selectors.
- **Low Memory Footprint:** Ideal for running on low-cost VPS instances or serverless functions where memory and CPU resources are limited.
- **When to Use:** This stack is perfect for Alibaba pages that deliver data directly in the initial HTML response. It is the preferred choice for bulk data extraction where speed and cost-efficiency are prioritized over JavaScript execution.

## Prerequisites

- **Node.js**: Node.js 14 or higher
- **npm**: npm
- **ScrapeOps API Key**: For anti-bot protection (free tier available)

## Installation

1. Navigate to the specific scraper directory:
```bash
cd product_category  # or product_data, product_search
```

2. Install dependencies:
```bash
npm install cheerio axios
```

3. Get your ScrapeOps API key from [https://scrapeops.io/app/register/ai-scraper](https://scrapeops.io/app/register/ai-scraper)

4. Update the API key in the scraper file:
```node
API_KEY = 'YOUR-API-KEY'
```

## Anti-Bot Protection

All scrapers can integrate with **ScrapeOps** to help handle Alibaba's anti-bot measures:
- Proxy rotation (may help reduce IP blocking)
- Request header optimization (can help reduce detection)
- Rate limiting management

**Note**: Anti-bot measures vary by site and may change over time. CAPTCHA challenges may occur and cannot be guaranteed to be resolved automatically. Using proxies and browser automation can help reduce blocking, but effectiveness depends on the target site's specific anti-bot measures.

**Free Tier Available**: ScrapeOps offers a generous free tier perfect for testing and small-scale scraping.

## Output Format

All scrapers output data in **JSONL format** (one JSON object per line):
- Each line represents one product/result
- Efficient for large datasets
- Easy to process line-by-line
- Can be imported into databases or data processing tools

Example output files:
- `alibaba_com_product_category_page_scraper_data_20260114_120000.jsonl`
- `alibaba_com_product_page_scraper_data_20260114_120000.jsonl`
- `alibaba_com_product_search_page_scraper_data_20260114_120000.jsonl`

## Alternative Implementations

This repository provides multiple implementations for different use cases:

### Node.js Alternatives
- [Puppeteer (Node.js)](../puppeteer/README.md)
- [Playwright (Node.js)](../playwright/README.md)

### Python Alternatives
- [Playwright (Python)](../../python/playwright/README.md)
- [BeautifulSoup (Python)](../../python/BeautifulSoup/README.md)
- [Selenium (Python)](../../python/selenium/README.md)

## Project Structure

```
cheerio-axios/
- product_category/
  - example-data/
    - product_category.json
  - README.md
  - scraper/
    - alibaba_scraper_product_category_v1.js
- product_data/
  - example-data/
    - product_data.json
  - README.md
  - scraper/
    - alibaba_scraper_product_data_v1.js
- product_search/
  - example-data/
    - product_search.json
  - README.md
  - scraper/
    - alibaba_scraper_product_search_v1.js
```

## Best Practices

1. **Respect Rate Limits**: Use appropriate delays and concurrency settings
2. **Monitor ScrapeOps Usage**: Track your API usage in the ScrapeOps dashboard
3. **Handle Errors Gracefully**: Implement proper error handling and logging
4. **Validate URLs**: Ensure URLs are valid Alibaba pages before scraping
5. **Update Selectors**: Alibaba may change HTML structure; update selectors as needed
6. **Test Regularly**: Test scrapers regularly to catch breaking changes early
7. **Handle Missing Data**: Some products may not have all fields; handle null values appropriately

## Support & Resources

- **ScrapeOps Documentation**: [https://scrapeops.io/docs/intro/](https://scrapeops.io/docs/intro/)
- **Cheerio Documentation**: https://cheerio.js.org/
- **Example Outputs**: See `example/` folders in each scraper directory

## License

This scraper is provided as-is for educational and commercial use. Please ensure compliance with Alibaba's Terms of Service and robots.txt when using these scrapers.