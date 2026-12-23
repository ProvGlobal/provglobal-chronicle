"""Build the website files. Usage: python3 make_site.py page.html chronicle

page.html is the full Chronicle page. Writes chronicle/index.html, plus a
chronicle/YYYY-MM-DD.html for every edition on the page that has none yet.
Existing dated files are never changed.
"""
import os, re, sys

src, out = sys.argv[1:3]
s = open(src, encoding="utf-8").read()
assert s.lstrip().startswith("<!DOCTYPE html>") and s.rstrip().endswith("</html>"), "page is incomplete"
HOME = '<a href="/">ProvGlobal home</a>'
ARCH = '<a href="/chronicle/archive.php">Archive</a>'
NAV = re.compile(r'(<nav id="nav"[^>]*>)(.*?)</nav>', re.S)
assert len(NAV.findall(s)) == 1, "expected one edition menu"

s = s.replace('<meta name="claude:search"', '<meta name="description"')
s = NAV.sub(lambda k: k[1] + HOME + ARCH + k[2].replace(HOME, "").replace(ARCH, "") + "</nav>", s)

eds = re.findall(r'(<article class="ed" id="d-(\d{4}-\d\d-\d\d)">.*?</article>)', s, re.S)
assert eds, "no editions found"
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "index.html"), "w", encoding="utf-8") as f:
    f.write(s)
for art, day in eds:
    path = os.path.join(out, day + ".html")
    if os.path.exists(path):
        continue
    head = re.search(r"<h2[^>]*>(.*?)</h2>", art, re.S)[1]
    one = NAV.sub(lambda k: k[1] + HOME + '<a href="/chronicle/">Latest edition</a>' + ARCH + "</nav>", s)
    one = re.sub(r'(<main class="w">).*?(</main>)', lambda k: k[1] + "\n" + art + "\n" + k[2], one, flags=re.S)
    one = re.sub(r"<title>.*?</title>", lambda k: "<title>%s | The ProvGlobal AI Chronicle</title>" % head, one, count=1, flags=re.S)
    with open(path, "w", encoding="utf-8") as f:
        f.write(one)
    print("added", path)
print("latest edition:", eds[0][1])
