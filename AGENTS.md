# Working on Vitae

Read [the workspace map](docs/layout.md) before creating files or packaging examples.
Use fictional data in all shared artifacts, including rendered PDFs, metadata and test fixtures.
Use a fresh directory under `.scratch/` for manual experiments and system temporary directories for automated tests.
Keep private drafts and application records out of commits and release bundles.

## Route the request

Read the [agent guide](docs/agents.md) for first-run imports, private workspaces, verification by task and external templates. For a new user, follow [First run](docs/agents.md#first-run) before adding personal data. Keep the supplied original intact. Work from the directory that owns the active document and its inputs.

Answer questions without editing. Keep experiments separate from approved files. For a role-specific request, edit the variant selection first and preserve unrelated versions. Check the [verification table](docs/agents.md#edit-and-verify) before reporting completion.

## Choose the source

- For a single résumé, edit the user's chosen document. The root `main.tex` assembles `content/starter/` sections. The nine files in `examples/` are independent examples.
- For repeated applications, read [Variants](docs/writing.md#variants). Start at `variants/<role>.tex`, follow its inputs into `content/`, and check which other variants include an entry before editing it. The modular preamble is `template/setup.tex`. Changes to `vitae.cls` or `template/styles/` affect both workflows.
- For writing, tailoring, critique or preview work, open the optional [résumé editor](.agents/skills/resume-editor/SKILL.md) and follow only the relevant playbook. For an individual reviewer, read its YAML as instructions. No particular agent runtime is required.

## Verify the target

From the root, use `make check DOC=variants/general.tex` with the actual entry point. Use `make preview DOC=variants/general.tex` to render pages. Inspect changed pages, extracted text and links. Rebuild affected siblings for shared edits. If only LuaLaTeX is available, compile twice and report the checks skipped.

See [local workflows](docs/workflows.md) for private application snapshots and release checks. `make release` validates public templates. It does not approve a personal submission. Keep trials separate from approved files, and only send or publish with explicit authorization.

Use `make personal-compare DOC=...` for a private baseline comparison. Only approve the exact reviewed preview when explicitly requested. Use `make personal-release DOC=...` to export an already approved document. See [personal review](docs/workflows.md#personal-review-and-export).
