"""PDF acceptance checks. Failures name a condition and (where relevant) reader."""
from collections import Counter
import json
from pathlib import Path
import re
import subprocess
import sys
import unicodedata

from pdfminer.high_level import extract_pages, extract_text
from pdfminer.layout import LTTextContainer
from pypdf import PdfReader
import pymupdf


def normalize(value):
    return " ".join(unicodedata.normalize("NFKC", value).split())


def words(value):
    return Counter(re.findall(r"\w+", normalize(value)))


def structure(reader):
    tree = reader.root_object["/StructTreeRoot"]
    mapping = tree.get("/RoleMap", {})

    def walk(node):
        node = node.get_object()
        if isinstance(node, list):
            for child in node:
                yield from walk(child)
        elif isinstance(node, dict) and "/S" in node:
            role = node["/S"]
            yield str(mapping.get(role, role))[1:], node.get("/T", "")
            if "/K" in node:
                yield from walk(node["/K"])
    return list(walk(tree["/K"]))


def text_errors(raw, config):
    text = normalize(raw)
    if not text or re.search(r"[\x00\ufffd]|\(cid:\d+\)", text):
        yield "empty or unmapped text"
    for field in config.get("contact", []) + config.get("retain", []):
        if normalize(field) not in text:
            yield f"missing {field!r}"
    start = 0
    for field in config.get("order", []):
        pos = text.find(normalize(field), start)
        if pos == -1:
            yield f"missing or out of order: {field}"
            break
        start = pos + len(normalize(field))
    for anchor, fields in config.get("groups", {}).items():
        pos = text.find(normalize(anchor))
        region = text[pos:pos + config.get("window", 160)]
        for field in fields:
            if normalize(field) not in region:
                yield f"{field!r} not associated with {anchor!r}"


def miner_rows(pdf):
    # pdfminer groups widely spaced dates into separate columns by default.
    for page in extract_pages(pdf):
        lines = [line for box in page if isinstance(box, LTTextContainer) for line in box]
        while lines:
            top = max(line.y0 for line in lines)
            row = [line for line in lines if top - line.y0 < 3]
            yield " ".join(line.get_text().strip() for line in sorted(row, key=lambda l: l.x0))
            lines = [line for line in lines if top - line.y0 >= 3]


def geometry_errors(page):
    # Compare visible ink boxes rather than font line heights, which can overlap.
    boxes = []
    for block in page.get_text("dict")["blocks"]:
        for line in block.get("lines", []):
            for span in line["spans"]:
                if not span["text"].strip():
                    continue
                x, y = span["origin"]
                box = pymupdf.Rect(x, y - .7 * span["size"], span["bbox"][2], y + .12 * span["size"])
                if not page.rect.contains(box):
                    yield f"outside page {page.number + 1}: {span['text']}"
                for previous in boxes:
                    overlap = previous & box
                    if overlap.width > 2 and overlap.height > 2:
                        yield f"possible overlap on page {page.number + 1}: {span['text']}"
                boxes.append(box)


def check(pdf, fixture=None):
    config = json.loads(fixture.read_text()) if fixture else {}
    errors = []
    log = pdf.with_suffix(".log")
    if log.exists():
        errors.extend(re.findall(r"^(?:Overfull |Missing character:|Package tagpdf Warning:).*$",
                                 log.read_text(errors="replace"), re.M))
    reader = PdfReader(pdf)
    root = reader.root_object
    if not root.get("/Lang") or not root["/MarkInfo"]["/Marked"]:
        errors.append("missing language or tagging")
    tags = structure(reader)
    roles = [role for role, _ in tags]
    for role in config.get("roles", ["H1", "H2", "P"]):
        if role not in roles:
            errors.append(f"missing structure role {role}")
    headings = [title for role, title in tags if role in ("H1", "H2")]
    if "headings" in config and headings != config["headings"]:
        errors.append(f"unexpected heading sequence {headings}")
    if "L" in roles and not {"LI", "Lbl", "LBody"}.issubset(roles):
        errors.append("incomplete list structure")
    with pymupdf.open(pdf) as doc:
        for key in ("author", "title"):
            actual = doc.metadata[key]
            if not actual or actual != config.get(key, actual):
                errors.append(f"check PDF {key}")
        pages = config.get("pages")
        if fixture and pdf.stem == fixture.stem + "-editorial":
            pages = config.get("editorial_pages", pages)
        if pages is not None and len(doc) != pages:
            errors.append(f"unexpected page count {len(doc)}")
        if "paper" in config:
            expected = {"a4": (595, 842), "letter": (612, 792)}[config["paper"]]
            if any(tuple(round(v) for v in page.rect[2:]) != expected for page in doc):
                errors.append("wrong paper size")
        links = [l.get("uri") for page in doc for l in page.get_links()]
        for uri in config.get("links", []):
            if uri not in links:
                errors.append(f"missing link {uri}")
        if links and "Link" not in roles:
            errors.append("untagged links")
        for page in doc:
            errors.extend(geometry_errors(page))
        texts = {
            "pymupdf": "\n".join(page.get_text() for page in doc),
            "poppler": subprocess.check_output(["pdftotext", "-layout", str(pdf), "-"]).decode(),
            "pdfminer": "\n".join(miner_rows(pdf)),
        }
    defaults = {"pdfminer": extract_text(pdf),
                "poppler": subprocess.check_output(["pdftotext", str(pdf), "-"]).decode()}
    for name, raw in defaults.items():
        pdf.with_suffix(f".{name}-raw.txt").write_text(raw)
        for msg in text_errors(raw, config):
            print(f"{pdf} {name} default grouping advisory: {msg}")
            if config.get("strict_defaults"):
                errors.append(f"{name} default: {msg}")
    reference = words(texts["pymupdf"])
    if "transcript" in config:
        reference = words((fixture.parent / config["transcript"]).read_text())
    for name, raw in texts.items():
        pdf.with_suffix(f".{name}.txt").write_text(raw)
        errors.extend(f"{name}: {msg}" for msg in text_errors(raw, config))
        missing = reference - words(raw)
        if missing:
            errors.append(f"{name}: missing words {missing.most_common(8)}")
    if errors:
        raise ValueError(f"{pdf}\n" + "\n".join(errors))
    print(f"{pdf} passed ({len(reader.pages)} pages, {len(headings)} headings, "
          f"{len(links)} links, three text readers)")


def visual(pdf, update=False):
    from PIL import Image, ImageChops, ImageFilter, ImageStat
    folder = Path("tests/visual")
    with pymupdf.open(pdf) as doc:
        for i, page in enumerate(doc, 1):
            png = folder / f"{pdf.stem}-{i}.png"
            pix = page.get_pixmap(matrix=pymupdf.Matrix(2, 2))
            current = Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
            if update:
                current.save(png, optimize=True)
                continue
            with Image.open(png) as original:
                if original.size != current.size:
                    raise ValueError(f"Page dimensions changed: {png}")
                blur = ImageFilter.GaussianBlur(1)
                delta = ImageChops.difference(current.filter(blur), original.filter(blur))
                if max(ImageStat.Stat(delta).mean) > .45:
                    delta.save(pdf.with_suffix(f".{i}.diff.png"))
                    raise ValueError(f"Review visual change: {png}")


if __name__ == "__main__":
    check(*(Path(p) for p in sys.argv[1:]))
