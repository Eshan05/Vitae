# On-demand panel

Only run this workflow when asked for a panel or named reviewer. The agents/*.yml files are prompt definitions. They do not register native agents.

Select requested profiles from ../agents/ relative to this playbook. A full panel uses recruiter, hiring-manager, senior-engineer, skeptical-interviewer, ats-reviewer, editorial-reviewer and visual-reviewer. For a focused review use only the relevant names.

When delegation is authorized and supported, dispatch one independent read-only reviewer per selected profile in batches within host limits. Pass the profile task, guidance and question, the same candidate, target audience and requested scope. Include the prior copy for comparative reviews, images for visual review and extraction reports for ATS review. Do not pass private notes or application records without explicit need. No edits, applications or external uploads.

Ask each reviewer for a verdict, up to three findings with exact locations, impact, smallest useful correction and uncertainty. Allow no findings. Return missing inputs explicitly. If delegation is unavailable, disclose a single-agent review using the requested perspectives.

Consolidate repeated findings. Lead with objective failures, then material disagreements and editorial choices. Attribute each issue to its lens and give one recommendation. Preserve accepted wording where a change lacks a clear benefit. Keep interview preparation separate.
