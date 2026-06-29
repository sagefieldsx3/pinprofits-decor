import re

with open('/home/team/shared/affiliate-site/test_single_html.html', 'r') as f:
    html = f.read()
    hrefs = re.findall(r'href="([^"]+)"', html)
    print("Total hrefs:", len(hrefs))
    for h in list(set(hrefs))[:40]:
        print(h)
