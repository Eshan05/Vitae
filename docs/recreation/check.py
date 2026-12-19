"""Compare the fictional PDF with the actual Vitae build and render README images."""
from pathlib import Path
from unicodedata import normalize

import pymupdf as pdf


def inspect(path):
    with pdf.open(path) as doc:
        if len(doc) != 1 or doc[0].rect != pdf.Rect(0, 0, 612, 792):
            raise ValueError(f"Expected one Letter page in {path}")
        page = doc[0]
        text = normalize("NFKC", page.get_text()).split()
        links = sorted(link["uri"] for link in page.get_links())
        rows = sorted({round(span["origin"][1], 1)
                       for block in page.get_text("dict")["blocks"]
                       for line in block.get("lines", [])
                       for span in line["spans"] if span["text"].strip()})
        return text, links, rows, page.get_pixmap(matrix=pdf.Matrix(2, 2))


folder = Path(__file__).parent
a, b, y, before = inspect(folder / "original.pdf")
c, d, z, after = inspect("build/iris.pdf")
if a != c or b != d:
    raise ValueError("Wording or link destinations differ")
if len(y) != len(z) or max(abs(i - j) for i, j in zip(y, z)) > 1:
    raise ValueError("Check line breaks and baseline positions")
print(f"Matched {len(a)} tokens, {len(b)} links and {len(y)} line positions")
before.save(folder / "before.png")
after.save(folder / "after.png")
