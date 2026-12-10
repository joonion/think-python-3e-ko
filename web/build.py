"""Build the Korean HTML preview from the saved chapter notebooks."""

from pathlib import Path
import re
import shutil

import nbformat
from bs4 import BeautifulSoup
from jinja2 import Environment, FileSystemLoader
from nbconvert import HTMLExporter
from traitlets.config import Config

WEB = Path(__file__).resolve().parent
ROOT = WEB.parent
OUTPUT = ROOT / "_build" / "html"


def unique_heading_links(html):
    page = BeautifulSoup(html, "html.parser")
    reserved = {element["id"] for element in page.select("[id]")}
    seen = set()
    for link in page.select("a.anchor-link"):
        heading = link.parent
        slug = heading["id"]
        if slug in seen:
            suffix = 2
            while f"{slug}-{suffix}" in reserved:
                suffix += 1
            heading["id"] = f"{slug}-{suffix}"
            link["href"] = "#" + heading["id"]
            reserved.add(heading["id"])
        seen.add(slug)
    return str(page)


def main():
    config = Config()
    config.TagRemovePreprocessor.remove_cell_tags = {"remove-cell"}
    config.TagRemovePreprocessor.remove_input_tags = {"remove-input"}
    config.TagRemovePreprocessor.remove_all_outputs_tags = {"remove-output"}
    exporter = HTMLExporter(
        config=config,
        template_name="lab",
        template_file="chapter.html.j2",
        extra_template_paths=[str(WEB)],
        language_code="ko",
        exclude_input_prompt=True,
        exclude_output_prompt=True,
    )
    chapters = {}
    labels = {}
    for path in sorted((ROOT / "soln").glob("chap[0-9][0-9].ipynb")):
        notebook = nbformat.read(path, as_version=4)
        headings = []
        for cell in notebook.cells:
            tags = cell.metadata.get("tags", [])
            if "remove-cell" in tags:
                continue
            if cell.cell_type == "markdown" and cell.source.startswith("# "):
                headings.append(cell.source.splitlines()[0][2:])
            for tag in tags:
                if tag.startswith(("chapter_", "section_")):
                    labels[tag] = f"{path.stem}.html#cell-id={cell.id}"
        number = int(path.stem[4:])
        title = f"{number}장　{headings[0]}" if number else headings[0]
        chapters[path] = (title, notebook)

    (OUTPUT / "chapters").mkdir(parents=True, exist_ok=True)
    shutil.copytree(WEB / "static", OUTPUT / "static", dirs_exist_ok=True)
    for path, (title, notebook) in chapters.items():
        # Resolve the book's tagged section links to nbconvert's cell anchors.
        for cell in notebook.cells:
            if cell.cell_type == "markdown":
                cell.source = re.sub(
                    r"\]\(((?:section|chapter)_\w+)\)",
                    lambda match: f"]({labels[match[1]]})",
                    cell.source,
                )
        notebook.metadata.title = title
        html, _ = exporter.from_notebook_node(notebook)
        (OUTPUT / "chapters" / path.with_suffix(".html").name).write_text(
            unique_heading_links(html), encoding="utf-8"
        )

    env = Environment(loader=FileSystemLoader(WEB), autoescape=True)
    contents = env.get_template("contents.html.j2").render(
        chapters=[(path, title) for path, (title, _) in chapters.items()]
    )
    (OUTPUT / "index.html").write_text(contents, encoding="utf-8")


if __name__ == "__main__":
    main()
