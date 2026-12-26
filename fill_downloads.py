# fill_downloads.py: writes each download's size and sha256 into the page, from the release's own files.
# The page marks the cells with data-size="<file>" and data-sha256="<file>"; each <file> must be found, by its name, in
# the folder given, or be given with --as <file>=<path> (a file under another name, as before the release is made).
# The page is written again only when every marked file was found; it prints each file's size and sha256.
# Usage: python3 -I fill_downloads.py <index.html> <folder> [--as NAME=PATH ...]
import hashlib, os, re, sys

page, folder = sys.argv[1], sys.argv[2]
alias = {}
args = sys.argv[3:]
while args:
    if args[0] == "--as" and len(args) > 1:
        k, v = args[1].split("=", 1)
        alias[k] = v
        args = args[2:]
    else:
        sys.exit("usage: fill_downloads.py <index.html> <folder> [--as NAME=PATH ...]")
s = open(page, encoding="utf-8").read()
names = sorted(set(re.findall(r'data-(?:size|sha256)="([^"]+)"', s)))
if not names:
    sys.exit("no marked cell in " + page)
facts = {}
for n in names:
    path = alias.get(n, os.path.join(folder, n))
    if not os.path.isfile(path):
        sys.exit("not found: " + n + " (" + path + ")")
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    size = os.path.getsize(path)
    facts[n] = (size, h.hexdigest())


def human(n):
    return "%.1f MB" % (n / 1e6) if n >= 1e6 else "%.1f kB" % (n / 1e3)


s = re.sub(r'(<td class="n" data-size="([^"]+)">)[^<]*(</td>)',
           lambda m: m.group(1) + human(facts[m.group(2)][0]) + m.group(3), s)
s = re.sub(r'(<code class="h" data-sha256="([^"]+)">)[^<]*(</code>)',
           lambda m: m.group(1) + facts[m.group(2)][1] + m.group(3), s)
open(page, "w", encoding="utf-8").write(s)
for n in names:
    print("%s  %d B (%s)  sha256 %s" % (n, facts[n][0], human(facts[n][0]), facts[n][1]))
