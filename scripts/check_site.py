"""Check the rendered SRA guide before it is published to GitHub Pages."""

from html.parser import HTMLParser
import os
from pathlib import Path
from urllib.parse import quote, unquote, urlsplit


BOOK = Path(__file__).resolve().parents[1] / "book"
SITE = BOOK / "_book"


class PageLinks(HTMLParser):
    """Collect links to pages, images, scripts and stylesheets in one page."""

    def __init__(self):
        super().__init__()
        self.urls = []
        self.language = None
        self.translations = set()

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "html":
            self.language = attrs.get("lang")
        if tag == "a" and attrs.get("hreflang"):
            self.translations.add((attrs["hreflang"], attrs.get("href")))
        attribute = {"a": "href", "img": "src", "script": "src", "link": "href"}.get(tag)
        if attribute:
            url = attrs.get(attribute)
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


def articles(edition):
    return {
        source.relative_to(edition)
        for source in (edition / "content").rglob("*.qmd")
        if not any(part.startswith("_") for part in source.relative_to(edition).parts)
    }


def main():
    if not (SITE / "index.html").is_file():
        raise SystemExit("找不到 book/_book/index.html。请先运行 quarto render book --to html。")

    errors = set()
    paired_sources = articles(BOOK) | articles(BOOK / "zh")
    paired_sources.update(Path(name) for name in ("index.qmd", "operations.qmd", "templates.qmd"))
    for edition in (Path("."), Path("zh")):
        for relative in paired_sources:
            source = edition / relative
            if not (BOOK / source).is_file():
                errors.add(f"缺少对应语言的原稿 book/{source}，请在两种语言下使用相同的文件名")
            elif not (SITE / source.with_suffix(".html")).is_file():
                errors.add(f"book/{source} 未生成网页，请在 book/{edition / '_quarto.yml'} 的 chapters 中登记文章并重新构建")

    pages = sorted(SITE.rglob("*.html"))
    for page in pages:
        links = PageLinks()
        links.feed(page.read_text(encoding="utf-8"))
        links.close()
        relative = page.relative_to(SITE)
        if (BOOK / relative.with_suffix(".qmd")).is_file():
            if relative.parts[0] == "zh":
                language, other_language, counterpart = "zh-Hans", "en", SITE / relative.relative_to("zh")
            else:
                language, other_language, counterpart = "en", "zh-Hans", SITE / "zh" / relative
            href = quote(Path(os.path.relpath(counterpart, start=page.parent)).as_posix())
            if links.language != language or (other_language, href) not in links.translations:
                errors.add(f"{relative} 应使用 {language} 并链接到同篇译文 {href}")
        for url in links.urls:
            problem = link_error(page, url)
            if problem:
                errors.add(f"{page.relative_to(SITE)} — {problem}")

    if errors:
        raise SystemExit("\n".join(sorted(errors)))
    print(f"已检查 {len(pages)} 个网页、站内文件和中英译文链接。")


if __name__ == "__main__":
    main()
