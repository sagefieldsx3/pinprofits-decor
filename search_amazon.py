import urllib.request
import urllib.parse
import re
import html

def search_ddg_lite(query):
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
    }
    data = urllib.parse.urlencode({'q': query}).encode('utf-8')
    req = urllib.request.Request('https://lite.duckduckgo.com/lite/', data=data, headers=headers)
    try:
        with urllib.request.urlopen(req) as response:
            body = response.read().decode('utf-8', errors='ignore')
            return body
    except Exception as e:
        print(f"Error searching for '{query}': {e}")
        return ""

def extract_amazon_urls(html_content):
    # Find links like https://www.amazon.com/dp/ASIN or with product name
    # We can search for hrefs that contain amazon.com
    # In lite ddg, links are like: <a rel="nofollow" href="...url...">Text</a>
    # Let's decode html entities
    decoded_html = html.unescape(html_content)
    
    # Extract links
    urls = re.findall(r'href="([^"]+)"', decoded_html)
    amazon_urls = []
    for url in urls:
        # If it's a redirect or direct amazon link
        if 'amazon.com' in url:
            # Clean up tracking params
            # Standard product link pattern: /dp/ASIN or /gp/product/ASIN
            match = re.search(r'/dp/([A-Z0-9]{10})', url)
            if match:
                asin = match.group(1)
                amazon_url = f"https://www.amazon.com/dp/{asin}"
                if amazon_url not in amazon_urls:
                    amazon_urls.append((amazon_url, asin))
            else:
                match_gp = re.search(r'/gp/product/([A-Z0-9]{10})', url)
                if match_gp:
                    asin = match_gp.group(1)
                    amazon_url = f"https://www.amazon.com/dp/{asin}"
                    if amazon_url not in amazon_urls:
                        amazon_urls.append((amazon_url, asin))
    return amazon_urls

products_to_search = [
    "Boucle Throw Pillow Covers Set of 2 Amazon",
    "Geometric Canvas Wall Art Set of 3 Amazon",
    "Ribbed Ceramic Table Lamp with Linen Shade Amazon",
    "Vintage Distressed Washable Area Rug 5x7 Amazon",
    "Rustic Wood Floating Wall Shelves Set of 3 Amazon"
]

for p in products_to_search:
    print(f"\n--- Searching for: {p} ---")
    content = search_ddg_lite(p)
    urls = extract_amazon_urls(content)
    if urls:
        for u, asin in urls[:5]:
            print(f"URL: {u} | ASIN: {asin}")
    else:
        print("No Amazon URLs with ASIN found. Raw links:")
        # let's look for any amazon links
        links = re.findall(r'href="([^"]*amazon\.com[^"]*)"', content)
        for l in list(set(links))[:5]:
            print(l)
