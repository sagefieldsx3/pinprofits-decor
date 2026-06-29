import urllib.request
import urllib.parse
import re

def search_ddg_lite(query):
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
    }
    data = urllib.parse.urlencode({'q': query}).encode('utf-8')
    req = urllib.request.Request('https://lite.duckduckgo.com/lite/', data=data, headers=headers)
    try:
        with urllib.request.urlopen(req) as response:
            return response.read().decode('utf-8', errors='ignore')
    except Exception as e:
        return str(e)

queries = [
    "Boucle Throw Pillow Covers Set of 2 Amazon",
    "Geometric Canvas Wall Art Set of 3 Amazon",
    "Ribbed Ceramic Table Lamp with Linen Shade Amazon",
    "Vintage Distressed Washable Area Rug 5x7 Amazon",
    "Rustic Wood Floating Wall Shelves Set of 3 Amazon"
]

for q in queries:
    print(f"\n===== {q} =====")
    content = search_ddg_lite(q)
    # Find all matches for amazon.com URLs
    matches = re.findall(r'https?://[^"\s]*amazon\.com[^"\s]*', content)
    for m in list(set(matches))[:10]:
        print(m)
