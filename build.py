import pathlib, re, sys

writing = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "../writing")
readme = pathlib.Path(__file__).with_name("README.md")


def parse(path):
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    title = next(l[2:].strip() for l in lines if l.startswith("# "))
    venue, _, year = next(l[3:].strip() for l in lines if l.startswith("## ")).rpartition(" - ")
    urls = text.split("## Urls", 1)[1] if "## Urls" in text else ""
    links = re.findall(r"\[([^\]]+)\]\((https?://[^)]+)\)", urls)
    return {"title": title.rstrip("."), "venue": venue.strip(), "year": year.strip(), "links": links}


def item(t):
    links = " · ".join(f"[{n.lower()}]({u})" for n, u in t["links"])
    return f'- **{t["title"]}**, {t["venue"]} {t["year"]}{" · " + links if links else ""}'


talks = sorted((parse(f) for f in writing.glob("talks/*.md")), key=lambda t: (t["year"], t["title"]), reverse=True)
block = "\n".join(["<!-- talks:start -->", *map(item, talks), "<!-- talks:end -->"])
src = readme.read_text(encoding="utf-8")
readme.write_text(re.sub(r"<!-- talks:start -->.*?<!-- talks:end -->", lambda _: block, src, flags=re.S), encoding="utf-8")
print(f"{len(talks)} talks")
