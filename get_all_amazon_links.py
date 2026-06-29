import urllib.request
import urllib.parse
import re

def search(q):
    headers = {'User-Agent': 'Mozilla/5.0'}
    data = urllib.parse.urlencode({'q': q}).encode('utf-8')
    req = urllib.request.Request('https://lite.duckduckgo.com/lite/', data=data, headers=headers)
    try:
        with urllib.request.urlopen(req) as res:
            html = res.read().decode('utf-8', errors='ignore')
            # Let's find any href containing amazon.com
            links = re.findall(r'href="([^"]*amazon\.com[^"]*)"', html)
            return links
    except Exception as e:
        return [str(e)]

terms = [
    "Boucle Throw Pillow Covers Set of 2 Amazon",
    "Geometric Canvas Wall Art Set of 3 Amazon",
    "Ribbed Ceramic Table Lamp with Linen Shade Amazon",
    "Vintage Distressed Washable Area Rug 5x7 Amazon",
    "Rustic Wood Floating Wall Shelves Set of 3 Amazon"
]

for t in terms:
    print(f"\n--- {t} ---")
    links = search(t)
    for l in list(set(links))[:10]:
        print(l)
