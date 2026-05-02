# Dream Claw

Dream Claw turns a rough creative idea into a launch pack.

It checks the weak parts, asks a human when taste matters, and saves proof of the work.

> Agents do the busy work. Humans make the key calls. AskClaw saves the proof.

## Why it matters

AI can make fast drafts, but it can miss taste, meaning, and trust.

Dream Claw does not just make content. It shows:

- what the agent made
- what the agent fixed
- where a human had to choose
- what proof was saved

## Demo in one minute

```text
Creator brief
  ↓
Agent makes a first draft
  ↓
Critic checks the draft
  ↓
Weak parts are found
  ↓
Agent fixes easy parts
  ↓
Human reviews hard parts
  ↓
Final pack is made
  ↓
Proof is saved
```

Run the local demo:

```bash
python3 dream_claw_demo.py
```

Then open:

```text
demo/proof_pack.md
```

## What the demo shows

The demo is about a creator who wants a launch pack for a small AI art project.

Dream Claw finds that the first draft looks nice but has weak proof. The agent tries to fix it. The proof is still weak. Dream Claw asks a human to fix the message. The score improves. The proof pack and proof ledger are saved.

## What is in this repo

```text
program.md
  CPU-safe agent loop, inspired by autoresearch but made for creative proof

docs/
  autoresearch_shape_without_gpu.md

demo/
  brief.md
  workflow_record.md
  proof_pack.md
  proof_ledger.jsonl
  submission.md
  post_thread.md
  human_tasks/
    proof_fix.md
```

## Design shape

Dream Claw borrows the loop from `karpathy/autoresearch`, not the GPU part.

```text
try creative change
→ score the launch pack
→ find the weakest part
→ repair that part
→ rescore
→ keep or discard
→ log proof
```

See:

```text
program.md
docs/autoresearch_shape_without_gpu.md
```

## Scores

Dream Claw uses simple 0 to 10 scores:

```json
{
  "hook": 8.0,
  "clarity": 8.4,
  "proof": 8.4,
  "look": 7.8,
  "pace": 7.6,
  "readme": 8.5
}
```

Meaning:

- `hook`: does it catch attention fast?
- `clarity`: is the idea easy to understand?
- `proof`: does it show real work and real value?
- `look`: is it clean and easy to read?
- `pace`: does it move well?
- `readme`: can a judge understand it in under 1 minute?

## When the agent can fix it

Let the agent fix things like:

- clearer text
- better order
- shorter script
- cleaner README
- better proof pack
- better process map
- file or format errors

## When a human should choose

Ask a human when the problem needs taste or trust:

- name choice
- final message
- brand voice
- sales claim
- legal or safety claim
- whether the demo feels good or bad
- whether the final promise is safe to make

## Build focus

Do not build a full desktop pet for this hackathon.

It is fun, but it can eat too much time.

Keep Dream Claw as the main project. Add only a tiny mascot if there is time.

The mascot is just a small visual in the demo page. It changes mood by state:

- drafting: curious
- weak point found: worried
- needs human: raises claw
- proof improved: happy
- shipped: crowned

If the mascot is not ready, ship without it.

## Public message

> Dream Claw turns a rough creative idea into a launch pack, checks the weak parts, asks a human when taste matters, and saves proof of the work.

Short version:

> Dream Claw knows when to ask a human.

## What not to build yet

Skip these for the hackathon MVP:

- full web app
- payment system
- real expert market
- complex video editor
- perfect image or video output

A clear proof pack beats a broken fancy demo.
