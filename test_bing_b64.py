import urllib.request
import urllib.parse
import re
import base64

def search_bing(q):
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
    }
    encoded_q = urllib.parse.quote_plus(q)
    req = urllib.request.Request(f'https://www.bing.com/search?q={encoded_q}', headers=headers)
    try:
        with urllib.request.urlopen(req) as res:
            html = res.read().decode('utf-8', errors='ignore')
            # Let's find all bing ck/a redirect links
            ck_links = re.findall(r'href="https://www\.bing\.com/ck/a\?[^"]+u=([^"&]+)', html)
            asins = []
            for u in ck_links:
                try:
                    # Bing base64 URLs usually start with 'a1' or 'a0'. We strip the first two characters.
                    encoded_part = u[2:]
                    # Add padding if necessary
                    padding_needed = 4 - (len(encoded_part) % 4)
                    if padding_needed != 4:
                        encoded_part += "=" * padding_needed
                    decoded_url = base64.b64decode(encoded_part).decode('utf-8', errors='ignore')
                    if 'amazon.com' in decoded_url:
                        # Extract ASIN
                        match = re.search(r'/dp/([A-Z0-9]{10})', decoded_url)
                        if match:
                            asins.append(match.group(1))
                        else:
                            match_gp = re.search(r'/gp/product/([A-Z0-9]{10})', decoded_url)
                            if match_gp:
                                asins.append(match_gp.group(1))
                except Exception as b64_err:
                    pass
            return list(set(asins))
    except Exception as e:
        print(f"Error for {q}: {e}")
        return []

print("Searching Bing for Cuisinart Knife Set block Amazon...")
asins = search_bing("Cuisinart Knife Set block Amazon")
print("ASINs:", asins)
