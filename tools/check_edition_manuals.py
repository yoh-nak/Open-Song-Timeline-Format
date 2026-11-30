#!/usr/bin/env python3
"""Check local inline Markdown and image destinations in a materialized reader source tree."""
from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlsplit


def check(root: Path) -> None:
    guides = ["docs/SPECIFICATION.md", "examples/README.md", "spec/6.0/SPECIFICATION.md", "sdk/README.md", "sdk/API_REFERENCE.md",
              "sdk/DEVELOPER_GUIDE.ja.md", "docs/AI_DEVELOPMENT_GUIDE.ja.md",
              "reference/ostf-5.4.0/docs/SPECIFICATION.md"]
    pending = [root / path for path in guides] + list((root / "examples/sdk").glob("*.md"))
    visited = set()
    destinations = set()
    for page in pending:
        if page in visited:
            continue
        visited.add(page)
        fenced = False
        for number, line in enumerate(page.read_text(encoding="utf-8").splitlines(), 1):
            if line.lstrip().startswith("```"):
                fenced = not fenced
                continue
            if fenced:
                continue
            for target in re.findall(r"\]\(([^ )]+)\)", line):
                url = urlsplit(target)
                if url.scheme or url.netloc or not url.path:
                    continue
                path = (page.parent / unquote(url.path)).resolve()
                if not path.is_relative_to(root) or not path.exists():
                    raise ValueError(f"{page.relative_to(root)}:{number}: missing local destination {target}")
                destinations.add(path)
                if path.suffix.lower() == ".md" and path not in visited:
                    pending.append(path)
    print(f"Verified local links from {len(visited)} manuals and examples to {len(destinations)} destinations.")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Usage: python tools/check_edition_manuals.py MATERIALIZED_SOURCE_DIRECTORY")
    check(Path(sys.argv[1]).resolve())
