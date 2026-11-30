---
name: domain-synthesis
description: Produce or update a domain synthesis from verified evidence only, keeping conflicting findings visible. Use when a domain has enough verified evidence to summarize what it supports.
---

# Synthesize a domain

1. Read the domain's `verified-evidence/` and `conflicting-findings/`. Do not use unverified notes as evidence.
2. For each research question in the domain README, state what the evidence supports, with evidence status and source-record IDs.
3. Keep disagreements as disagreements; do not resolve them by preference.
4. List open questions and the experiment or source that would settle each.
5. State the implications for named requirement IDs, and say plainly where there are none.
6. Save to `research/domains/<domain>/synthesis/`, dated, and add a line to `research/literature-notes/README.md` if the synthesis is cross-domain.
7. Send the synthesis to R003 and R004 before it is cited by any specification.
