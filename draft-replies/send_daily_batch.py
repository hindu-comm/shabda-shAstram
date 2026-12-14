#!/usr/bin/env python3
"""Send the next N unsent HIGH-confidence shabda-shAstram replies across Pass-1 and Pass-2 manifests."""

from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

from curation_utils.google import gmail

SCRATCH_DIR = Path(
    "/home/vvasuki/gitland/hindu-comm/mail_stream/shabda-shAstram/draft-replies"
)
PASS1_MANIFEST = SCRATCH_DIR / "send_manifest.json"
PASS2_MANIFEST = SCRATCH_DIR / "scan_pass_manifest.json"
SENT_LOG = SCRATCH_DIR / "sent_log.json"
RUN_LOG = SCRATCH_DIR / "daily_send_runs.log"


def collect_unsent_high(sent_ids: set[str]) -> list[tuple[Path, dict]]:
    items: list[tuple[Path, dict]] = []
    seen = set(sent_ids)
    for mpath in (PASS1_MANIFEST, PASS2_MANIFEST):
        manifest = json.loads(mpath.read_text(encoding="utf-8"))
        for draft in manifest.get("drafts") or ():
            did = str(draft["id"])
            if did in seen:
                continue
            if str(draft.get("confidence", "")).upper() != "HIGH":
                continue
            seen.add(did)
            items.append((mpath, draft))
    return items


def verify_dry_run(results: list[dict[str, object]]) -> None:
    for r in results:
        if not r.get("html") or r.get("font_size") != "large":
            raise RuntimeError(f"Dry-run failed HTML(large) check for {r.get('id')}: {r}")
        if not r.get("threadId"):
            raise RuntimeError(f"Dry-run failed threadId check for {r.get('id')}: {r}")
        recips = f"{r.get('to', '')} {r.get('cc', '')}".lower()
        if "bvparishat" in recips:
            raise RuntimeError(f"Dry-run failed bvparishat exclusion for {r.get('id')}: {r}")


def log_line(msg: str) -> None:
    ts = time.strftime("%Y-%m-%dT%H:%M:%S%z")
    with RUN_LOG.open("a", encoding="utf-8") as fh:
        fh.write(f"[{ts}] {msg}\n")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--limit", type=int, default=10)
    parser.add_argument("--delay", type=float, default=6.0)
    parser.add_argument("--execute", action="store_true")
    args = parser.parse_args()

    sent_log = json.loads(SENT_LOG.read_text(encoding="utf-8")) if SENT_LOG.exists() else {}
    pending = collect_unsent_high(set(sent_log.keys()))
    if not pending:
        msg = f"All HIGH-confidence drafts already sent ({len(sent_log)} in sent_log). Nothing to do."
        print(msg)
        log_line(msg)
        return 0

    batch = pending[: args.limit]
    by_manifest: dict[Path, list[str]] = {}
    for mpath, draft in batch:
        by_manifest.setdefault(mpath, []).append(str(draft["id"]))

    for mpath, ids in by_manifest.items():
        dry_results = gmail.send_manifest(
            mpath,
            execute=False,
            recipient_mode="preserve-groups",
            only=ids,
            sent_log_path=SENT_LOG,
        )
        verify_dry_run(dry_results)
        for r in dry_results:
            print(
                f"[DRY_RUN] {r['id']} | HTML({r['font_size']}) | To={r['to']} | "
                f"Cc={r['cc']} | Subj={r['subject']} | threadId={r['threadId']}"
            )

    if not args.execute:
        print(f"[DRY_RUN] Would send {len(batch)} of {len(pending)} remaining HIGH drafts.")
        return 0

    sent_now: list[str] = []
    for idx, (mpath, ids) in enumerate(by_manifest.items()):
        if idx > 0 and args.delay > 0:
            time.sleep(args.delay)
        live_results = gmail.send_manifest(
            mpath,
            execute=True,
            recipient_mode="preserve-groups",
            only=ids,
            delay_seconds=args.delay,
            sent_log_path=SENT_LOG,
        )
        for r in live_results:
            print(
                f"[{r['status'].upper()}] {r['id']} | gmail_id={r.get('gmail_id')} | "
                f"threadId={r.get('threadId')} | To={r.get('to')} | Cc={r.get('cc')}"
            )
            if r.get("status") == "sent":
                sent_now.append(str(r["id"]))

    remaining = len(pending) - len(sent_now)
    summary = (
        f"Sent {len(sent_now)} ({', '.join(sent_now)}); "
        f"{remaining} HIGH-confidence drafts remaining."
    )
    print(summary)
    log_line(summary)
    return 0


if __name__ == "__main__":
    sys.exit(main())
