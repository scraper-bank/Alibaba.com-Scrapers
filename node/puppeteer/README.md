# Alibaba Scrapers - Puppeteer (Node.js)

Efficiently extract high-quality product and market data from Alibaba using our Node.js scrapers powered by Puppeteer. These tools are designed to navigate Alibaba's complex, dynamic interface to gather search results, product details, and category listings reliably.

## Overview

This directory contains Node.js scrapers built with **Puppeteer**.

## Available Scrapers

- [Product Category](./product_category/README.md)
- [Product Data](./product_data/README.md)
- [Product Search](./product_search/README.md)

## Why Puppeteer?

Puppeteer is a powerful Node.js library that provides a high-level API to control headless Chrome or Chromium. It is the ideal choice for scraping Alibaba due to the site's heavy reliance on JavaScript for rendering content and its sophisticated anti-bot mechanisms.

**Key Features and Capabilities:**
- **Full Browser Rendering:** Puppeteer executes JavaScript, allowing you to scrape data that is dynamically loaded or hidden behind user interactions (like clicks or scrolls).
- **Headless & Headful Modes:** Run scrapers silently in the background for production or with a visible browser window for debugging selector issues.
- **Request Interception:** Puppeteer allows for the blocking of images and CSS to significantly speed up scraping and reduce bandwidth costs.
- **Advanced Interaction:** Easily simulate human behavior such as hovering over elements, filling out forms, and handling complex navigation flows.
- **Performance:** As a first-party Google tool, Puppeteer offers excellent stability and deep integration with the Chrome DevTools protocol, making it faster and more reliable than older automation tools like Selenium.

**When to use this stack:** Use Puppeteer when you need to scrape data from Alibaba that requires JavaScript execution, or when you need to mimic a real user session to bypass basic detection.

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
npm install puppeteer cheerio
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
- [Cheerio (Node.js)](../cheerio-axios/README.md)
- [Playwright (Node.js)](../playwright/README.md)

### Python Alternatives
- [Playwright (Python)](../../python/playwright/README.md)
- [BeautifulSoup (Python)](../../python/BeautifulSoup/README.md)
- [Selenium (Python)](../../python/selenium/README.md)

## Project Structure

```
puppeteer/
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
- **Puppeteer Documentation**: https://pptr.dev/
- **Example Outputs**: See `example/` folders in each scraper directory

## License

This scraper is provided as-is for educational and commercial use. Please ensure compliance with Alibaba's Terms of Service and robots.txt when using these scrapers.