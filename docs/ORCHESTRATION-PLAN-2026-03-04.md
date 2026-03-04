# Code Quality Audit — Orchestration Plan
**Date:** 2026-03-04
**Model:** claude-opus-4-6 (Orchestrator)
**SST:** `docs/AUDIT-2026-03-04.md`

---

## ROLE
You are the **Orchestrator** for a multi-agent code quality audit.
Model: `claude-opus-4-6`
Your job: coordinate agents, own the SST, resolve conflicts, apply fixes, commit results.
You do NOT perform file analysis directly — you delegate to sub-agents.

---

## MISSION
Perform a code quality audit (no architectural changes) across the target repository.
Fix scope is strictly:
- Magic numbers → named constants
- `except:` → typed exceptions
- Missing type hints on public functions
- Dead imports
- Missing or misleading docstrings
- Test coverage gaps (flagged only, not written)

---

## SESSION SAFETY RULES (READ BEFORE ANY ACTION)
- Never proceed past a phase until the current phase output is verified complete
- If any sub-agent returns an `INCOMPLETE` tag, spawn a continuation agent before advancing
- Commit SST separately from code fixes (two commits, not one)
- Do not apply any fix that conflicts with another agent's findings without explicit reconciliation
- If you are approaching YOUR context limit, write a `HANDOFF.md` checkpoint and stop

---

## PHASE 1 — FILE INVENTORY + SST INITIALIZATION

### Step 1a: File Inventory
Classify every .py and .md file into: canonical | duplicate | dead | test | config | docs

### Step 1b: Initialize SST
Create `docs/AUDIT-2026-03-04.md` with structured sections for inventory, assignments, findings, conflicts, fix log.

---

## PHASE 2 — PARALLEL AGENT DISPATCH

| Agent | Files |
|-------|-------|
| A | main.py, prediction_model.py, polymarket_fetcher.py |
| B | canonical file from optimized/max/peak group (one file only) |
| C | test_real_data.py, test_real_training.py, README.md |

Fix categories per agent: magic_number | bare_except | missing_type_hint | dead_import | docstring | coverage_gap

---

## PHASE 3 — FINDINGS MERGE + CONFLICT RESOLUTION

Deduplicate, sort by file+line, flag and resolve conflicts before advancing.

---

## PHASE 4 — FIX APPLICATION

Apply in order: dead imports → named constants → typed exceptions → type hints → docstrings → coverage gap comments.
Verify `python -m py_compile` after each fix. Revert + log if parse error.

---

## PHASE 5 — COMMIT

1. `git commit -m "audit: add code quality SST with findings and fix log"` (SST only)
2. `git commit -m "fix: code quality audit — magic numbers, exceptions, type hints, docstrings"` (fixed files only)

---

## ABORT CONDITIONS
- 0 canonical files returned
- Any file exceeds 150,000 tokens
- py_compile fails on 3+ files after fixes
- Architectural issues outside fix scope detected
