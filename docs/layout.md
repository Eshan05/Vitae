# Where files go

Start with `main.tex` for a single document. For a public fork, keep personal material in a private project or under `local/`. Changes to tracked examples and to `main.tex` are visible to Git.

## Scratch work

Run this at the repository root for a fresh experiment directory.

```sh
trial=$(make scratch)
cp -R main.tex vitae.cls template content "$trial/"
cd "$trial"
lualatex main.tex
lualatex main.tex
```

The scratch command returns a unique relative path such as `.scratch/try-A7bd34Lv`. Save a copy of the files you want to change there. Keep the original untouched while comparing results. To keep an improvement, copy just the intended edits back and inspect the diff. Remove only your own experiment when finished.

No Make or terminal? Create `.scratch/` beside `main.tex` in your editor and give each experiment its own subfolder, such as `.scratch/font-test/`. If hidden folders are inconvenient, use your system's temporary directory. No particular home-directory layout is assumed.

For scripts, allocate a fresh system temporary directory for each run, for example with Python's `tempfile.TemporaryDirectory()`. Automatically clean up only directories that run created. Write reports users need to inspect under `build/`. Build cleanup must leave scratch work, drafts and application records alone.

## Shared source and documentation

The map describes the project layout. A minimal download may contain only a standalone document or the files needed to compile one example. Some paths appear only when their feature is present.

| Path | Purpose |
| --- | --- |
| `main.tex` | Orders sections from `content/starter/` |
| `vitae.cls` | Class options and module imports |
| `template/{packages,formatting,commands}.tex` | Package imports, formatting defaults and résumé commands |
| `template/styles/` | Classic and Editorial presentation |
| `template/setup.tex` | Shared preamble and header for the four variants |
| `content/` | Header, education, skills, methods, achievements and reusable section selections |
| `content/{experience,projects,publications,certifications}/` | Entries shared by multiple applications |
| `variants/` | Selections and ordering of shared entries |
| `examples/` | Undergraduate, professional and academic starting points |
| `tools/`, `Makefile` | Optional validation, packaging and local workflows |
| `tests/fixtures/`, `tests/visual/` | Synthetic inputs and published visual references |
| `.agents/skills/`, `AGENTS.md` | Optional reviewer guidance and repository navigation |
| `docs/`, `README.md`, `LICENSE` | Guides, quick start and reuse terms |
| `.github/`, `.vscode/` | Automation and portable editor settings |
| `.gitignore`, `.gitattributes` | Ignore rules and consistent line endings for public source hashes |

## Local paths ignored by Git

These paths are created as needed. A clean clone does not need empty directories.

| Path | Contents | Keep? |
| --- | --- | --- |
| `.scratch/` | Named or temporary experiments | Owner decides |
| `local/` | Personal source, local variations and assets | Back up privately |
| `applications/` | Tracker, tailored drafts and submitted snapshots | Back up privately |
| `notes/`, `archive/` | Private notes, local references and historical versions | Back up privately |
| `local/baselines/` | Approved personal PDFs and active hashes per document | Back up privately |
| `build/personal/` | Candidate PDFs, text diffs and comparison images | Review before approval |
| `build/` | Logs, previews and evaluation results | Regenerable |
| `main.pdf`, `exports/` | Locally compiled documents | Save submitted copies separately |
| `dist/` | Bundles and standalone exports | Regenerable |
| `.venv/`, `__pycache__/`, `.pytest_cache/`, `.ruff_cache/` | Python environment and caches | Regenerable |

TeX auxiliary files, Python bytecode and operating system metadata are also ignored. See [the actual rules](../.gitignore) for extensions. PDFs outside these locations can be tracked so intentional public fixtures can ship.

## Before sharing

Git ignore rules prevent routine staging of new files. They do not protect files that were already tracked, prevent forced staging or filter a ZIP of the whole directory. Package explicit public inputs only. Never upload the checkout as a template.

Use `git check-ignore -v -- .scratch/font-test/main.pdf` to see the matching rule. Review `git status --short --ignored` and `git diff --cached --name-only` before publishing. Inspect generated PDFs and their metadata separately.

## Finding individual files

- The nine files in `examples/` supply the public exports. [Undergraduate](../examples/undergraduate.tex) keeps the starter content in one file. Run `make standalone` for self-contained versions with the class and styles embedded.
- `template/styles/{classic,editorial}.tex` hold the layout choices. The [four variants](writing.md#variants) select entries independently of the modular starter.
- [Agent guide](agents.md) covers imports and task verification. `docs/writing.md` describes composition. `docs/workflows.md` covers checks, snapshots and exports.
- `tools/vitae.py` handles example builds, distribution and links. `tools/checks.py` reads PDFs. `tools/applications.py` manages private drafts. `tools/requirements.txt` pins the optional PDF tools.
- `tests/test_vitae.py` runs isolated tests. `tests/clean.py` rehearses the local release in a temporary copy. `tests/fixtures/` contains the public file hashes, per-example checks, reviewed transcripts and the long-entry input. `tests/visual/` holds a PNG per page and style, including the README previews.
- [Résumé editor](../.agents/skills/resume-editor/SKILL.md) routes tasks to eight workflows in `playbooks/`, five guides in `references/` and seven reviewer prompts in `agents/`. The YAML files are portable prompts. The host controls delegation. `.github/workflows/check.yml` contains CI. `.vscode/settings.json` provides a LaTeX Workshop recipe for the root starter.
- Ignored `build/compare/` and `build/evaluation/` contain style pairs and validation outputs. Logs and extracted text can contain personal information. `dist/` contains versioned example ZIPs and single-file sources.
- Ignored `applications/tracker.csv` indexes `applications/<id>/draft/` and `applications/<id>/submission/`. Each submission contains `submitted.pdf`, `source/` and `sha256.json`. Back these up together.

## README cover

The cover uses the three fictional gallery renders named in [cover.tex](images/cover.tex). With TikZ, TeX Gyre and Poppler installed, run from the root after reviewing the gallery images.

```sh
mkdir -p build
lualatex -no-shell-escape -output-directory=build docs/images/cover.tex
lualatex -no-shell-escape -output-directory=build docs/images/cover.tex
pdftoppm -singlefile -scale-to 1920 -png build/cover.pdf docs/images/cover
```

## README variant illustration

The [illustration](images/variants.tex) embeds the four compiled variants. With the cover dependencies installed, run from the root.

```sh
for role in general data field research; do make build DOC=variants/$role.tex; done
lualatex -no-shell-escape -output-directory=build docs/images/variants.tex
lualatex -no-shell-escape -output-directory=build docs/images/variants.tex
pdftoppm -singlefile -scale-to 1920 -png build/variants.pdf docs/images/variants
```
