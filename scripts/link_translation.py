"""Quarto post-render hook: point the navbar at each page's translated edition."""

import os
from pathlib import Path
import re
import sys
from urllib.parse import quote


def main(edition):
    output = Path(os.environ["QUARTO_PROJECT_OUTPUT_DIR"]).resolve()
    other_output, other_lang = {
        "en": (output / "zh", "zh-Hans"),
        "zh": (output.parent, "en"),
    }[edition]

    # Quarto qualifies the fragment in the navbar relative to each chapter.
    placeholder = re.compile(r'href="[^"#]*#sra-translation"')
    for filename in os.environ["QUARTO_PROJECT_OUTPUT_FILES"].splitlines():
        page = Path(filename).resolve()
        if page.suffix != ".html":
            continue
        counterpart = other_output / page.relative_to(output)
        href = quote(Path(os.path.relpath(counterpart, start=page.parent)).as_posix())
        link = f'href="{href}" hreflang="{other_lang}" lang="{other_lang}"'
        html = page.read_text(encoding="utf-8")
        updated, count = placeholder.subn(lambda _: link, html)
        if count:
            page.write_text(updated, encoding="utf-8")
        elif link not in html:
            raise SystemExit(f"{page.name}: missing #sra-translation link in the navbar.")


if __name__ == "__main__":
    main(sys.argv[1])
