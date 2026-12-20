<div align="center">
  <a href="#gallery"><img src="docs/images/cover.png" width="100%" alt="Vitae — One résumé. Every role. Classic and Editorial résumé previews"></a>
  <p>
    <a href="#quick-start"><img src="https://img.shields.io/badge/LuaLaTeX-56292C?style=for-the-badge&amp;logo=latex&amp;logoColor=white" alt="LuaLaTeX"></a>
    <a href="#gallery"><img src="https://img.shields.io/badge/9_examples-2_styles-8D493C?style=for-the-badge" alt="9 examples, 2 styles"></a>
    <a href="docs/agents.md"><img src="https://img.shields.io/badge/Agent_native-265853?style=for-the-badge" alt="Agent native"></a>
    <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-353538?style=for-the-badge" alt="MIT license"></a>
  </p>
  <h1>Vitae</h1>
  <strong>An open-source, agent-native LaTeX workspace for résumés and academic CVs.</strong>
  <p>Iterate faster with your favourite AI agent, from your first draft to the PDF you send.</p>
  <p><a href="#quick-start">Quick start</a> · <a href="#features">Features</a> · <a href="#gallery">Gallery</a> · <a href="#bring-your-own-resume">Bring your own résumé</a> · <a href="#overleaf">Overleaf</a> · <a href="docs/agents.md">AI assistants</a></p>
</div>

## 🍁 Overview

Writing your résumé with an AI agent is fast. Explaining your preferences all over again, constantly checking what else it changed visually and fixing the same thing in four different files? That’s where the time goes, and that's the gap Vitae fills! No more time spent with CAPS on with your agent when verification loops are solved.

That long prompt you keep pasting into every new chat? Save it in [your agent’s instructions](AGENTS.md) and personalise the [editing and review playbooks](.agents/skills/resume-editor/playbooks) around how you write. Your résumé is **modular** too. [Create variants for different roles](#one-candidate-four-resumes), pick which projects lead each one and update a shared internship once for all four.

Vitae handles the repetitive checks. [Turn your checklist into tests](docs/workflows.md#decide-what-a-document-must-preserve) for page count, section order and links, and see how three independent PDF readers extract your text. One command [shows your draft alongside the last version you approved](docs/workflows.md#personal-review-and-export). Once you approve the changes, Vitae checks every page pixel by pixel and verifies link destinations before exporting your PDF.

<a id="features"></a>
## 🚀 Features

- 📝 **Build your résumé or academic CV** from [nine editable examples](#gallery), from a first résumé full of student projects to a multi-page CV with publications and patents.
- ☁️ **Start in [Overleaf](#overleaf)** without installing anything, or open a single TeX file in your favourite editor.
- 🎨 **Preview Classic and Editorial side by side** with `make compare`. Change the design without rewriting your content.
- 📄 **Bring your own design** by giving your agent an [existing PDF](#bring-your-own-resume) or a [LaTeX template you like](docs/agents.md#bring-another-template).

### Write once and reuse what fits

- 🧩 **Modular content** lets you keep each job, project or degree in its own file. Correct a date once and every résumé that includes it picks up the fix on the next build.
- 🌿 **Create [résumé variants](#one-candidate-four-resumes) for different roles** by choosing what to include and in what order. Lead with shipped projects for an engineering role and publications for a research position.
- 🗂️ **Give each application its own working copy** so you can rewrite a project for one employer without changing it everywhere else.

### Work with your favourite AI agent

- 🤖 **Give your agent a head start** with [workspace instructions](AGENTS.md) and an [editing skill](.agents/skills/resume-editor/SKILL.md) it can read right in the repo. Add your preferences once instead of pasting them into every chat.
- ✍️ **Customise [eight playbooks](.agents/skills/resume-editor/playbooks)** for everything from uncovering details worth including to trying alternative layouts and reviewing the finished PDF.
- 👥 **Get a second opinion or a full review panel** with [seven reviewer profiles](.agents/skills/resume-editor/agents). See what a recruiter notices first and which claims a skeptical interviewer would question.

### Catch mistakes before you send

- ✅ **Turn your own checklist into [repeatable tests](docs/workflows.md#decide-what-a-document-must-preserve)** for page count, contact details, section order, required phrases and link destinations. Run them together with `make check`.
- 🔍 **Compare text extraction across three PDF readers** to catch missing words, garbled characters and dates that appear under the wrong employer.
- 🖼️ **Review visual changes side by side** with [your last approved draft](docs/workflows.md#personal-review-and-export). Spot the extra line that pushed a whole section onto page two.
- 🔒 **Export exactly what you approved** with checks on every pixel, the extracted text, page dimensions, links and metadata. Even a changed URL behind identical text blocks the export.
- 🧪 **Run visual regression and extraction tests** across [18 example and style combinations](docs/workflows.md#check-and-package-the-examples) with `make evaluate` when you customise the templates.

### Keep track of what you sent

- 📬 **Track applications in a [local CSV](docs/workflows.md#save-a-private-application)** with the company, role, submission date, interview stage, outcome and your own notes.
- 📦 **Freeze a copy of the PDF and its LaTeX source** for each application. When you get a callback, open the exact version the interviewer saw and verify the files haven’t changed.
- 🙈 **Keep personal files out of Git** with [dedicated folders](docs/layout.md) for drafts, notes, exports and application records that Git ignores by default.

<a id="quick-start"></a>
## ⚡ Quick start

In a **private copy**, edit [your header](content/starter/header.tex) and [sections](content/starter/) and reorder them in [main.tex](main.tex). Prefer all your text in one file? Copy [the same résumé](examples/undergraduate.tex) or another gallery example over `main.tex`. From the project root, run twice and open `main.pdf`.

```sh
lualatex main.tex
lualatex main.tex
```

An updated TeX Live 2025 or newer is enough for the starter. No Python, Make, AI assistant or account required. See [setup](docs/workflows.md#setup) for minimal TeX installations and optional checks.

<a id="bring-your-own-resume"></a>
## 📄 Bring your own résumé

Already like your layout? Keep it. Here’s the same fictional exhibition designer’s résumé created independently as a PDF and rebuilt in editable LaTeX.

| Original PDF | Editable Vitae recreation |
| --- | --- |
| [![Original résumé for Iris Fenley](docs/recreation/before.png)](docs/recreation/original.pdf) | [![Recreated résumé for Iris Fenley](docs/recreation/after.png)](docs/recreation/iris.tex) |

[Open the original PDF](docs/recreation/original.pdf) · [Edit the LaTeX](docs/recreation/iris.tex) · [Reproduce the comparison](docs/recreation/README.md)

The [reproduction check](docs/recreation/check.py) matched all 219 text tokens, both link destinations and all 26 text baselines within one PDF point. The reconstruction uses substitute fonts. You can edit it without the original PDF.

Open this folder in your assistant, attach a résumé you’re comfortable sharing and try this prompt.

> Read AGENTS.md. Recreate my PDF in a private Vitae workspace. Preserve my wording, dates, emphasis and links. Show me the original and the compiled result side by side, and flag anything you couldn’t reproduce.

The assistant writes the TeX. Scans, unusual fonts and complex layouts may need manual corrections. [More prompts and walkthroughs →](docs/agents.md)

<a id="one-candidate-four-resumes"></a>
## 🌿 One candidate, four résumés

![Mara Bellwyn’s shared content branches into general, data analysis, fieldwork and research applications](docs/images/variants.png)

Mara is applying for both fieldwork and analyst roles. Her [field résumé](variants/field.tex) leads with site inspections and crew leadership. Her [analyst résumé](variants/data.tex) opens with modeling projects. Both use the same internship, education and contact details.

Each variant is a short TeX file. Select the entries you want in the order you want them.

```tex
\cvsection{Experience}
\input{content/experience/lab}
\input{content/experience/district}
```

| [General](variants/general.tex) | [Data](variants/data.tex) | [Field](variants/field.tex) | [Research](variants/research.tex) |
| --- | --- | --- | --- |
| Education and experience | Models and forecasts | Surveys and certifications | Publications and talks |

With the [optional tools](docs/workflows.md#setup) installed, try these from the project root.

```sh
make preview DOC=variants/data.tex           # PDF and page images
make compare DOC=variants/data.tex           # Classic and Editorial
make check DOC=variants/data.tex             # PDF structure and extraction
make personal-compare DOC=variants/data.tex  # Review against your approved PDF
```

The first personal comparison creates a preview for you to inspect. [Approve and export](docs/workflows.md#personal-review-and-export) when you’re ready. [Build your own variants →](docs/writing.md#variants)

<a id="gallery"></a>
## 🖼️ Gallery

Nine fictional candidates, from a student with no internships to a faculty member with a two-page CV. **Classic** is compact and monochrome. **Editorial** uses serif type, burgundy accents and more space. Select a title for the source or a preview to enlarge it.

### Undergraduate

| [Projects and open source, no internships](examples/projects.tex) | [Internships and leadership](examples/undergraduate.tex) | [Research internship](examples/research-intern.tex) |
| --- | --- | --- |
| [![Projects and open source, no internships, Classic](tests/visual/projects-classic-1.png)](tests/visual/projects-classic-1.png) | [![Internships and leadership, Classic](tests/visual/undergraduate-classic-1.png)](tests/visual/undergraduate-classic-1.png) | [![Research internship, Editorial](tests/visual/research-intern-editorial-1.png)](tests/visual/research-intern-editorial-1.png) |

### Professional

| [Multiple employers](examples/professional.tex) | [Promotions at one company](examples/progression.tex) | [Technical leadership and patents](examples/leadership.tex) |
| --- | --- | --- |
| [![Multiple employers, Classic](tests/visual/professional-classic-1.png)](tests/visual/professional-classic-1.png) | [![Promotions at one company, Classic](tests/visual/progression-classic-1.png)](tests/visual/progression-classic-1.png) | [![Technical leadership and patents, Editorial](tests/visual/leadership-editorial-1.png)](tests/visual/leadership-editorial-1.png) |

### Academic

| [Master’s application](examples/masters.tex) | [Early-career researcher](examples/early-career.tex) | [Faculty CV](examples/academic.tex) |
| --- | --- | --- |
| [![Master’s application, Classic](tests/visual/masters-classic-1.png)](tests/visual/masters-classic-1.png) | [![Early-career researcher, Classic](tests/visual/early-career-classic-1.png)](tests/visual/early-career-classic-1.png) | [![Faculty CV, Editorial](tests/visual/academic-editorial-1.png)](tests/visual/academic-editorial-1.png) |

[Faculty CV, page two](tests/visual/academic-editorial-2.png) · [One candidate, four modular résumés](docs/writing.md#variants)

Switch styles with `style=classic` or `style=editorial`. Your content stays the same, though page count may change. In examples with optional entries, use `\extendedsampletrue` or `\extendedsamplefalse` to control their inclusion independently.

<a id="overleaf"></a>
## 🌱 Overleaf

Run `make bundle`, upload a ZIP from `dist/` to Overleaf and select **LuaLaTeX** on a recent TeX Live version.

<details>
<summary>Examples and other ways to import</summary>

**Without Make** upload a ZIP with your example renamed to `main.tex`, `vitae.cls`, `LICENSE` and the entire `template/` folder at the root.

**Prefer a single file?** Run `make standalone` and search for `EDIT CONTENT`.

<!-- downloads -->

**Undergraduate** · [Source](examples/undergraduate.tex) · [Preview](tests/visual/undergraduate-classic-1.png)

**Projects** · [Source](examples/projects.tex) · [Preview](tests/visual/projects-classic-1.png)

**Research Intern** · [Source](examples/research-intern.tex) · [Preview](tests/visual/research-intern-editorial-1.png)

**Professional** · [Source](examples/professional.tex) · [Preview](tests/visual/professional-classic-1.png)

**Progression** · [Source](examples/progression.tex) · [Preview](tests/visual/progression-classic-1.png)

**Leadership** · [Source](examples/leadership.tex) · [Preview](tests/visual/leadership-editorial-1.png)

**Masters** · [Source](examples/masters.tex) · [Preview](tests/visual/masters-classic-1.png)

**Early Career** · [Source](examples/early-career.tex) · [Preview](tests/visual/early-career-classic-1.png)

**Academic** · [Source](examples/academic.tex) · [Preview](tests/visual/academic-editorial-1.png)

<!-- /downloads -->

</details>

<a id="keep-your-drafts-private"></a>
## 🔒 Keep your drafts private

Use `local/` for personal work and `.scratch/` for experiments. Both are Git-ignored. A ZIP of the entire folder can still include them. Share only the PDF or project you intend to send.

[Workspace map](docs/layout.md) · [LaTeX commands](docs/writing.md) · [Agent guide](docs/agents.md) · [Testing and packaging](docs/workflows.md) · [MIT license](LICENSE)
