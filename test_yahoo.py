import urllib.request
import urllib.parse
import re

def search_yahoo(q):
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
    }
    encoded_q = urllib.parse.quote_plus(q)
    req = urllib.request.Request(f'https://search.yahoo.com/search?q={encoded_q}', headers=headers)
    try:
        with urllib.request.urlopen(req) as res:
            html = res.read().decode('utf-8', errors='ignore')
            # Look for ASINs in amazon.com links
            asins = re.findall(r'amazon\.com(?:/[a-zA-Z0-9_-]+)?/dp/([A-Z0-9]{10})', html)
            asins_gp = re.findall(r'amazon\.com(?:/[a-zA-Z0-9_-]+)?/gp/product/([A-Z0-9]{10})', html)
            return list(set(asins + asins_gp))
    except Exception as e:
        print(f"Error for {q}: {e}")
        return []

print("Searching Yahoo for Kitchen Knife Set with Block Amazon...")
asins = search_yahoo("Kitchen Knife Set with Block Amazon")
print("ASINs:", asins)
