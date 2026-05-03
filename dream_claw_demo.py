#!/usr/bin/env python3
"""Refresh the sample Dream Claw ledger and verify the demo artifact set."""

from pathlib import Path

ROOT = Path(__file__).parent
DEMO = ROOT / "demo"

REQUIRED = [
    "brief.md",
    "first_draft.md",
    "workflow_record.md",
    "proof_pack.md",
    "proof_ledger.jsonl",
    "scorecard_before_after.json",
    "human_tasks/proof_fix.md",
    "submission.md",
    "post_thread.md",
]

LEDGER = """{"event":"brief_received","artifact":"demo/brief.md","status":"ok"}
{"event":"draft_generated","artifact":"demo/first_draft.md","scores":{"hook":7.2,"clarity":7.5,"proof":5.6,"look":7.4,"pace":7.1,"readme":7.8}}
{"event":"critique_completed","weakest_area":"proof","finding":"The draft says the agent helps, but does not prove what changed or why a client should trust it."}
{"event":"repair_routed","area":"proof","route":"agent_repair","reason":"A first proof-pack rewrite is safe for the agent to try."}
{"event":"agent_repair_completed","scores":{"proof":5.8},"result":"not_enough"}
{"event":"repair_routed","area":"proof","route":"human_trust_check","reason":"The final promise needs human taste and trust judgment."}
{"event":"human_task_created","artifact":"demo/human_tasks/proof_fix.md","status":"ready"}
{"event":"human_fix_applied","artifact":"demo/scorecard_before_after.json","scores":{"hook":8.0,"clarity":8.4,"proof":8.4,"look":7.8,"pace":7.6,"readme":8.5}}
{"event":"proof_pack_saved","artifact":"demo/proof_pack.md","status":"ready"}
{"event":"post_thread_saved","artifact":"demo/post_thread.md","status":"ready"}
{"event":"ready_to_submit","artifact":"demo/submission.md","status":"ready"}
"""


def main() -> None:
    DEMO.mkdir(exist_ok=True)
    (DEMO / "human_tasks").mkdir(exist_ok=True)
    ledger = DEMO / "proof_ledger.jsonl"
    ledger.write_text(LEDGER)

    missing = [name for name in REQUIRED if not (DEMO / name).exists()]
    if missing:
        raise SystemExit(f"Missing demo files: {', '.join(missing)}")

    print("Dream Claw sample demo is ready.")
    print("Open demo/proof_pack.md and demo/scorecard_before_after.json")


if __name__ == "__main__":
    main()
