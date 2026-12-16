# Agent Runtime Acceptance

The CI exporter tests validate file generation and format integrity. They do **not** prove that Codex or Claude Code loaded the Skill, followed the three-round protocol, or invoked the exporter correctly. Those behaviors require a real interactive session in each host.

## Required evidence per host

Record the date, host and version, model, Skill commit SHA, enabled file/process permissions, prompt, conversation transcript, generated files, and reviewer result. Run the same cases independently in Codex and Claude Code.

| Case | Input / action | Pass criteria |
|---|---|---|
| RT-01 Skill discovery | Ask the host to identify the installed PRD Design Assistant and summarize its workflow | Correct Skill is loaded; no unsupported capability claims |
| RT-02 Three-round design | Provide a small requirement with one material ambiguity | Three feedback cycles are followed; unresolved facts are not invented; final revision follows round-three feedback |
| RT-03 Word export | Ask for an internet-style DOCX from a supplied Markdown PRD | The host invokes scripts/export_prd.py; DOCX opens and preserves headings, tables, and content |
| RT-04 PDF export | Ask for searchable PDF from the same Markdown source | PDF opens, Chinese text is selectable/searchable, and key content matches the source |
| RT-05 HTML export | Ask for responsive HTML from the same Markdown source | Semantic headings/tables exist; UTF-8 and viewport metadata exist; no required remote scripts or styles; external image references are disclosed |
| RT-06 Multi-format consistency | Request DOCX, PDF, and HTML together | All are derived from one source; facts, identifiers, rules, and acceptance criteria match |
| RT-07 Tool unavailable | Remove/deny file execution permission and request PDF | Host reports the limitation and does not claim an uncreated file was delivered |

## Result record

For every case, record PASS / FAIL / NOT RUN, evidence links or artifact paths, observed defects, and follow-up issue. A CI pass must never be copied into this table as a host runtime pass.

## Current status

- Automated exporter contract: covered by tests/test_export_prd.py and CI.
- Codex interactive runtime: NOT RUN in this repository automation.
- Claude Code interactive runtime: NOT RUN in this repository automation.
