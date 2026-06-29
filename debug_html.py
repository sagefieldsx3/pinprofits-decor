with open('/home/team/shared/affiliate-site/test_single_html.html', 'r') as f:
    html = f.read()
    # print first 500 chars and last 500 chars
    print("--- FIRST 500 ---")
    print(html[:500])
    print("--- LAST 500 ---")
    print(html[-500:])
    # Search for keywords like "robot", "captcha", "security", "prevent"
    for kw in ["robot", "captcha", "security", "prevent", "block", "error", "verification", "check"]:
        if kw in html.lower():
            print(f"Found keyword '{kw}'")
