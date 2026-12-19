"""Private, local application drafts and submission records."""
import argparse
import csv
from datetime import date
import hashlib
import json
from pathlib import Path
import re
import shutil
from tempfile import TemporaryDirectory

from vitae import SHARED, compile_tex

ROOT = Path("applications")
TRACKER = ROOT / "tracker.csv"
FIELDS = ("id", "company", "role", "url", "variant", "created", "submitted", "stage",
          "outcome", "notes", "pdf", "source", "integrity")


def update(row):
    rows = []
    if TRACKER.exists():
        with TRACKER.open(newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            if reader.fieldnames != list(FIELDS):
                raise ValueError("Unexpected tracker columns")
            rows = list(reader)
    matches = [old for old in rows if old["id"] == row["id"]]
    if "created" in row:
        if matches:
            raise ValueError("ID already tracked")
        rows.append(row)
    elif set(row) <= {"id", "stage", "outcome", "notes", "submitted"}:
        if len(matches) != 1:
            raise ValueError("Expected one tracked application")
        matches[0].update(row)
    else:
        if len(matches) != 1 or matches[0]["integrity"]:
            raise ValueError("Expected one unsealed draft")
        matches[0].update(row)
    temp = TRACKER.with_suffix(".csv.tmp")
    with temp.open("x", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)
    temp.replace(TRACKER)


def draft(args, folder):
    sources = {"main.tex": args.doc, **{name: Path(name) for name in SHARED}}
    for path in args.include:
        if path.is_absolute() or ".." in path.parts or str(path) in sources:
            raise ValueError(f"Use a distinct relative include path: {path}")
        sources[str(path)] = path
    # Follow only literal modular inputs, never the entire content library.
    pending = [args.doc, *args.include]
    while pending:
        doc = pending.pop()
        if doc.suffix != ".tex" or not doc.is_file():
            continue
        for line in doc.read_text().splitlines():
            match = re.fullmatch(r"\s*\\input\{((?:content|template)/[\w./-]+)\}\s*(?:%.*)?", line)
            if not match:
                continue
            path = Path(match[1])
            if not path.suffix:
                path = path.with_suffix(".tex")
            if (".." in path.parts or path.suffix != ".tex"
                    or path.resolve() != Path.cwd() / path):
                raise ValueError(f"Unsafe modular input: {path}")
            if str(path) not in sources:
                sources[str(path)] = path
                pending.append(path)
    if not all(path.is_file() for path in sources.values()):
        raise ValueError("Missing source or include")
    folder.mkdir(parents=True)
    for name, path in sources.items():
        dest = folder / "draft" / name
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(path, dest)
    update(dict(id=args.id, company=args.company, role=args.role, url=args.url,
                variant=str(args.doc), created=date.today(), stage="draft", notes=args.notes))
    print(folder / "draft/main.tex")


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def manifest(folder):
    paths = [folder / "submitted.pdf", *(folder / "source").rglob("*")]
    if any(p.is_symlink() for p in paths):
        raise ValueError("Linked files cannot be sealed")
    return {str(p.relative_to(folder)): digest(p) for p in paths if p.is_file()}


def freeze(folder):
    dest = folder / "submission"
    draft_dir = folder / "draft"
    if dest.exists() or not draft_dir.is_dir():
        raise ValueError("Use a fresh draft for each submission")
    with TemporaryDirectory() as temp:
        root = Path(temp)
        package = root / "submission"
        for path in draft_dir.rglob("*"):
            if path.is_symlink():
                raise ValueError("Include files directly instead of symlinks")
            if path.is_file() and (path.suffix in (".tex", ".cls", ".sty") or path.name == "LICENSE"):
                target = package / "source" / path.relative_to(draft_dir)
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(path, target)
        work = root / "compile"
        shutil.copytree(package / "source", work)
        shutil.copyfile(compile_tex(work), package / "submitted.pdf")
        record = package / "sha256.json"
        record.write_text(json.dumps(manifest(package), sort_keys=True, indent=2) + "\n")
        shutil.copytree(package, dest)
        update(dict(id=folder.name, stage="ready", pdf=str(dest / "submitted.pdf"),
                    source=str(dest / "source"), integrity=digest(record)))
    print(dest / "submitted.pdf")


def verify(folder):
    package = folder / "submission"
    record = package / "sha256.json"
    with TRACKER.open(newline="", encoding="utf-8") as file:
        rows = [r for r in csv.DictReader(file) if r["id"] == folder.name]
    if (len(rows) != 1 or rows[0]["integrity"] != digest(record)
            or manifest(package) != json.loads(record.read_text())):
        raise ValueError("Submission or integrity record changed")
    print("Verified", package)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    actions = parser.add_subparsers(dest="action", required=True)
    start = actions.add_parser("draft")
    start.add_argument("--company", required=True)
    start.add_argument("--role", required=True)
    start.add_argument("--url", default="")
    start.add_argument("--notes", default="")
    start.add_argument("--doc", type=Path, default=Path("main.tex"))
    start.add_argument("--include", type=Path, action="append", default=[])
    edit = actions.add_parser("update")
    for field in ("stage", "outcome", "notes"):
        edit.add_argument("--" + field)
    edit.add_argument("--submitted", type=date.fromisoformat)
    for command in (start, edit, actions.add_parser("freeze"), actions.add_parser("verify")):
        command.add_argument("id")
    args = parser.parse_args()
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]*", args.id):
        parser.error("Use letters, digits, hyphens and underscores for the ID")
    folder = ROOT / args.id
    if args.action == "draft":
        draft(args, folder)
    elif args.action == "update":
        fields = {k: v for k, v in vars(args).items() if k != "action" and v is not None}
        if len(fields) == 1:
            parser.error("Specify a stage, outcome, submission date or notes")
        update(fields)
        print("Updated", args.id)
    elif args.action == "freeze":
        freeze(folder)
    else:
        verify(folder)
