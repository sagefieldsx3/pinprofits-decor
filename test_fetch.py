import urllib.request
import urllib.parse

headers = {'User-Agent': 'Mozilla/5.0'}
data = urllib.parse.urlencode({'q': 'Boucle Throw Pillow Covers Set of 2 Amazon'}).encode('utf-8')
req = urllib.request.Request('https://lite.duckduckgo.com/lite/', data=data, headers=headers)
with urllib.request.urlopen(req) as res:
    html_content = res.read().decode('utf-8', errors='ignore')
    print("Length of HTML:", len(html_content))
    with open('/home/team/shared/affiliate-site/test_html.html', 'w') as f:
        f.write(html_content)
