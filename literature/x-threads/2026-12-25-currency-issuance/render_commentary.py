"""Sync commentary.md to the static thread without rewriting any post bodies.

With Python-Markdown installed (python3 -m pip install Markdown==3.8.2),
run python3 render_commentary.py from this directory. Use --check for drift.
"""
from itertools import cycle

import argparse
import html
import json
import re
import textwrap
from pathlib import Path

import markdown

SOURCE = Path(__file__).resolve().parent
PAGE = SOURCE.parents[2] / "docs/threads/currency-issuance/index.html"


def render():
    posts = json.loads((SOURCE / "posts.json").read_text())["posts"]
    sections = (SOURCE / "commentary.md").read_text().split("\n## ")[1:]
    sections = [s.strip().split("\n", 1) for s in sections]
    keys = ["framework"]
    for title, _ in sections[1:-2]:
        match = re.fullmatch(r"Post (\d+)(?: — .+)?", title)
        if not match or not 1 <= int(match[1]) <= len(posts):
            raise ValueError(f"Invalid post heading: {title}")
        n = int(match[1])
        keys.append(posts[n - 1]["id"])
    keys.extend(["reasoning", "questions"])
    expected = [p["id"] for p in posts if p["handle"] == "chrisp_intheory"]
    if keys[1:-2] != expected:
        raise ValueError("Expected one note per Chris Paul post, in transcript order")

    def post_link(match):
        # Markdown uses the transcript's numbers. The site uses stable X IDs.
        n = int(match[1])
        if not 1 <= n <= len(posts):
            raise ValueError(f"Missing transcript post {n}")
        return f'href="#post-{posts[n - 1]["id"]}"'

    page = PAGE.read_text()
    for key, (title, body) in zip(keys, sections):
        title = html.escape(title.partition(" — ")[2] if key.isdigit() else title)
        content = markdown.markdown(body, extensions=["tables"])
        content = content.replace('href="../../../docs/', 'href="../../')
        content = re.sub(r'href="README\.md#post-(\d+)"', post_link, content)
        if "<table>" in content:
            # Use the column headings as labels in the narrow-screen layout.
            labels = re.findall(r"<th>(.*?)</th>", content)
            cells = cycle(labels)
            content = re.sub(r"<td>", lambda _: f'<td data-label="{next(cells)}">', content)
        if key == "reasoning":
            block = f'<section class="reasoning-analysis" id="reasoning">\n  <h2>{title}</h2>\n{content}\n</section>'
        elif key == "questions":
            block = f'<section class="open-questions" id="questions">\n  <h2>{title}</h2>\n{content}\n</section>'
        else:
            label = "Chris Paul’s notes" if key == "framework" else "Why I said this"
            subtitle = f" {title}" if title else ""
            block = f'''<details class="commentary" open>
  <summary><span>{label}</span>{subtitle}</summary>
  <div class="explanation">
{textwrap.indent(content, '    ')}
  </div>
</details>'''
        start = f"<!-- commentary:{key} -->"
        end = "<!-- end commentary -->"
        if page.count(start) != 1:
            raise ValueError(f"Missing or duplicate {start}")
        before, after = page.split(start)
        if key.isdigit() and not before.rsplit('<article class="post"', 1)[1].startswith(f' id="post-{key}"'):
            raise ValueError(f"Note {key} belongs to another post")
        indent = before.split("\n")[-1]
        page = before + start + "\n" + textwrap.indent(block, indent) + "\n" + indent + end + after.split(end, 1)[1]
    return page


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    result = render()
    if parser.parse_args().check:
        if PAGE.read_text() != result:
            raise SystemExit("Commentary is out of sync. Run render_commentary.py.")
    else:
        PAGE.write_text(result)
