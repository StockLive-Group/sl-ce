"""Build the assets served by Cloudflare Pages for NextLot."""

import re
import shutil
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
CSS = ROOT / "css"
OUTPUT = ROOT / "dist"


def stylesheet() -> str:
    entry = (CSS / "content-elements.css").read_text(encoding="utf-8")
    imports = re.sub(r"/\*.*?\*/", "", entry, flags=re.S).splitlines()
    sources = []
    for line in filter(None, map(str.strip, imports)):
        match = re.fullmatch(r'@import url\("([\w.-]+\.css)"\);', line)
        if match is None:
            raise ValueError(f"Expected a local CSS import, found {line!r}")
        sources.append(match[1])
    sources.append("lot-layout.css")
    bundle = "\n\n".join((CSS / source).read_text(encoding="utf-8").strip() for source in sources)
    return bundle.replace('url("../fonts/', 'url("./fonts/') + "\n"


def main() -> None:
    fonts = OUTPUT / "fonts"
    fonts.mkdir(parents=True, exist_ok=True)
    (OUTPUT / "stocklive-content-elements.css").write_text(stylesheet(), encoding="utf-8")
    for filename in ("plus-jakarta-sans.woff2", "OFL.txt"):
        shutil.copyfile(ROOT / "fonts" / filename, fonts / filename)
    (OUTPUT / "_headers").write_text(
        """\
/stocklive-content-elements.css
  Access-Control-Allow-Origin: *
  Cache-Control: public, max-age=0, must-revalidate

/fonts/plus-jakarta-sans.woff2
  Access-Control-Allow-Origin: *
  Cache-Control: public, max-age=0, must-revalidate
""",
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
