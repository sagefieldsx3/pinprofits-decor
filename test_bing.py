import urllib.request
import urllib.parse
import re

def search_bing(q):
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
    }
    encoded_q = urllib.parse.quote_plus(q)
    req = urllib.request.Request(f'https://www.bing.com/search?q={encoded_q}', headers=headers)
    try:
        with urllib.request.urlopen(req) as res:
            html = res.read().decode('utf-8', errors='ignore')
            # Find asins in any amazon url
            # e.g. /dp/B00004S9GP or /gp/product/B00004S9GP
            asins = re.findall(r'/dp/([A-Z0-9]{10})', html)
            asins_gp = re.findall(r'/gp/product/([A-Z0-9]{10})', html)
            return list(set(asins + asins_gp))
    except Exception as e:
        print(f"Error for {q}: {e}")
        return []

print("Searching Bing for Cuisinart Knife Set block Amazon...")
asins = search_bing("Cuisinart Knife Set block Amazon")
print("ASINs:", asins)
