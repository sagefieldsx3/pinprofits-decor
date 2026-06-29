import urllib.request
import urllib.parse
import re

def search(q):
    headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}
    data = urllib.parse.urlencode({'q': q}).encode('utf-8')
    req = urllib.request.Request('https://lite.duckduckgo.com/lite/', data=data, headers=headers)
    try:
        with urllib.request.urlopen(req) as res:
            html = res.read().decode('utf-8', errors='ignore')
            # Look for ASIN patterns in any amazon domain link
            # typically /dp/ASIN or /gp/product/ASIN where ASIN is 10 chars starting with B or numbers
            asins = re.findall(r'/dp/([A-Z0-9]{10})', html)
            asins_gp = re.findall(r'/gp/product/([A-Z0-9]{10})', html)
            return list(set(asins + asins_gp))
    except Exception as e:
        print(f"Error searching {q}: {e}")
        return []

products = {
    # Existing
    "pillow": "Boucle Throw Pillow Covers Set of 2 Amazon",
    "wall_art": "Geometric Canvas Wall Art Set of 3 Amazon",
    "lamp": "Ribbed Ceramic Table Lamp with Linen Shade Amazon",
    "rug": "Vintage Distressed Washable Area Rug 5x7 Amazon",
    "shelves": "Rustic Wood Floating Wall Shelves Set of 3 Amazon",
    # Kitchen (at least 3 new products)
    "knife_set": "Kitchen Knife Set with Block Amazon",
    "cutting_board": "Organic Bamboo Cutting Board Set Amazon",
    "spice_rack": "Countertop Spice Rack Organizer with Jars Amazon",
    "mixing_bowls": "Stainless Steel Mixing Bowls Set Amazon",
    # Bedroom (at least 2 new products)
    "duvet_cover": "Washed Cotton Duvet Cover Set Queen Amazon",
    "bedside_table": "Modern Nightstand Bedside Table with Drawer Amazon",
    "sheets": "Luxury Bamboo Bed Sheets Set Queen Amazon",
    # Organization (at least 2 new products)
    "storage_bins": "Fabric Storage Bins Cube Basket Set Amazon",
    "shoe_rack": "3 Tier Wooden Shoe Rack Organizer Amazon",
    "drawer_dividers": "Bamboo Adjustable Drawer Dividers Organizer Amazon"
}

for key, term in products.items():
    print(f"Searching for: {term}...")
    found_asins = search(term)
    if found_asins:
        print(f"  Found ASINs: {found_asins}")
    else:
        # Let's try searching without "Amazon" in the query, but look for amazon links
        print("  Trying without 'Amazon' in query...")
        term_clean = term.replace(" Amazon", "")
        found_asins = search(term_clean + " site:amazon.com")
        print(f"  Found ASINs: {found_asins}")
