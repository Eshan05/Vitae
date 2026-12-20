# Writing a document

Start with [the working example](../main.tex). Keep `\DocumentMetadata{lang=en-US,tagging=on}` before `\documentclass`. Set the language to match your text. Use plain text in the first two profile fields because they also set the PDF author and title.

```tex
\DocumentMetadata{lang=en-US,tagging=on}
\documentclass[style=editorial,paper=letter,size=11,density=regular,accent=23505A]{vitae}
\profile{Zoë Märzen}{Materials Researcher}
  {Montréal \sep \email{zoe@example.net} \sep \href{https://example.net}{example.net}}
\begin{document}
\maketitle
\cvsection{Research}
\entry{Harbour Laboratory}{2021 – Present}{Researcher}{Montréal}
\begin{highlights}
  \item Compared ageing across three batches of resin.
\end{highlights}
\cvsection{Patents}
\dated{\textbf{Folding sample rack}, application X-001}{2025}
\end{document}
```

| Option | Choices | Default |
| --- | --- | --- |
| `style` | `classic`, `editorial` | `classic` |
| `paper` | `a4`, `letter` | `a4` |
| `size` | `10`, `11`, `12` points | `11` |
| `density` | `compact`, `regular`, `relaxed` | `regular` |
| `fonts` | `modern` for Latin Modern, `pagella` for TeX Gyre Pagella and Heros, `auto` for the style default | `auto` |
| `accent` | Six hexadecimal digits without a hash. Check contrast on white. | `000000` in Classic, `7B3028` in Editorial |

Classic uses Latin Modern and Editorial uses Pagella and Heros. Both use microtype. Keep dates and locations short because the right-hand field stays together. Use a descriptive short label for long URLs. Escape `&`, `%`, `_` and `$` in ordinary text with a backslash. If you see a missing glyph, select a font that covers your language and check the extracted text.

## Compose your own sections

Use `\cvsection{Heading}` for each major topic. It creates a second-level heading under the name. Ordinary LaTeX paragraphs and lists work inside sections. Use `\subsubsection*{Topic}` for another level. Choose the command that fits the information.

```tex
\entry{Organization}{Dates}{Role}{Location}
\project{Project name}{Tools or contribution}{Dates}
\summary{A short paragraph about what changed and why.}
\dated{\textbf{Award}, granting organization}{Year}
\credential{Qualification}{Institution}{Year}
\skill{Languages}{French (native), English (fluent)}
\publication{\textbf{Märzen, Z.} and N. Orris}
  {A field guide to sample racks}
  {Harbour Studies 3 (2026), 1–12. \doi{10.0000/example}}
```

Keep the arguments in author, title, venue order for both styles. Editorial leads with the paper title and Classic leads with the authors. For longer lists, group entries under separate headings such as `Journal Articles`, `Conference Papers` and `Preprints` using the same section command. Replace the illustrative identifier or omit the DOI. See [the academic CV](../examples/academic.tex) for grants, teaching, author emphasis, page numbers and a deliberate `\newpage`. Revisit manual breaks when editing. Shorten low-priority text before shrinking the type.

## Variants

Use [the inline example](../examples/undergraduate.tex) for single-file editing or [main.tex](../main.tex) for separate sections. For repeated applications, copy the following into a private workspace. Run from the repository root with a fresh destination.

```sh
mkdir -p local/mara
cp -R vitae.cls template content variants local/mara/
cd local/mara
lualatex variants/general.tex
lualatex variants/general.tex
```

Open `general.pdf`. Keep the copied directory structure when moving the workspace. The optional Make targets below run from the repository root against the shared examples. Use a private clone for the full tooling with personal data.

| Variant | Emphasis |
| --- | --- |
| [General](../variants/general.tex) | Education, employment and selected projects |
| [Data](../variants/data.tex) | Modeling projects, analysis tools and a publication |
| [Field](../variants/field.tex) | Site work, crew leadership and certifications |
| [Research](../variants/research.tex) | Lab experience, publications and conference presentations |

1. Edit name and contacts in `content/header.tex`. Each variant supplies its own headline through `\candidateProfile`.
2. Edit `template/setup.tex` once to change class options for every variant. The class and style files also serve the single-file examples.
3. Keep one entry per file where possible. For example, editing `content/experience/district.tex` changes general, data and field. Research omits that internship.
4. Copy a variant, change its headline, then reorder or replace its `\input` lines. The data and field section files group several entries. Keep section headings with the selection so the same entry can appear under different headings.
5. Run `make check DOC=variants/data.tex` or `make compare DOC=variants/data.tex` from the root. See [application snapshots](workflows.md) for saving an exact submission.

For a move from another template or PDF, ask an agent you trust to transcribe the material into a private copy. Compare names, dates, URLs and special characters against the original. Keep uncertain readings marked until verified. Vitae has no import parser.
