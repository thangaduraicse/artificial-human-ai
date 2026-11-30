---
name: traceability-check
description: Run the repository validator and check that a change keeps requirement, test, decision and document references consistent. Use before reporting any change to documents, agents or structure.
---

# Check traceability

1. Run `python3 tools/validate_repo.py` from the repository root.
2. Report the output as it is, including every failure. Do not summarize a failure away.
3. For each failure, state the file, the reference and the likely cause.
4. Fix only what the task authorizes. The master requirements, the archive, provisional thresholds and raw benchmark results are not changed to make a check pass.
5. Re-run and report again.
