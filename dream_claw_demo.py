#!/usr/bin/env python3
"""Write the Dream Claw demo proof files."""

from pathlib import Path

ROOT = Path(__file__).parent
DEMO = ROOT / "demo"

REQUIRED = [
    "brief.md",
    "workflow_record.md",
    "proof_pack.md",
    "proof_ledger.jsonl",
    "human_tasks/proof_fix.md",
    "submission.md",
    "post_thread.md",
]

LEDGER = """{"event":"brief_received","score":null}
{"event":"draft_made","score":{"proof":5.6}}
{"event":"agent_fix_tried","score":{"proof":5.8}}
{"event":"human_help_requested","reason":"proof score stayed weak"}
{"event":"human_fix_approved","score":{"proof":8.4}}
{"event":"proof_pack_saved","status":"ready"}
"""


def main() -> None:
    DEMO.mkdir(exist_ok=True)
    (DEMO / "human_tasks").mkdir(exist_ok=True)
    ledger = DEMO / "proof_ledger.jsonl"
    ledger.write_text(LEDGER)

    missing = [name for name in REQUIRED if not (DEMO / name).exists()]
    if missing:
        raise SystemExit(f"Missing demo files: {', '.join(missing)}")

    print("Dream Claw demo is ready.")
    print("Open demo/proof_pack.md")


if __name__ == "__main__":
    main()
