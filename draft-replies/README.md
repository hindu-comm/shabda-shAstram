# shabda-shAstram — vishvAsa reply-draft collection

Saved 2026-12-14 from the Antigravity brain session `0804fca2-fa5f-4dff-92be-e3f2ed1d8932`
(originally under `~/.gemini/antigravity-cli/brain/0804fca2-.../scratch/`).

These are vishvAsa's drafted replies to his own unanswered questions on the
`shabda-shAstram@googlegroups.com` mailing list (prompt in each manifest:
“For every unanswered question by vishvAsa … send an email with your answer,
where you have one.”). The original scraped threads live in this repo under
`../<year>/<month>/<day>/<thread-slug>/`; each manifest entry's `rel` field
points at its thread there. This folder does not alter those thread folders.

## Contents

| File / folder | What it is |
|---|---|
| `send_manifest.json` | Pass-1 manifest: 80 drafts (79 `HIGH`, 1 `MEDIUM` = `D27`) + 1 `optional_duplicates` entry (`DUP01`); counts: 104 researched, 19 skipped, 4 already answered. |
| `scan_pass_manifest.json` | Pass-2 scan-inspection manifest: 10 drafts (9 `HIGH`, 1 `MEDIUM` = `P08`). `D06`/`D54` here are upgrades of Pass-1 drafts (bodies identical to Pass-1); `P01`–`P08` are new. |
| `drafts/` | Pass-1 reply bodies: 81 files (`D01`–`D80`, plus `DUP01`). |
| `drafts_pass2/` | Pass-2 reply bodies: 10 files (`D06`, `D54`, `P01`–`P08`). |
| `sent_log.json` | Resumable sent log: **86 sent** (`HIGH` only). See dates below. |
| `daily_send_runs.log` | Log of the daily 10/day sender (2026-12-03 → 2026-12-13). |
| `send_daily_batch.py` | Daily-batch sender: picks the next unsent `HIGH` IDs across both manifests, dry-run-verifies (`HTML(large)`, `preserve-groups`, valid `threadId`, zero `bvparishat`), then sends with delay. Paths in this copy point at this folder. |
| `shabda_shastram_draft_replies.md` | Combined Pass-1 review rendering of all drafts (with sent status at time of writing). |
| `shabda_shastram_review.md` | Pass-1 review artifact. |
| `scan_pass_review.md` | Pass-2 (scan-inspection) review artifact. |

## Send status (per `sent_log.json`)

- **86 `HIGH`-confidence replies sent** (2026-11-30 → 2026-12-09):
  `D01`–`D22` (minus none; incl. upgraded `D06`), `D23`–`D26`, `D28`–`D80`,
  and `P01`–`P07`.
- Daily batches in December: 10/day on Dec 3–8 (`D23`…`P03`), final 4 on
  Dec 9 (`P04`–`P07`); Dec 10–13 runs were no-ops (queue exhausted).
- **2 `MEDIUM` drafts remain unsent:** `D27` (Pass-1) and `P08` (Pass-2).
- `DUP01` (optional duplicate) was not sent.

## Path rewrites in this copy

Manifest `body_file` paths and `file://…` links that pointed at the original
brain `scratch/` directory have been rewritten to this folder
(`/home/vvasuki/gitland/hindu-comm/mail_stream/shabda-shAstram/draft-replies/…`)
so the collection is self-contained. Draft bodies are otherwise unchanged
(verified byte-identical after prefix normalization).

Not copied (still in the original scratch dir): intermediate research files
(`research_batch_*.json`, `candidates_*.json`, `digest_*.txt`, …), build
scripts, and `gmail_images/` (49 MB of source scan images used for Pass-2
inspection).
