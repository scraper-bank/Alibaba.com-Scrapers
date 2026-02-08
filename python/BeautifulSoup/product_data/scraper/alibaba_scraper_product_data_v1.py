import requests
from bs4 import BeautifulSoup, Tag
from urllib.parse import urlencode, urlparse
import json
import re
from concurrent.futures import ThreadPoolExecutor
import logging
from dataclasses import dataclass, asdict, field
from typing import Dict, Any, Optional, List, Union

API_KEY = "YOUR-API_KEY"

def generate_output_filename() -> str:
    """Generate output filename with current timestamp."""
    from datetime import datetime
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    return f"alibaba_com_product_page_scraper_data_{timestamp}.jsonl"

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

@dataclass
class ScrapedData:
    aggregateRating: Dict[str, Any] = field(default_factory=dict)
    availability: str = "in_stock"
    brand: str = ""
    category: str = ""
    currency: str = "USD"
    description: str = ""
    features: List[str] = field(default_factory=list)
    images: List[Dict[str, str]] = field(default_factory=list)
    name: str = ""
    preDiscountPrice: Optional[float] = None
    price: float = 0.0
    productId: str = ""
    reviews: List[Dict[str, Any]] = field(default_factory=list)
    seller: Dict[str, Any] = field(default_factory=dict)
    serialNumbers: List[Dict[str, str]] = field(default_factory=list)
    specifications: List[Dict[str, str]] = field(default_factory=list)
    url: str = ""
    videos: List[Dict[str, str]] = field(default_factory=list)

class DataPipeline:
    def __init__(self, jsonl_filename="output.jsonl"):
        self.items_seen = set()
        self.jsonl_filename = jsonl_filename

    def is_duplicate(self, input_data):
        item_key = input_data.productId if input_data.productId else str(input_data.name)
        if item_key in self.items_seen:
            logger.warning(f"Duplicate item found: {item_key}. Skipping.")
            return True
        self.items_seen.add(item_key)
        return False

    def add_data(self, scraped_data: ScrapedData):
        if not self.is_duplicate(scraped_data):
            with open(self.jsonl_filename, mode="a", encoding="UTF-8") as output_file:
                json_line = json.dumps(asdict(scraped_data), ensure_ascii=False)
                output_file.write(json_line + "\n")
            logger.info(f"Saved item to {self.jsonl_filename}")

def strip_html(html_str: str) -> str:
    if not html_str: return ""
    return re.sub(r'<[^>]*>', ' ', html_str).strip()

def make_absolute_url(url_str: str) -> str:
    if not url_str: return ""
    if url_str.startswith(('http://', 'https://')):
        return url_str
    if url_str.startswith('//'):
        return "https:" + url_str
    domain = "https://www.alibaba.com"
    if url_str.startswith('/'):
        return domain + url_str
    return domain + "/" + url_str

def detect_currency(price_text: str) -> str:
    price_text = price_text.upper()
    currency_map = {
        "USD": "USD", "US$": "USD", "US $": "USD", "$": "USD",
        "EUR": "EUR", "€": "EUR",
        "GBP": "GBP", "£": "GBP", "GB£": "GBP",
        "JPY": "JPY", "¥": "JPY", "JP¥": "JPY",
        "CAD": "CAD", "CA$": "CAD", "C$": "CAD",
        "AUD": "AUD", "AU$": "AUD", "A$": "AUD",
        "CNY": "CNY", "CN¥": "CNY", "RMB": "CNY",
        "CHF": "CHF", "FR.": "CHF",
        "SEK": "SEK", "KR": "SEK",
        "NZD": "NZD", "NZ$": "NZD",
    }
    for code, currency in currency_map.items():
        if code in price_text:
            return currency
    return "USD"

def is_technical_spec(val: str) -> bool:
    low = val.lower().strip()
    if low in ["", "other", "no", "n/a", "none"]:
        return True
    technical_patterns = [
        r'^\d+(\.\d+)?\s*(g|gb|ram|mb|tb|inch|"|x|mah|v|ah|w|core|hz|ghz|mp|px|d|dozen)$',
        r'^ram\s*\d+',
        r'^\d+\s*ram',
        r'^\d+g$',
        r'^\d+\s*g$',
        r'^\d+gb$',
        r'^\d+\s*gb$',
        r'^\d+x\d+$',
        r'^\d+(\.\d+)?$',
    ]
    for p in technical_patterns:
        if re.search(p, low):
            return True
    return False

def clean_alibaba_image(url_str: str) -> str:
    if not url_str: return ""
    url_str = url_str.split('?')[0]
    extensions = [".jpg", ".jpeg", ".webp", ".png", ".gif"]
    for ext in extensions:
        idx = url_str.lower().find(ext)
        if idx != -1:
            return url_str[:idx + len(ext)]
    return url_str

def is_product_image(url_str: str) -> bool:
    low = url_str.lower()
    if any(low.endswith(ext) for ext in [".png", ".svg", ".gif"]):
        return False
    blacklist = [
        "/tfs/", "/icon/", "/flag/", "logo", "banner", "loading", "spacer", 
        "placeholder", "indicator", "check.png", "app-download", 
        "googleads", "bing.com", "cn.png", "us.png", "/assets/", "/cms/",
    ]
    if any(item in low for item in blacklist):
        return False
    return "alicdn.com/kf/" in low

def clean_price_string(s: str) -> str:
    if not s: return ""
    s = s.replace('\u00A0', ' ').replace('\u200B', '').replace('\u200C', '').replace('\u200D', '')
    s = re.sub(r',(\d{3})', r'\1', s)
    if s.count(',') == 1 and '.' not in s:
        s = s.replace(',', '.')
    return re.sub(r'[^0-9.]', '', s)

def extract_data(soup: BeautifulSoup) -> Optional[ScrapedData]:
    raw_html = str(soup)
    json_ld_scripts = soup.find_all("script", type="application/ld+json")
    json_data = None
    for script in json_ld_scripts:
        try:
            data = json.loads(script.get_text())
            if isinstance(data, list) and len(data) > 0:
                json_data = data[0]
            elif isinstance(data, dict):
                json_data = data
        except:
            continue

    agg_rating = {"bestRating": 5, "ratingValue": None, "reviewCount": None, "worstRating": 0}
    
    # Strategy 1: Robust JSON-LD Extraction
    def process_rating_node(node):
        if isinstance(node, dict):
            ar = node.get("aggregateRating")
            if isinstance(ar, dict):
                rv = ar.get("ratingValue")
                if isinstance(rv, (str, float, int)):
                    try: agg_rating["ratingValue"] = float(str(rv).strip())
                    except: pass
                rc = ar.get("reviewCount")
                if isinstance(rc, (str, float, int)):
                    clean_rc = re.sub(r'[^0-9]', '', str(rc))
                    try: agg_rating["reviewCount"] = int(clean_rc)
                    except: pass
            for val in node.values():
                process_rating_node(val)
        elif isinstance(node, list):
            for item in node:
                process_rating_node(item)

    for script in json_ld_scripts:
        try:
            data = json.loads(script.get_text())
            process_rating_node(data)
        except: continue

    # Strategy 2: DOM Fallback for ratingValue
    if agg_rating["ratingValue"] is None:
        selectors = [".module_review .r-text-\\[48px\\]", "#review-layout .r-mr-\\[12px\\]", ".module_review .r-font-bold"]
        for sel in selectors:
            el = soup.select_one(sel)
            if el:
                try:
                    agg_rating["ratingValue"] = float(el.get_text().strip())
                    break
                except: pass

    # Strategy 3: DOM Fallback for reviewCount
    if agg_rating["reviewCount"] is None:
        reviews_container = soup.select(".module_review, #review-layout")
        for container in reviews_container:
            for span in container.select("span, div"):
                txt = span.get_text().strip()
                if "reviews" in txt:
                    match = re.search(r'(\d+)', txt)
                    if match:
                        agg_rating["reviewCount"] = int(match.group(1))
                        break
            if agg_rating["reviewCount"] is not None: break

        if agg_rating["reviewCount"] is None and reviews_container:
            module_text = "".join([c.get_text() for c in reviews_container])
            match = re.search(r'(?:Based\s+on\s+)?(\d+)\s+reviews?', module_text)
            if match:
                agg_rating["reviewCount"] = int(match.group(1))

    availability = "in_stock"
    if json_data and isinstance(json_data.get("offers"), dict):
        avail = json_data["offers"].get("availability", "")
        if "InStock" in avail:
            availability = "in_stock"

    brand_name = ""
    def find_brand(node):
        if isinstance(node, dict):
            if node.get("@type") == "Product" or node.get("@type") == "http://schema.org/Product":
                b = node.get("brand")
                if isinstance(b, dict):
                    name = b.get("name", "")
                    if name: return str(name).strip()
                elif isinstance(b, str) and b:
                    return b.strip()
            for val in node.values():
                res = find_brand(val)
                if res: return res
        elif isinstance(node, list):
            for item in node:
                res = find_brand(item)
                if res: return res
        return ""

    for script in json_ld_scripts:
        try:
            data = json.loads(script.get_text())
            res = find_brand(data)
            if res and not is_technical_spec(res):
                brand_name = res
                break
        except: continue

    if not brand_name or is_technical_spec(brand_name):
        for grid in soup.select("div.id-grid"):
            divs = grid.find_all("div", recursive=False)
            if len(divs) >= 2:
                key = divs[0].get_text().strip().lower()
                if key in ["brand name", "brand"]:
                    val = divs[1].get("title") or divs[1].get_text()
                    cleaned = val.strip()
                    if cleaned and not is_technical_spec(cleaned):
                        brand_name = cleaned
                        break

    if not brand_name or is_technical_spec(brand_name):
        for grid in soup.select("div.id-grid"):
            divs = grid.find_all("div", recursive=False)
            if len(divs) >= 2:
                key = divs[0].get_text().strip().lower()
                if key == "processor brand":
                    val = divs[1].get_text().strip()
                    if val and not is_technical_spec(val):
                        brand_name = val
                        break

    if not brand_name or brand_name.lower() == "other" or is_technical_spec(brand_name):
        product_title = soup.select_one("h1").get_text() if soup.select_one("h1") else ""
        meta_desc = soup.find("meta", attrs={"name": "description"})
        meta_content = meta_desc.get("content", "") if meta_desc else ""
        page_title = soup.title.string if soup.title else ""
        combined = (product_title + " " + meta_content + " " + page_title).lower()
        if "iphone" in combined or "apple" in combined:
            brand_name = "Apple IPhone"
        else:
            brands = ["Samsung", "Huawei", "Xiaomi", "Oppo", "Vivo", "Realme", "OnePlus", "Google", "Sony", "Nokia", "Motorola", "Infinix", "Tecno"]
            for b in brands:
                if b.lower() in combined:
                    brand_name = b
                    break

    cats = [li.get_text().strip() for li in soup.select("nav[aria-label='breadcrumb'] ol li a")]
    category = " > ".join(cats) if cats else ""

    currency = "USD"
    price_module = soup.select_one(".module_price")
    if price_module:
        currency = detect_currency(price_module.get_text())
    elif json_data and isinstance(json_data.get("offers"), dict):
        currency = json_data["offers"].get("priceCurrency", "USD")

    description = ""
    if json_data:
        description = json_data.get("description", "")
    if not description:
        meta_desc = soup.find("meta", attrs={"name": "description"})
        description = meta_desc.get("content", "") if meta_desc else ""

    features = []
    for grid in soup.select("div[data-module-name='module_attribute'] .id-grid .id-grid"):
        divs = grid.find_all("div", recursive=False)
        if len(divs) >= 2:
            k = divs[0].get_text().strip()
            v = divs[1].get_text().strip()
            if k and v: features.append(f"{k}: {v}")
    if not features:
        for li in soup.select("div[data-module-name='module_attribute'] li"):
            txt = li.get_text().strip()
            if txt: features.append(txt)

    images = []
    seen_images = set()
    product_name_fallback = json_data.get("name", "") if json_data else (soup.select_one("h1").get_text().strip() if soup.select_one("h1") else "")

    if json_data and "image" in json_data:
        raw_imgs = json_data["image"]
        if isinstance(raw_imgs, str): raw_imgs = [raw_imgs]
        if isinstance(raw_imgs, list):
            for img_str in raw_imgs:
                if not isinstance(img_str, str): continue
                abs_url = make_absolute_url(img_str)
                clean_url = clean_alibaba_image(abs_url)
                if clean_url and is_product_image(clean_url) and clean_url not in seen_images:
                    seen_images.add(clean_url)
                    images.append({"alt_text": product_name_fallback, "url": clean_url})

    if not images:
        for img in soup.select("#ProductImageMain img"):
            src = img.get("src") or img.get("data-src")
            if src:
                abs_url = make_absolute_url(src)
                clean_url = clean_alibaba_image(abs_url)
                if is_product_image(clean_url) and clean_url not in seen_images:
                    seen_images.add(clean_url)
                    alt = img.get("alt", "").strip() or product_name_fallback
                    images.append({"alt_text": alt, "url": clean_url})

    name = ""
    if json_data: name = json_data.get("name", "")
    if not name:
        name_el = soup.select_one(".product-title-container h1") or soup.select_one("h1")
        if name_el: name = name_el.get_text().strip()

    price_val = 0.0
    # JSON-LD Price
    def find_price(item):
        if isinstance(item, dict):
            offers = item.get("offers")
            def process_offer(off):
                if isinstance(off, dict):
                    p = off.get("price")
                    if isinstance(p, (str, float, int)):
                        try: return float(clean_price_string(str(p)))
                        except: pass
                return 0.0
            if isinstance(offers, list):
                for o in offers:
                    res = process_offer(o); 
                    if res > 0: return res
            elif isinstance(offers, dict):
                res = process_offer(offers)
                if res > 0: return res
            for val in item.values():
                res = find_price(val)
                if res > 0: return res
        elif isinstance(item, list):
            for i in item:
                res = find_price(i)
                if res > 0: return res
        return 0.0

    for script in json_ld_scripts:
        try:
            p_val = find_price(json.loads(script.get_text()))
            if p_val > 0:
                price_val = p_val
                break
        except: continue

    if price_val == 0:
        pm = soup.select_one(".module_price")
        if pm:
            for el in pm.select("span, div"):
                classes = el.get("class", [])
                if any(c in "".join(classes) for c in ["leading", "font-bold", "value"]):
                    txt = clean_price_string(el.get_text())
                    try: 
                        price_val = float(txt)
                        if price_val > 0: break
                    except: pass
            if price_val == 0:
                el = pm.select_one("[data-testid='range-price'] .value")
                if el:
                    try: price_val = float(clean_price_string(el.get_text()))
                    except: pass

    if price_val == 0 and price_module:
        ptxt = price_module.get_text()
        match = re.search(r'(?:\$|USD|US\$)\s*([0-9,]+(?:\.[0-9]+)?)', ptxt)
        if match:
            try: price_val = float(clean_price_string(match.group(1)))
            except: pass
        if price_val == 0:
            nums = re.findall(r'\d+(?:\.\d+)?', ptxt)
            for n in nums:
                try:
                    price_val = float(n)
                    if price_val > 0: break
                except: pass

    product_id = ""
    # Strategy 1 & 2 combined
    selectors = [".sku-id-container", "[data-sku-id]", "[data-product-id]"]
    for sel in selectors:
        el = soup.select_one(sel)
        if el:
            val = el.get("data-sku-id") or el.get("data-product-id") or ""
            if val:
                product_id = val.strip()
                break

    if not product_id:
        u_sources = [
            (soup.find("meta", property="og:url") or {}).get("content", ""),
            (soup.find("link", rel="canonical") or {}).get("href", ""),
            (soup.find("meta", attrs={"name": "twitter:url"}) or {}).get("content", ""),
        ]
        for u in u_sources:
            if not u: continue
            m = re.search(r'(?:_|productId=)(\d{10,})', u)
            if m:
                product_id = m.group(1)
                break

    if not product_id:
        def find_prod_id(item):
            nonlocal product_id
            if product_id: return
            if isinstance(item, dict):
                if item.get("@type") == "Product":
                    sku = item.get("sku")
                    if sku and isinstance(sku, str):
                        product_id = sku
                        return
                    oid = item.get("@id")
                    if oid and isinstance(oid, str):
                        m = re.search(r'(\d{10,})', oid)
                        if m: product_id = m.group(1); return
                for v in item.values(): find_prod_id(v)
            elif isinstance(item, list):
                for i in item: find_prod_id(i)

        for script in json_ld_scripts:
            try: find_prod_id(json.loads(script.get_text()))
            except: continue

    if not product_id:
        for script in soup.find_all("script"):
            m = re.search(r'"productId"\s*:\s*"?(\d{10,})"?', script.get_text())
            if m: product_id = m.group(1); break

    reviews = []
    date_regex = re.compile(r'(?i)(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)\s+\d{1,2},\s+20\d{2}')
    for r_el in soup.select("[data-hook='review']"):
        author = (r_el.select_one(".r-font-semibold") or r_el.select_one("div")).get_text().strip()
        if not author: continue
        date, content = "", ""
        divs = r_el.find_all("div")
        for d in divs:
            txt = d.get_text().strip()
            if not date and date_regex.search(txt): date = txt
        for d in divs:
            txt = d.get_text().strip()
            if not txt or txt == author or txt == date: continue
            if "r-flex" in d.get("class", []) and len(txt) < 30: continue
            if len(txt) > len(content): content = txt
        if not content and divs: content = divs[-1].get_text().strip()
        if author and (content or date):
            reviews.append({"author": author, "content": content, "date": date, "rating": None, "title": None})

    seller_name = (soup.select_one(".company-name a").get_text().strip()) if soup.select_one(".company-name a") else ""
    seller_url = make_absolute_url(soup.select_one(".company-name a").get("href", "")) if soup.select_one(".company-name a") else ""
    seller = {"name": seller_name, "rating": agg_rating.get("ratingValue"), "url": seller_url}

    serial_numbers = []
    if product_id:
        serial_numbers.append({"type": "SKU", "value": product_id})

    specs = []
    for s_grid in soup.select(".id-grid-cols-2 .id-grid"):
        s_divs = s_grid.find_all("div", recursive=False)
        if len(s_divs) >= 2:
            sk = s_divs[0].get_text().strip()
            sv = s_divs[-1].get_text().strip()
            if sk and sk != sv: specs.append({"key": sk, "value": sv})

    og_url = (soup.find("meta", property="og:url") or {}).get("content", "")

    videos = []
    seen_videos = set()
    def add_video(raw_url):
        if not raw_url: return
        clean = raw_url.strip(" \"'\t\n\r").replace("\\/", "/")
        if not clean: return
        abs_v = clean
        if not clean.startswith(('http://', 'https://')):
            if clean.startswith('//'): abs_v = "https:" + clean
            else:
                if ".com" not in clean and ".net" not in clean:
                    abs_v = "https://www.alibaba.com" + ("/" if not clean.startswith("/") else "") + clean
        
        low_v = abs_v.lower()
        if ".m3u8" in low_v or ".mp4" in low_v:
            if abs_v not in seen_videos:
                seen_videos.add(abs_v)
                videos.append({"url": abs_v})

    def find_vids(item):
        if isinstance(item, dict):
            for k in ["video", "videos", "subjectOf"]:
                val = item.get(k)
                if isinstance(val, list):
                    for entry in val:
                        if isinstance(entry, dict):
                            for uk in ["url", "contentUrl"]:
                                if isinstance(entry.get(uk), str): add_video(entry[uk])
                elif isinstance(val, dict):
                    for uk in ["url", "contentUrl"]:
                        if isinstance(val.get(uk), str): add_video(val[uk])
            for k in ["url", "contentUrl", "embedUrl"]:
                if isinstance(item.get(k), str) and any(ext in item[k].lower() for ext in [".m3u8", ".mp4"]):
                    add_video(item[k])
            for v in item.values(): find_vids(v)
        elif isinstance(item, list):
            for i in item: find_vids(i)
        elif isinstance(item, str):
            if any(ext in item.lower() for ext in [".m3u8", ".mp4"]): add_video(item)

    for script in json_ld_scripts:
        try: find_vids(json.loads(script.get_text()))
        except: continue

    if not videos:
        for script in soup.find_all("script"):
            content = script.get_text()
            if ".m3u8" in content or ".mp4" in content:
                v_matches = re.findall(r'https?[:%](?:\\/\\/|//)[^"\'\s<>]+?\.(?:m3u8|mp4)(?:[^"\'\s<>]*?)', content)
                for m in v_matches: add_video(m)

    return ScrapedData(
        aggregateRating=agg_rating,
        availability=availability,
        brand=brand_name,
        category=category,
        currency=currency,
        description=description,
        features=features,
        images=images,
        name=name,
        preDiscountPrice=None,
        price=price_val,
        productId=product_id,
        reviews=reviews,
        seller=seller,
        serialNumbers=serial_numbers,
        specifications=specs,
        url=og_url,
        videos=videos
    )

def scrape_page(url: str, pipeline: DataPipeline, retries: int = 3) -> None:
    payload = {
        "api_key": API_KEY,
        "url": url,
        "optimize_request": True,
    }
    tries = 0
    success = False
    while tries <= retries and not success:
        try:
            proxy_url = 'https://proxy.scrapeops.io/v1/?' + urlencode(payload)
            response = requests.get(proxy_url, timeout=30)
            if response.status_code == 200:
                soup = BeautifulSoup(response.text, "lxml")
                scraped_data = extract_data(soup)
                if scraped_data:
                    pipeline.add_data(scraped_data)
                    success = True
                else:
                    logger.warning(f"No data extracted from {url}")
            else:
                logger.warning(f"Request failed for {url} with status {response.status_code}")
        except Exception as e:
            logger.error(f"Exception scraping {url}: {e}")
        finally:
            tries += 1
    if not success:
        logger.error(f"Failed to scrape {url} after {retries} retries.")

def concurrent_scraping(urls: List[str], max_threads: int = 1, max_retries: int = 3, output_file: str = None) -> None:
    if output_file is None:
        output_file = generate_output_filename()
    pipeline = DataPipeline(jsonl_filename=output_file)
    with ThreadPoolExecutor(max_workers=max_threads) as executor:
        futures = [executor.submit(scrape_page, url, pipeline, max_retries) for url in urls]
        for future in futures:
            future.result()

if __name__ == "__main__":
    urls = [
        "https://www.alibaba.com/product-detail/Wholesale-for-Second-hand-16-Pro_1601625879878.html?spm=a2700.galleryofferlist.normal_offer.d_title.6c9313a0FXnPT6&priceId=5432287dd1204469b6f05b1ec274af17",
    ]
    logger.info("Starting concurrent scraping...")
    concurrent_scraping(urls, max_threads=1, max_retries=3)
    logger.info("Scraping complete.")