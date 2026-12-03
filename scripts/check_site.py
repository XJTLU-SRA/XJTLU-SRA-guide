"""Check the rendered SRA guide before it is published to GitHub Pages."""

from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit


BOOK = Path(__file__).resolve().parents[1] / "book"
SITE = BOOK / "_book"


class PageLinks(HTMLParser):
    """Collect links to pages, images, scripts and stylesheets in one page."""

    def __init__(self):
        super().__init__()
        self.urls = []

    def handle_starttag(self, tag, attrs):
        attribute = {"a": "href", "img": "src", "script": "src", "link": "href"}.get(tag)
        if attribute:
            url = dict(attrs).get(attribute)
            if url:
                self.urls.append(url)


def link_error(page, url):
    try:
        parts = urlsplit(url)
    except ValueError:
        return f"网址格式有误：{url}"
    if parts.scheme or parts.netloc or not parts.path:
        return None

    path = unquote(parts.path)
    if path.startswith("/"):
        return f"请把 {url} 改为相对于文章的路径，以便在仓库子目录打开"
    target = (page.parent / path).resolve()
    if target.is_dir():
        target = target / "index.html"
    if SITE not in target.parents or not target.is_file():
        return f"找不到 {url}，请检查文件名、大小写和相对路径"
    return None


def main():
    if not (SITE / "index.html").is_file():
        raise SystemExit("找不到 book/_book/index.html。请先运行 quarto render book --to html。")

    errors = set()
    for source in (BOOK / "content").rglob("*.qmd"):
        if any(part.startswith("_") for part in source.relative_to(BOOK).parts):
            continue  # Quarto uses underscore-prefixed files for partials.
        relative = source.relative_to(BOOK)
        if not (SITE / relative.with_suffix(".html")).is_file():
            errors.add(f"{relative} 未生成网页，请在 book/_quarto.yml 的 chapters 中登记文章并重新构建")

    pages = sorted(SITE.rglob("*.html"))
    for page in pages:
        links = PageLinks()
        links.feed(page.read_text(encoding="utf-8"))
        links.close()
        for url in links.urls:
            problem = link_error(page, url)
            if problem:
                errors.add(f"{page.relative_to(SITE)} — {problem}")

    if errors:
        raise SystemExit("\n".join(sorted(errors)))
    print(f"已检查 {len(pages)} 个网页及其站内文件链接。")


if __name__ == "__main__":
    main()
