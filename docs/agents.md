# Working with an AI assistant

Open the project in your preferred assistant. Give it [AGENTS.md](../AGENTS.md) and the source you want it to use. A chat assistant without file access can suggest edits, but cannot verify a local PDF. Share personal material only with services you trust.

## Prompts to try

- **Import** — “Use my attached résumé to create a private modular workspace. Keep my wording and links. Make general and backend versions, flag uncertain text, and show both PDFs.”
- **Tailor** — “Use this job posting to select projects for my backend variant. Keep the general version unchanged. Tell me what you left out.”
- **Review** — “Read my PDF as a recruiter, then as a hiring manager. Give me the three most important changes and their exact locations. Leave the source untouched.”
- **Experiment** — “Compare both layouts with identical content. Show every page at the same scale and tell me where anything wraps badly.”
- **Prepare** — “Compare this application with my approved PDF. Check links and date associations. Stop before approval or submission.”

## First run

Identify the intended document and whether the user wants advice, a trial or an edit. Inspect existing sources and local instructions before creating anything. If a private workspace exists, reuse it. Ask only about unresolved decisions that affect the result.

For a new private workspace, run this POSIX shell block from a fresh Vitae checkout. It copies the editable starter, modular sources and local tools into an ignored folder. The subshell stops if the destination already exists.

```sh
(
  set -eu
  mkdir -p local
  mkdir local/candidate
  cp -R main.tex vitae.cls template content variants Makefile tools LICENSE local/candidate/
)
```

Use the [local setup](workflows.md#setup) in the checkout first for PDF checks. From the checkout, open a shell in the working copy and use the existing Python environment if present.

```sh
cd local/candidate
if [ -x ../../.venv/bin/python ]; then export PYTHON="$PWD/../../.venv/bin/python"; fi
make check DOC=variants/general.tex
make preview DOC=variants/general.tex
```

Open `build/general.pdf` and the numbered PNGs. This first build verifies the toolchain with fictional data. Run subsequent document commands from the private workspace so root-relative inputs resolve there. With only LuaLaTeX, run `lualatex variants/general.tex` twice and open `general.pdf`. The public gallery and release tests stay in the original checkout. Git ignore rules do not prevent uploading the folder or sharing it with an assistant.

## Import and tailor

1. Prefer editable source. For a PDF, compare extracted text with the visible pages. Check columns, dates, accents, bullet boundaries and hyperlinks. Flag unreadable details privately. Never guess a metric or transfer achievements between employers.
2. Choose one path. Follow `main.tex` into `content/starter/` for the default résumé. For variants, replace the fictional header, education and relevant entries under `content/`. Keep an entry in one file and select it with literal root-relative `\input{...}` lines. Follow nested inputs too.
3. Build a faithful general version before tailoring. For a backend version, copy `variants/general.tex` to an unused `variants/backend.tex`, change the headline and select relevant entries. Keep shared wording stable unless the change belongs in every version. For a distinct rewrite, create a separate entry and reference it only where requested.
4. Check every selected source, rendered page, PDF title, author and link for leftover example details. Unused examples may still contain fictional data. Never send the whole workspace. Compare imported wording and dates with the original and list intentional omissions.
5. Return paths to the PDFs, the changes and any uncertainty. Distinguish a successful compile from visual inspection and extraction tests. Never claim a proprietary ATS result from a local parser.

## Edit and verify

Use the actual document path in place of `DOC=variants/general.tex`. See [writing](writing.md) for commands and [workflows](workflows.md) for optional tools.

| Request | Edit boundary | Verification |
| --- | --- | --- |
| Critique or rewrite suggestions | Read the supplied material and the relevant [playbook](../.agents/skills/resume-editor/SKILL.md) | Cite the exact wording. Label untested fit estimates. |
| One role | Variant selection, headline or role-specific entry | Run `make check DOC=variants/general.tex` and `make preview DOC=variants/general.tex` for the target. Inspect page count, wrapping and links. |
| Shared achievement | Trace the entry through all section files and variants | Rebuild each affected document. Confirm unaffected versions still match their approved copy where available. |
| Styling experiment | Use a [scratch copy](layout.md#scratch-work). Keep the original intact. | `make compare DOC=variants/general.tex` renders Classic and Editorial. Inspect both in `build/compare/` and compare extracted words. |
| Public class or style change | Work in the public checkout with fictional data | Follow the [release workflow](workflows.md#check-and-package-the-examples). Review visual changes before refreshing references. |
| Personal approval or export | Use the exact entry point in the private workspace | `make personal-compare DOC=variants/general.tex` compares against an approved copy. Follow [personal review](workflows.md#personal-review-and-export). Approval, export and sending are separate actions. |

## Bring another template

Keep its license and attribution. Inspect its source and dependencies before compiling. Start with a separate private copy, retain the original build instructions and map one entry to the template's commands. Verify that first page before migrating the rest. If only a reference PDF is available, describe what can be approximated and ask for source when exact reproduction matters.

Keep the existing engine if the template requires it. Vitae's Make targets assume LuaLaTeX, and style comparison expects the Vitae class. For another class or engine, use its native build and inspect the resulting PDF. Where the optional dependencies are installed, run `python tools/checks.py path/to/output.pdf` from the workspace. Report missing tags or incompatible structure honestly. Do not edit the public class to accommodate a single private document.
