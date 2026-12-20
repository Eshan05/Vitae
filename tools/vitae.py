"""Optional workflows. All paths are relative to the checkout root."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
from urllib.parse import urlencode, urlsplit
import zipfile

EXAMPLES = ("undergraduate", "projects", "research-intern", "professional", "progression",
            "leadership", "masters", "early-career", "academic")
STYLES = ("classic", "editorial")
MODULES = ('template/packages.tex', 'template/formatting.tex', 'template/commands.tex')
SHARED = ("LICENSE", "vitae.cls", *MODULES, "template/styles/classic.tex", "template/styles/editorial.tex")
PUBLIC = (*SHARED, *(f"examples/{name}.tex" for name in EXAMPLES))
MANIFEST = Path("tests/fixtures/public.json")
DIST = Path("dist")
BUILD = Path("build")


def public_files():
    expected = json.loads(MANIFEST.read_text())
    files = {}
    for name in PUBLIC:
        path = Path(name)
        if path.resolve() != Path.cwd() / name:
            raise ValueError(f"Refusing linked public input {name}")
        data = path.read_bytes()
        if hashlib.sha256(data).hexdigest() != expected.get(name):
            raise ValueError(f"Review changed public source before packaging: {name}")
        files[name] = data
    return files


CLASS = re.compile(r"^[ \t]*\\documentclass(?:\[([^]]*)\])?\{vitae\}", re.M)
STYLE = re.compile(r"(?:^|,)\s*style\s*=\s*(classic|editorial)\s*(?=,|$)")


def class_options(source):
    declaration = CLASS.search(source)
    if not declaration:
        raise ValueError("Expected a literal Vitae document class declaration")
    return declaration, declaration[1] or ""


def styled(source, style):
    declaration, options = class_options(source)
    match = STYLE.search(options)
    if match:
        options = options[:match.start(1)] + style + options[match.end(1):]
    else:
        options = f"style={style}" + ("," + options if options else "")
    return (source[:declaration.start()] + r"\documentclass[" + options + "]{vitae}"
            + source[declaration.end():])


def standalone(files):
    """Inline the class as ordinary preamble code. No filecontents or local inputs."""
    source = files["main.tex"].decode()
    cls = files["vitae.cls"].decode().split(r"\ExplSyntaxOn", 1)[1]
    match, options = class_options(source)
    cls = cls.replace(r"\ProcessKeyOptions[ vitae ]",
                      r"\exp_args:NnV \keys_set:nn {vitae} \VitaeOptions")
    cls = cls.replace(r"\LoadClass", r"\documentclass")
    for module in MODULES:
        cls = cls.replace(r"\input{" + module + "}", files[module].decode())
    classic, editorial = (files[f"template/styles/{s}.tex"].decode() for s in STYLES)
    styles = "\\def\\vtClassic{classic}\n\\ifx\\vtStyle\\vtClassic\n" + classic
    styles += "\\else\n" + editorial + "\\fi"
    cls = cls.replace(r"\input{template/styles/\vtStyle.tex}", styles)
    preamble = (r"\def\VitaeOptions{" + options + "}\n"
                "% Layout definitions. Scroll to EDIT CONTENT for the document.\n"
                "\\makeatletter\n\\ExplSyntaxOn" + cls +
                "\\makeatother\n\n% EDIT CONTENT\n")
    license_text = "".join("% " + line for line in files["LICENSE"].decode().splitlines(True))
    return source[:match.start()] + preamble + source[match.end():] + "\n" + license_text


def package(kind, version):
    files = public_files()
    DIST.mkdir(exist_ok=True)
    for name in EXAMPLES:
        inputs = {key: files[key] for key in SHARED}
        inputs["main.tex"] = files[f"examples/{name}.tex"]
        base = DIST / f"vitae-{name}-{version}"
        if kind == "bundle":
            output = Path(f"{base}.zip")
            with zipfile.ZipFile(output, "w") as archive:
                for key, data in inputs.items():
                    archive.writestr(zipfile.ZipInfo(key), data, zipfile.ZIP_DEFLATED)
        else:
            output = Path(f"{base}.tex")
            output.write_text(standalone(inputs), encoding="utf-8")
        print(output)


def gallery(version, url):
    if url:
        parsed = urlsplit(url)
        if (parsed.scheme != "https" or not parsed.hostname or parsed.username
                or parsed.query or parsed.fragment or re.search(r"[\s()<>]", url)):
            raise ValueError("PUBLIC_URL must be a public HTTPS directory")
    rows = []
    for name in EXAMPLES:
        base = f"vitae-{name}-{version}"
        if url:
            link = url.rstrip("/") + "/" + base
            query = urlencode({"snip_uri": link + ".zip", "engine": "lualatex"})
            actions = (f"[Download ZIP]({link}.zip) · [Single file]({link}.tex) · "
                       f"[Open in Overleaf](https://www.overleaf.com/docs?{query})")
        else:
            source = Path(f"examples/{name}.tex")
            _, options = class_options(source.read_text())
            match = STYLE.search(options)
            style = match[1] if match else "classic"
            actions = f"[Source]({source.as_posix()}) · [Preview](tests/visual/{name}-{style}-1.png)"
        rows.append(actions)
    readme = Path("README.md")
    before, rest = readme.read_text().split("<!-- downloads -->")
    _, after = rest.split("<!-- /downloads -->")
    readme.write_text(before + "<!-- downloads -->\n\n" +
                      "\n\n".join(f"**{n.replace('-', ' ').title()}** · {r}" for n, r in zip(EXAMPLES, rows))
                      + "\n\n<!-- /downloads -->" + after)


def doctor():
    import importlib.util
    required = ["lualatex", "kpsewhich"]
    missing = [name for name in required if not shutil.which(name)]
    if not missing:
        print(subprocess.check_output(["lualatex", "--version"], text=True).splitlines()[0])
        for item in ("documentmetadata-support.ltx", "tagpdf.sty", "fontspec.sty", "microtype.sty",
                     "geometry.sty", "hyperref.sty", "xcolor.sty", "lmroman10-regular.otf"):
            if subprocess.call(["kpsewhich", item], stdout=subprocess.DEVNULL):
                missing.append(item)
    print("Core (use TeX Live 2025 updated or newer)", missing or "found")
    for font in ("texgyrepagella-regular.otf", "texgyreheros-regular.otf"):
        found = shutil.which("kpsewhich") and not subprocess.call(
            ["kpsewhich", font], stdout=subprocess.DEVNULL)
        print("Editorial", font, "found" if found else "missing")
    for name in ("pdftoppm", "pdftotext", "latexmk", "pymupdf", "pdfminer", "pypdf", "PIL"):
        print("Optional", name, "found" if shutil.which(name) or
              importlib.util.find_spec(name) else "missing")
    return bool(missing)


def compile_tex(directory, source="main.tex"):
    for _ in range(2):
        result = subprocess.run(["lualatex", "-no-shell-escape", "-halt-on-error",
                                 "-interaction=nonstopmode", source], cwd=directory,
                                env={**os.environ, "TEXINPUTS": ""}, stdout=subprocess.PIPE,
                                stderr=subprocess.STDOUT)
        if result.returncode:
            raise RuntimeError(result.stdout.decode(errors="replace")[-1800:])
    pdf = directory / Path(source).with_suffix(".pdf").name
    return pdf


def render(doc, style, dest, files=None):
    with TemporaryDirectory() as temp:
        root = Path(temp)
        if files:
            for name in SHARED:
                (root / name).parent.mkdir(parents=True, exist_ok=True)
                (root / name).write_bytes(files[name])
            text = files[str(doc)].decode()
        else:
            text = doc.read_text()
        if not files:
            shutil.copytree("template", root / "template")
        setup = Path("template/setup.tex")
        if not files and r"\input{template/setup}" in text:
            (root / setup).write_text(styled(setup.read_text(), style))
            (root / "main.tex").write_text(text)
        else:
            (root / "main.tex").write_text(styled(text, style))
        if not files:
            # Compare local documents with the same root-relative inputs as make build.
            for name in ("vitae.cls", "content", "variants", "local"):
                if Path(name).exists():
                    (root / name).symlink_to(Path(name).resolve())
        pdf = compile_tex(root)
        dest.parent.mkdir(parents=True, exist_ok=True)
        for ext in (".pdf", ".log"):
            shutil.copyfile(pdf.with_suffix(ext), dest.with_suffix(ext))


def verify_export(name, version, reference):
    import pymupdf
    base = DIST / f"vitae-{name}-{version}"
    for ext in ("zip", "tex"):
        with TemporaryDirectory() as temp:
            root = Path(temp)
            if ext == "zip":
                with zipfile.ZipFile(f"{base}.zip") as archive:
                    if sorted(archive.namelist()) != sorted((*SHARED, "main.tex")):
                        raise ValueError("Unexpected archive members")
                    archive.extractall(root)
            else:
                shutil.copyfile(f"{base}.tex", root / "main.tex")
            pdf = compile_tex(root)
            with pymupdf.open(pdf) as actual, pymupdf.open(reference) as expected:
                if len(actual) != len(expected) or any(
                        a.get_pixmap().samples != b.get_pixmap().samples
                        for a, b in zip(actual, expected)):
                    raise ValueError(f"{base}.{ext} differs from the example")
            print(f"Isolated {name} {ext} matches")


def evaluate(action, version):
    from checks import check, visual, words
    files = public_files()
    if action == "release":
        subprocess.run([sys.executable, "-m", "unittest", "discover", "-s", "tests"], check=True)
        for kind in ("bundle", "standalone"):
            package(kind, version)
    for name in EXAMPLES:
        doc = Path(f"examples/{name}.tex")
        config = Path(f"tests/fixtures/{name}.json")
        _, options = class_options(files[str(doc)].decode())
        selection = STYLE.search(options)
        default_style = selection[1] if selection else "classic"
        reference = None
        for style in STYLES:
            pdf = BUILD / "evaluation" / f"{name}-{style}.pdf"
            render(doc, style, pdf, files)
            check(pdf, config)
            # Page numbers and running footers can differ between layouts.
            import pymupdf
            with pymupdf.open(pdf) as rendered:
                body = words(" ".join(b[4] for page in rendered for b in page.get_text("blocks")
                                      if not (b[1] > page.rect.height * .93 and
                                              (b[4].strip().isdigit() or "Curriculum vitae" in b[4]))))
            if reference is not None and body != reference:
                raise ValueError(f"{name}: style switch changed content: {reference-body}, {body-reference}")
            reference = body
            visual(pdf, update=action == "baseline")
            if action == "release" and style == default_style:
                verify_export(name, version, pdf)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("action", choices=["doctor", "bundle", "standalone", "gallery",
                                           "compare", "evaluate", "baseline", "release"])
    parser.add_argument("--version", default="v1.0.0")
    parser.add_argument("--doc", type=Path, default=Path("main.tex"))
    parser.add_argument("--public-url", default="")
    args = parser.parse_args()
    if not re.fullmatch(r"v\d+\.\d+\.\d+", args.version):
        parser.error("Use a version like v1.0.0")
    if args.action == "doctor":
        return doctor()
    if args.action in ("bundle", "standalone"):
        package(args.action, args.version)
    elif args.action == "gallery":
        gallery(args.version, args.public_url)
    elif args.action == "compare":
        for style in STYLES:
            dest = BUILD / "compare" / f"{args.doc.stem}-{style}.pdf"
            render(args.doc, style, dest)
            print(dest)
    else:
        evaluate(args.action, args.version)


if __name__ == "__main__":
    sys.exit(main())
