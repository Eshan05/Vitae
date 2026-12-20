from contextlib import contextmanager
import csv
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest
from urllib.parse import parse_qs, urlsplit
import zipfile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from checks import check, text_errors
from vitae import PUBLIC, compile_tex, gallery, package, public_files, standalone, styled


def modular_files():
    return [p.relative_to(ROOT) for name in ("template", "content", "variants")
            for p in (ROOT / name).rglob("*.tex")]


@contextmanager
def workspace(*extra):
    with TemporaryDirectory() as directory:
        previous = Path.cwd()
        try:
            os.chdir(directory)
            for name in (*PUBLIC, "tests/fixtures/public.json", *extra):
                path = Path(name)
                path.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(ROOT / name, path)
            yield Path(directory)
        finally:
            os.chdir(previous)


class VitaeTest(unittest.TestCase):
    def test_style_comments(self):
        source = "% Try style=editorial\n" + r"\documentclass[paper=a4, style=classic]{vitae}"
        self.assertEqual(styled(source, "editorial"), source.replace("classic", "editorial"))
        self.assertEqual(styled(r"\documentclass{vitae}", "editorial"),
                         r"\documentclass[style=editorial]{vitae}")

    def test_edge(self):
        with workspace("tests/fixtures/edge.tex") as root:
            shutil.copyfile("tests/fixtures/edge.tex", "main.tex")
            config = Path("edge.json")
            config.write_text(json.dumps(dict(paper="letter", author="Zoë Märzen",
                                              retain=["Montréal", "façade", "80% humidity"])))
            check(compile_tex(root), config)
            source = Path("main.tex")
            source.write_text(source.read_text().replace("style=editorial", "style=unknown"))
            with self.assertRaises(RuntimeError):
                compile_tex(root)

    def test_variants(self):
        with workspace(*modular_files()) as root:
            shared = Path("content/experience/district.tex")
            shared.write_text(shared.read_text().replace("14 stream sites", "19 stream sites"))
            for name, focus in (("general", "Selected Projects"), ("data", "Data Projects"),
                                ("field", "Volunteer Crew Leader"), ("research", "Research Projects")):
                pdf = compile_tex(root, f"variants/{name}.tex")
                check(pdf)
                text = pdf.with_suffix(".poppler.txt").read_text()
                self.assertIn(focus, text)
                self.assertIn("Port Linden College", text)
                self.assertEqual("19 stream sites" in text, name != "research")
                self.assertEqual("Surface Water Sampling" in text, name == "field")
                self.assertEqual("How rainfall gaps" in text, name in ("data", "research"))

    def test_single_file_edits(self):
        with workspace() as root:
            files = public_files()
            files["main.tex"] = files["examples/undergraduate.tex"]
            single = root / "single"
            single.mkdir()
            text = standalone(files).replace("style=classic", "style=editorial")
            text = text.replace("Mira Calder", "Ada Belford")
            (single / "main.tex").write_text(text)
            config = root / "edit.json"
            config.write_text('{"author":"Ada Belford","title":"Ada Belford — Software Engineer"}')
            check(compile_tex(single), config)
            self.assertIn("pagella", (single / "main.log").read_text().lower())
            self.assertFalse((single / "vitae.cls").exists())

    def test_distribution_boundary(self):
        with workspace():
            for name in ("local/draft.tex", "applications/test.csv", "main.tex", "template/styles/extra.tex"):
                Path(name).parent.mkdir(exist_ok=True)
                Path(name).write_text("PRIVATE-CANARY")
            package("bundle", "v1.0.0")
            package("standalone", "v1.0.0")
            for path in Path("dist").iterdir():
                if path.suffix == ".zip":
                    with zipfile.ZipFile(path) as archive:
                        for name in archive.namelist():
                            self.assertNotIn(b"PRIVATE-CANARY", archive.read(name))
                else:
                    self.assertNotIn("PRIVATE-CANARY", path.read_text())
            Path("examples/academic.tex").write_text("PRIVATE-CANARY")
            with self.assertRaises(ValueError):
                package("bundle", "v1.0.0")

    def test_gallery(self):
        with workspace("README.md"):
            gallery("v1.2.3", "https://example.org/files")
            readme = Path("README.md").read_text()
            self.assertEqual(readme.count("docs?snip_uri="), 9)
            url = readme.split("[Open in Overleaf](")[1].split(")")[0]
            self.assertEqual(parse_qs(urlsplit(url).query),
                             {"engine": ["lualatex"], "snip_uri": [
                                 "https://example.org/files/vitae-undergraduate-v1.2.3.zip"]})
            gallery("v1.2.3", "")
            local = Path("README.md").read_text()
            self.assertNotIn("docs?snip_uri=", local)
            self.assertEqual(local.count("[Preview](tests/visual/"), 9)
            self.assertIn("[Preview](tests/visual/academic-editorial-1.png)", local)

    def test_reject_bad_text(self):
        for config in ({"order": ["B", "A"]}, {"contact": ["missing"]},
                       {"groups": {"A": ["1999"]}}, {"retain": ["é"]}):
            self.assertTrue(list(text_errors("A B", config)))

    def test_application(self):
        with workspace(*modular_files()):
            def run(*args, success=True):
                result = subprocess.run([sys.executable, ROOT / "tools/applications.py", *args],
                                        capture_output=True, text=True)
                self.assertEqual(result.returncode == 0, success, result.stderr)

            run("draft", "test", "--company", "Fictional, Inc.", "--role", "Analyst",
                "--doc", "variants/data.tex")
            draft = Path("applications/test/draft")
            self.assertTrue((draft / "content/projects/atlas.tex").is_file())
            self.assertFalse((draft / "content/experience/council.tex").exists())
            run("freeze", "test")
            run("update", "test", "--submitted", "2026-09-01", "--stage", "interview")
            run("update", "test", "--outcome", "offer", "--notes", "Round 2, remote")
            run("update", "test", "--submitted", "2026-02-31", success=False)
            run("verify", "test")
            run("freeze", "test", success=False)
            with open("applications/tracker.csv", newline="") as file:
                row, = csv.DictReader(file)
            self.assertEqual(row["company"], "Fictional, Inc.")
            self.assertEqual([row[k] for k in ("submitted", "stage", "outcome", "notes")],
                             ["2026-09-01", "interview", "offer", "Round 2, remote"])
            self.assertTrue(Path(row["pdf"]).is_file())
            source = Path(row["source"]) / "main.tex"
            original = source.read_bytes()
            source.write_text("changed")
            run("verify", "test", success=False)
            source.write_bytes(original)
            Path(row["pdf"]).write_bytes(b"changed")
            run("verify", "test", success=False)

    def test_personal(self):
        from personal import review
        from applications import digest
        with workspace() as root:
            doc = Path("main.tex")
            source = Path("examples/undergraduate.tex").read_text()
            doc.write_text(source)
            review("personal-compare", doc)
            folder = Path("build/personal/main")
            token = digest(folder / "reviewed.pdf")
            review("personal-approve", doc, approval=token)
            review("personal-release", doc)
            exported = Path("exports/main") / (token + ".pdf")
            self.assertEqual(digest(exported), token)
            doc.write_text(source.replace("https://example.org/code", "https://example.org/other"))
            with self.assertRaisesRegex(ValueError, "No matching approval"):
                review("personal-release", doc)
            self.assertIn("example.org/other", (folder / "changes.diff").read_text())
            self.assertTrue((folder / "comparison-1.png").exists())
            with self.assertRaisesRegex(ValueError, "Source changed"):
                review("personal-approve", doc, approval=token)
            self.assertEqual(digest(exported), token)
