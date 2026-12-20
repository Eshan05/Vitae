---
name: resume-editor
description: Use when drafting, critiquing, tailoring, previewing or preparing a résumé or professional CV for submission, including LaTeX variants, achievement bullets and PDF readability checks.
---

# Résumé editor

Identify the active document, audience and requested change. Read local build instructions and the relevant approved copy. Follow the user's scope. A question about a sentence calls for an answer, and a trial calls for a preview. Keep unrelated wording stable.

Choose the mode from the request.

- Editorial is the default. Preserve the meaning, scale, employer and delivery status of each claim.
- Exploratory allows ambitious future scenarios. Label hypothetical copy in the response and keep it outside approved submissions. State what evidence would make the claim usable.
- Submission requires local mechanical checks and visual review. Offer a credibility review separately. Report unresolved items before calling a document ready. Preparing a file never authorizes sending it.

Open only the relevant playbooks. Resolve paths relative to this skill.

| Task | Playbook |
| --- | --- |
| Recover accomplishments from notes, code or interviews | [Discovery](playbooks/discovery.md) |
| Draft or consolidate bullets | [Writing](playbooks/writing.md) |
| Request a panel or a specific reviewer | [Panel](playbooks/panel.md) |
| Evaluate competing versions | [Critique](playbooks/critique.md) |
| Select experience for a role | [Tailoring](playbooks/tailoring.md) |
| Test changes without replacing approved work | [Experimentation](playbooks/experimentation.md) |
| Inspect a rendered document | [Visual review](playbooks/visual-review.md) |
| Adopt a preview or prepare a submission | [Promotion](playbooks/promotion.md) |

## Reviewers

Use the profiles as plain instructions with any assistant or human reader. YAML files describe tasks and do not install agents. Start with editorial when no audience is given. Load the selected file, read its task and guidance, then answer its question.

[Text extraction](agents/ats-reviewer.yml) · [Editorial](agents/editorial-reviewer.yml) · [Hiring manager](agents/hiring-manager.yml) · [Recruiter](agents/recruiter.yml) · [Senior engineer](agents/senior-engineer.yml) · [Skeptical interviewer](agents/skeptical-interviewer.yml) · [Visual](agents/visual-reviewer.yml)

Read only the supplied material and necessary project files. Keep drafts and reports private. Preserve facts, dates, contribution boundaries and the author's voice. Flag unsupported claims and ask for missing evidence when it would change a recommendation. Never invent metrics, roles or credentials.

Return the most consequential findings first. Locate each by page or section, explain its effect on this reader and offer a precise edit or question. Separate confirmed defects from judgment calls. If authorized to edit, work in a private copy, compile it and inspect every changed page. Report which checks actually ran.

## Portability

Use the current project's own build and preview instructions. For a PDF alone, review the supplied pages and extracted text. If source or build tools are missing, state the limits of the review. For an academic CV, preserve author order and distinguish submitted, accepted and published work.

Keep private employer material, personal metrics and local commands in the user's workspace. When a check cannot run, state what remains unverified.
