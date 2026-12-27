"""Tell IndexNow (Bing and others) about pages changed since yesterday."""
import datetime
import json
import pathlib
import re
import urllib.request

HOST = "chunhaoto.com"
key = next(p.stem for p in pathlib.Path(".").glob("*.txt") if re.fullmatch(r"[0-9a-f]{32}", p.stem))
yesterday = (datetime.datetime.now(datetime.timezone.utc) - datetime.timedelta(days=1)).strftime("%Y-%m-%d")

with urllib.request.urlopen(f"https://{HOST}/sitemap.xml") as r:
    sitemap = r.read().decode()
urls = [u for u, day in re.findall(r"<loc>(.*?)</loc><lastmod>(.*?)</lastmod>", sitemap) if day >= yesterday]

if not urls:
    print("No recently changed pages.")
else:
    body = json.dumps({"host": HOST, "key": key, "urlList": urls}).encode()
    request = urllib.request.Request("https://api.indexnow.org/indexnow", data=body,
                                     headers={"Content-Type": "application/json; charset=utf-8"})
    with urllib.request.urlopen(request) as r:
        print(r.status, *urls, sep="\n")
