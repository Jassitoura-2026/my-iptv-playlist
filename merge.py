import sys, urllib.request

BASE = "https://iptv-org.github.io/iptv/languages/"

def read(src):
    if src.startswith("http"):
        with urllib.request.urlopen(src, timeout=60) as r:
            return r.read().decode("utf-8-sig")
    with open(src, encoding="utf-8-sig") as f:
        return f.read()

# पहले हिंदी, फिर पंजाबी
sources = sys.argv[1:] or [BASE + "hin.m3u", BASE + "pan.m3u"]
out, seen = ["#EXTM3U"], set()

for src in sources:
    block, count = [], 0
    for line in read(src).splitlines():
        line = line.strip()
        if line.startswith("#EXTINF"):
            block = [line]
        elif line.startswith("#") and block:
            block.append(line)
        elif line and block:
            if line not in seen:
                seen.add(line)
                out += block + [line]
                count += 1
            block = []
    if not count and not seen:
        sys.exit("कोई चैनल नहीं मिला: " + src)
    print(src, "->", count, "चैनल")

with open("combined_hin_pan.m3u", "w", encoding="utf-8", newline="\n") as f:
    f.write("\n".join(out) + "\n")
print("कुल:", len(seen))
