"""Review and export a specific document against a private approved PDF."""
import argparse
import difflib
import hashlib
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

import pymupdf
from PIL import Image

from checks import check


def snapshot(doc):
    rows = [f"{key}: {doc.metadata[key]}" for key in ("title", "author", "subject", "keywords")]
    for page in doc:
        rows.append(f"Page {page.number + 1} {page.rect}")
        rows.extend(page.get_text().splitlines())
        for link in page.get_links():
            rows.append(str({k: v for k, v in link.items() if k not in ("xref", "id")}))
    return rows


def raster(page):
    pix = page.get_pixmap(matrix=pymupdf.Matrix(1.5, 1.5))
    return Image.frombytes("RGB", (pix.width, pix.height), pix.samples)


def compare(reference, candidate, folder):
    folder.mkdir(parents=True, exist_ok=True)
    for stale in folder.glob("comparison-*.png"):
        if stale.stem.removeprefix("comparison-").isdigit():
            stale.unlink()
    with pymupdf.open(reference) as old, pymupdf.open(candidate) as new:
        delta = list(difflib.unified_diff(snapshot(old), snapshot(new),
                                         "approved", "candidate", lineterm=""))
        (folder / "changes.diff").write_text("\n".join(delta))
        changed = []
        for i in range(max(len(old), len(new))):
            a = raster(old[i]) if i < len(old) else None
            b = raster(new[i]) if i < len(new) else None
            if a != b:
                changed.append(i + 1)
            width, height = map(max, zip(*(im.size for im in (a, b) if im)))
            pair = Image.new("RGB", (2 * width + 8, height), "#dddddd")
            if a:
                pair.paste(a)
            if b:
                pair.paste(b, (width + 8, 0))
            pair.save(folder / f"comparison-{i+1}.png")
    print(f"Text, links or metadata changed: {bool(delta)}. Visually changed pages: {changed}")
    return not delta and not changed


def review(action, doc, config=None, approval=None):
    doc = doc.resolve().relative_to(Path.cwd())
    if doc.suffix != ".tex":
        raise ValueError("Expected a .tex file inside the project")
    key = doc.with_suffix("")
    baseline = Path("local/baselines") / key
    folder = Path("build/personal") / key
    folder.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory() as tmp:
        for _ in range(2):
            result = subprocess.run(["lualatex", "-no-shell-escape", "-interaction=nonstopmode",
                            "-halt-on-error", f"-output-directory={tmp}", str(doc)],
                           stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
            if result.returncode:
                log = folder / "compile.txt"
                log.write_bytes(result.stdout)
                raise ValueError(f"Compilation failed. See {log}")
        for ext in (".pdf", ".log"):
            (folder / ("candidate" + ext)).write_bytes((Path(tmp) / (doc.stem + ext)).read_bytes())
    pdf = folder / "candidate.pdf"
    # LuaLaTeX timestamps vary between builds. Bind approval to the saved preview.
    pointer = baseline / "current"
    match = False
    if pointer.exists():
        token = pointer.read_text().strip()
        ref = baseline / (token + ".pdf")
        if hashlib.sha256(ref.read_bytes()).hexdigest() != token:
            raise ValueError("Approved PDF failed its integrity check")
        match = compare(ref, pdf, folder)
    check(pdf, config)
    if action == "personal-release":
        if not match:
            raise ValueError("No matching approval. Inspect the candidate and differences.")
        dest = Path("exports") / key / ref.name
        dest.parent.mkdir(parents=True, exist_ok=True)
        save(dest, ref.read_bytes())
        print("Verified export:", dest)
    elif action == "personal-approve":
        preview = folder / "reviewed.pdf"
        if not approval or not preview.exists() or hashlib.sha256(preview.read_bytes()).hexdigest() != approval:
            raise ValueError("Run personal-compare and provide its APPROVE value")
        if not compare(preview, pdf, folder / "approval-check"):
            raise ValueError("Source changed since preview. Review again.")
        baseline.mkdir(parents=True, exist_ok=True)
        save(baseline / (approval + ".pdf"), preview.read_bytes())
        temp = baseline / "current.tmp"
        temp.write_text(approval + "\n")
        temp.replace(pointer)
        print("Approved:", key)
    else:
        preview = folder / "reviewed.pdf"
        preview.write_bytes(pdf.read_bytes())
        print("Review:", preview, "APPROVE=" + hashlib.sha256(preview.read_bytes()).hexdigest())


def save(path, data):
    if path.exists() and path.read_bytes() == data:
        return
    with path.open("xb") as stream:
        stream.write(data)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("action", choices=["personal-compare", "personal-approve", "personal-release"])
    parser.add_argument("doc", type=Path)
    parser.add_argument("--config", type=Path)
    parser.add_argument("--approve")
    args = parser.parse_args()
    try:
        review(args.action, args.doc, args.config, args.approve)
    except (OSError, ValueError, subprocess.CalledProcessError) as exc:
        parser.error(str(exc))
