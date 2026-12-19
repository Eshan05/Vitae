# From a PDF to editable LaTeX

Iris Fenley and her work history are fictional. [reference.py](reference.py) draws the [original PDF](original.pdf) directly with PyMuPDF. The [Vitae version](iris.tex) separately typesets the same material using the shared class, a custom header and local formatting. It compiles without the original PDF, either preview image or the reference generator.

The original uses Helvetica and Times Bold. The recreation uses TeX Gyre Heros and Termes, so individual glyphs, spacing and rule positions can differ. To edit the document, start at the profile and change the positions and paragraphs below it. Revisit explicit line breaks and section spacing after changing the copy.

## Reproduce the comparison

Follow the [local setup](../workflows.md#setup) and install TeX Gyre with your TeX distribution. Run from the repository root in a working copy. The first command regenerates the fictional PDF. The last command refreshes both preview images after checking the result.

```sh
.venv/bin/python docs/recreation/reference.py
make check DOC=docs/recreation/iris.tex
.venv/bin/python docs/recreation/check.py
```

Open `build/iris.pdf`. The [comparison](check.py) checks one Letter page, normalized text in reading order, link destinations and distinct text baselines within one PDF point. Inspect the images for remaining visual differences. These checks cover this example only.

To use your own document, follow the [private workspace guide](../agents.md#first-run). Keep personal files out of this public demonstration.
