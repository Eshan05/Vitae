# Optional local workflows

## Setup

The native document needs LuaLaTeX, Latin Modern, microtype, fontspec, geometry, xcolor, hyperref and a recent LaTeX tagging stack (including latex-lab, pdfmanagement and tagpdf). Editorial also uses TeX Gyre Pagella and Heros by default. Use an updated TeX Live with LaTeX dated June 2025 or later. Local verification used TeX Live 2026. Minimal installations may need extra packages. With LaTeX Workshop in VS Code, open the root starter and select the Vitae recipe.

Make uses a POSIX shell. `make build` runs LuaLaTeX twice and writes `build/main.pdf`. `make preview` also writes one PNG per page using Poppler. Both accept `DOC=local/draft.tex`. `make scratch` stands alone.

Use Python 3.12 for the optional tools. Packaging, style comparison and application records use only the standard library. For PDF checks, install Poppler tools (`pdftotext` and `pdftoppm`) and run the following from the project root.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r tools/requirements.txt
make doctor
make compare DOC=examples/professional.tex
make check DOC=examples/professional.tex CONFIG=tests/fixtures/professional.json
```

Make picks up `.venv/bin/python` automatically. Override with `PYTHON=python3`. Doctor separates core file discovery, Editorial fonts and optional programs. A successful compile is the definitive version check. Compare writes both style PDFs to `build/compare/`. Use a literal `style=classic` or `style=editorial` option, and keep shared inputs in the documented folders.

## Decide what a document must preserve

Run `make check DOC=local/draft.tex` for general checks. For personal requirements, copy a [fixture](../tests/fixtures/undergraduate.json) to `local/check.json` and pass `CONFIG=local/check.json`. Omit any irrelevant fields, including `pages` and `transcript`. A transcript is a UTF-8 file beside the JSON containing the expected visible words, including any printed page numbers. Replace the fictional data. A small configuration might be

```json
{
  "author": "Zoë Märzen",
  "contact": ["zoe@example.net"],
  "order": ["Zoë Märzen", "Research", "Patents"],
  "groups": {"Harbour Laboratory": ["Researcher", "2021 – Present"]},
  "retain": ["Montréal"]
}
```

- `title`, `author`, `paper` and `pages` check metadata and dimensions. `headings` checks H1/H2 titles in order, `roles` specifies required structure tags and `links` specifies URI targets. General checks include language, tagging, lists, metadata, layout warnings and possible text collisions.
- `contact` and `retain` require normalized text. `order` checks a sequence. `groups` looks for fields in the next `window` characters starting at an anchor (default 160). Choose unique anchors. The transcript compares word counts after Unicode normalization. Without one, PyMuPDF supplies the reference.
- Read the adjacent `.txt` outputs. PyMuPDF follows stream order, Poppler uses `-layout` and pdfminer.six groups lines by vertical position. The two `-raw.txt` files preserve default extraction. These readers sometimes group right-aligned dates before their entries or in a separate block, especially in the academic example. Default grouping discrepancies print advisories. Set `"strict_defaults": true` to fail on them.
- Inspect the actual pages, links, metadata and reading order before sending. These checks cannot certify PDF/UA conformance or predict how a particular hiring platform will parse a document. MathML generation is disabled for these text templates.

## Personal review and export

Use a private project copy. These commands default to `main.tex`. Set the same `DOC` on each command to select a variant. For extra extraction requirements pass the same `CONFIG=local/check.json` on all three commands.

```sh
make personal-compare DOC=variants/general.tex
# Inspect the printed reviewed.pdf. Substitute the printed hash below.
make personal-approve DOC=variants/general.tex APPROVE=PASTE_HASH_HERE
make personal-release DOC=variants/general.tex
```

The first comparison compiles and checks a preview. It creates no approval. Later comparisons write `changes.diff` and `comparison-1.png`, etc., under `build/personal/variants/general/`. The approved page is on the left. Gray space indicates a missing page or a size difference. Inspect every page, including links and metadata. Differences are expected during editing.

Approve only a preview you have inspected. Approval rebuilds the document and rejects a stale preview or hash. Earlier approved PDFs remain under `local/baselines/variants/general/`. The `current` file selects the active hash. Back up this folder privately. A different source path has its own approval history.

Personal release reruns the PDF checks and compares rendered pixels, text, page dimensions, link destinations and selected metadata. A missing approval or mismatch blocks export. The command writes the exact approved PDF under `exports/variants/general/<hash>.pdf`. A previous export stays available even if a later check fails. Changing fonts or the rendering environment can require a fresh review. These commands never submit applications. Template packaging still uses `make release`.

## Save a private application

```sh
python3 tools/applications.py draft field-01 --company "Sample Water Cooperative" \
  --role "Field Technician" --url https://example.org/jobs --doc variants/field.tex
python3 tools/applications.py freeze field-01
python3 tools/applications.py verify field-01
```

Between draft and freeze, edit `applications/field-01/draft/main.tex` and compile from its folder. Omit `--doc` and the includes to start from the root starter. Drafts follow literal `\input{content/...}` and `\input{template/...}` lines recursively, one per line. Both branches of any TeX condition are scanned. Name other root-relative inputs with `--include`. Use self-contained text projects. Freeze copies `.tex`, `.cls`, `.sty` and LICENSE files from the draft, compiles that copy in a temporary folder, and records the resulting PDF and source hashes. It refuses to overwrite a submission.

Inspect `submission/submitted.pdf` and send that exact file yourself. Freeze sets the stage to `ready`. Record the actual submission date, stage, outcome and notes in `applications/tracker.csv` or update only the supplied fields from the command line.

```sh
python3 tools/applications.py update field-01 --submitted 2026-09-01 --stage submitted
python3 tools/applications.py update field-01 --stage closed --outcome offer --notes "Accepted"
```

The dates and outcomes above are fictional. Updating the tracker leaves the frozen files intact. Keep its ID, paths and integrity column intact. Verify checks for changed files against the manifest and tracker. This detects accidental edits, not malicious replacement of all three. Use a fresh ID for a revised submission. Keep backups private.

## Check and package the examples

| Command | Scope |
| --- | --- |
| `make test` | Isolated fixtures, variants, edited standalone, application integrity, package privacy and link generation |
| `make evaluate` | Eighteen example and style combinations, extraction checks and visual comparisons |
| `make bundle` | Nine Overleaf ZIPs with `main.tex`, the class, template modules, both styles and LICENSE |
| `make standalone` | Nine editable, self-contained TeX files with the MIT notice |
| `make release` | Tests, both exports, evaluation and isolated double compilation of each export with pixel comparison |

Evaluation compares body word counts between styles, ignoring page numbers and running CV footers. The five longer Classic samples use a section break in Editorial. Their fixtures set `editorial_pages` for the named Editorial evaluation PDF. Recheck the break after editing.

Release runs locally. It does not publish anything. Use only the 18 generated files for the selected version under `dist/`. Never distribute the whole folder. Root `main.tex` and private inputs are excluded. The public source list lives in `tools/vitae.py`. After reviewing an intentional public change, use `shasum -a 256 path/to/file` to update just that entry in `tests/fixtures/public.json`. Review any changed transcript against source and the extracted text under `build/evaluation/`. Inspect both styles, then deliberately refresh the PNGs with `.venv/bin/python tools/vitae.py baseline`. The gallery uses those same files. Re-run `make release`.

Reference images use PyMuPDF at twice PDF point resolution. The visual check allows a mean channel difference of 0.45 on a 0–255 scale after a one-pixel Gaussian blur. Inspect `*.diff.png` for changes. TeX or font version changes can alter line breaks. The isolated export comparison uses unblurred, exact rendering at one pixel per point in the same environment.

Only once versioned files are public, set `PUBLIC_URL` to the HTTPS directory containing them and run `make gallery VERSION=v1.0.0 PUBLIC_URL="$PUBLIC_URL"`. Use the same `VERSION` for packaging. This updates the marked README links, including Overleaf's `snip_uri` and LuaLaTeX engine selection. Run `make gallery` without a URL to restore local instructions. No files are uploaded by either command.

## Rehearse in a clean copy

With Git and uv available, run `python3 tests/clean.py` from the checkout root. It copies tracked and non-ignored untracked files into a fresh system temporary directory, creates a Python 3.12 environment there and runs scratch, doctor, the starter fixture and release. It uses the installed TeX distribution and Poppler. No existing build or scratch artifacts are required. Run from a public example checkout, since the starter check expects the fictional undergraduate data.

Local reference tools were LuaHBTeX 1.24.0 (TeX Live 2026, LaTeX 2025-11-01), Poppler 26.12.0, Python 3.12 and the versions in `tools/requirements.txt`. The CI workflow uses the current TeX Live image. Investigate toolchain drift before accepting a changed baseline.
