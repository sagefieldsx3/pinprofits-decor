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
            print("Length of HTML:", len(html))
            with open('/home/team/shared/affiliate-site/test_single_html.html', 'w') as f:
                f.write(html)
            # Let's find any href containing amazon.com
            links = re.findall(r'href="([^"]*amazon\.com[^"]*)"', html)
            print("Links found:")
            for l in list(set(links))[:10]:
                print(l)
            # Find asins in any amazon url
            asins = re.findall(r'/dp/([A-Z0-9]{10})', html)
            print("ASINs found direct:", set(asins))
    except Exception as e:
        print(f"Error: {e}")

search("Kitchen Knife Set with Block Amazon")
