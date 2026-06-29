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
        print(f"Error: {e}")
        return ""

def parse_lite_results(content):
    decoded_html = html.unescape(content)
    # Find all result-link class elements or similar
    # lite duckduckgo results contain td and result-link
    results = re.findall(r'href="([^"]+)"[^>]*>(.*?)</a>', decoded_html)
    return results

queries = [
    "Boucle Throw Pillow Covers Set of 2 Amazon",
    "Geometric Canvas Wall Art Set of 3 Amazon",
    "Ribbed Ceramic Table Lamp with Linen Shade Amazon",
    "Vintage Distressed Washable Area Rug 5x7 Amazon",
    "Rustic Wood Floating Wall Shelves Set of 3 Amazon"
]

for q in queries:
    print(f"\n===== RESULTS FOR: {q} =====")
    content = search_ddg_lite(q)
    results = parse_lite_results(content)
    # Print the first 15 results
    count = 0
    for url, text in results:
        if 'amazon.com' in url or 'amzn' in url:
            print(f"Text: {text.strip()}\nLink: {url}\n")
            count += 1
            if count >= 10:
                break
